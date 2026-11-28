"""exp016: Bridge 2 — within-forecaster congestion test (F8) on PredictionBook + GJP.

Pre-registered design, predictions, and audit plan: experiments/exp016-congestion-test.md
(committed before this script was first run). Summary:

  Unit: (user, question, 30-day window), old-and-live pairs only (first forecast before
  the window, question end after it, pair age <= 24 months).
  Outcome M: user re-forecasts the question in the window.
  Load L: user's OTHER live pairs at window start; x = ln(1+L).
  Estimator: user fixed effects (within-user demeaning), pooled OLS slope,
  95% cluster bootstrap CI over users (2000 resamples, on per-user sufficient stats).

  P1 (gated, both datasets): b < 0, CI excluding 0.
  P2 (gated, PredictionBook): split at within-user median load; b_high - b_low < 0
     with CI excluding 0, and b_low CI includes 0 (flat-then-falling = congestion).
  Descriptive: elasticity of total monthly updates to load (budget expansion check).
  Audits A1-A5 as pre-registered.

Data: iqisa (git clone --depth 1 https://github.com/niplav/iqisa) — see
notes/data-sources.md. Set IQISA_DIR or clone into the session scratchpad.

Run: python simulations/exp016_congestion_test.py
Outputs: experiments/figures/exp016_congestion.png + printed tables.
"""

import os
import pathlib
import zipfile

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
FIGDIR = HERE.parent / "experiments" / "figures"
FIGDIR.mkdir(parents=True, exist_ok=True)

SEED = 0
N_BOOT = 2000
WIN = 30.0          # days per window
MAX_AGE_M = 24      # pair-age cap, in windows
MIN_ROWS = 12       # eligible rows per user
rng = np.random.default_rng(SEED)


def find_data():
    cands = []
    if os.environ.get("IQISA_DIR"):
        cands.append(pathlib.Path(os.environ["IQISA_DIR"]))
    cands.append(HERE.parent / "iqisa" / "data")
    scratch = pathlib.Path("/tmp/claude-0/-home-user-Prediction-Field")
    if scratch.exists():
        cands += list(scratch.glob("*/scratchpad/iqisa/data"))
    for c in cands:
        if (c / "gjp" / "ifps.csv").exists():
            return c
    raise SystemExit("iqisa data not found — see notes/data-sources.md.")


# ---------------------------------------------------------------- loading

def load_pb(data):
    z = zipfile.ZipFile(data / "predictionbook" / "public.csv.zip")
    df = pd.read_csv(z.open(z.namelist()[0]),
                     usecols=["question_id", "user_id", "timestamp",
                              "close_time", "resolve_time"])
    df["ts"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True)
    close = pd.to_datetime(df["close_time"], errors="coerce", utc=True)
    res = pd.to_datetime(df["resolve_time"], errors="coerce", utc=True)
    df["end"] = pd.concat([close, res], axis=1).min(axis=1)
    df = df.dropna(subset=["ts", "end"])
    df = df[df["ts"] <= df["end"]]
    return df.rename(columns={"question_id": "q", "user_id": "u"})[
        ["u", "q", "ts", "end"]]


def load_gjp(data):
    ifps = pd.read_csv(data / "gjp" / "ifps.csv")
    ifps["end"] = pd.to_datetime(ifps["date_closed"], errors="coerce", utc=True)
    files = ["survey_fcasts.yr1.csv", "survey_fcasts.yr2.csv",
             "survey_fcasts.yr3.csv.zip", "survey_fcasts.yr4.csv.zip"]
    fr = []
    for f in files:
        fr.append(pd.read_csv(data / "gjp" / f,
                              usecols=["ifp_id", "user_id", "timestamp"]))
    fc = pd.concat(fr, ignore_index=True)
    fc["ts"] = pd.to_datetime(fc["timestamp"], errors="coerce",
                              format="mixed", utc=True)
    fc = fc.dropna(subset=["ts"])
    fc = fc.merge(ifps[["ifp_id", "end"]], on="ifp_id").dropna(subset=["end"])
    fc = fc[fc["ts"] <= fc["end"]]
    return fc.rename(columns={"ifp_id": "q", "user_id": "u"})[
        ["u", "q", "ts", "end"]]


# ---------------------------------------------------------------- panel build

def build_panel(fc):
    """(user, pair, window) rows with outcome M, load L, age, days-to-end."""
    fc = fc.sort_values("ts")
    pairs = fc.groupby(["u", "q"]).agg(t0=("ts", "min"),
                                       end=("end", "first")).reset_index()
    ustart = pairs.groupby("u")["t0"].min().rename("ustart")
    pairs = pairs.merge(ustart, on="u")
    day = pd.Timedelta(days=1)
    pairs["t0d"] = (pairs["t0"] - pairs["ustart"]) / day
    pairs["endd"] = (pairs["end"] - pairs["ustart"]) / day

    # windows: first full window strictly after t0, while end > window end
    w0 = np.floor(pairs["t0d"].values / WIN).astype(int) + 1
    wlast = np.ceil(pairs["endd"].values / WIN).astype(int) - 1  # end > (k+1)*WIN
    wlast = np.minimum(wlast, w0 + MAX_AGE_M - 1)
    n = np.maximum(wlast - w0 + 1, 0)
    keep = n > 0
    pairs = pairs[keep].reset_index(drop=True)
    w0, n = w0[keep], n[keep]

    idx = np.repeat(np.arange(len(pairs)), n)
    wk = np.concatenate([np.arange(a, a + m) for a, m in zip(w0, n)]) \
        if len(pairs) else np.array([], int)
    panel = pd.DataFrame({
        "u": pairs["u"].values[idx],
        "q": pairs["q"].values[idx],
        "pair": idx,
        "wk": wk,
    })
    panel["wstart"] = panel["wk"] * WIN
    panel["age_m"] = panel["wk"] - w0[idx] + 1          # 1-based window age
    t0d = pairs["t0d"].values
    endd = pairs["endd"].values
    panel["days_to_end"] = endd[idx] - panel["wstart"]

    # outcome M: any forecast on the pair inside the window (all are re-forecasts,
    # since t0 < window start)
    fc2 = fc.merge(pairs[["u", "q", "ustart"]], on=["u", "q"], how="inner")
    fc2["fd"] = (fc2["ts"] - fc2["ustart"]) / day
    fc2["wk"] = np.floor(fc2["fd"].values / WIN).astype(int)
    hits = fc2.groupby(["u", "q", "wk"]).size().rename("M").reset_index()
    panel = panel.merge(hits, on=["u", "q", "wk"], how="left")
    panel["M"] = (panel["M"].fillna(0) > 0).astype(float)

    # load: user's other live pairs at wstart: t0 < wstart < end
    panel = panel.sort_values(["u", "wstart"], kind="mergesort").reset_index(drop=True)
    loads = np.empty(len(panel))
    anyact = np.zeros(len(panel))
    for u, g in panel.groupby("u", sort=False):
        m = pairs["u"].values == u
        st = np.sort(t0d[m])
        en = np.sort(endd[m])
        ws = g["wstart"].values
        live = np.searchsorted(st, ws, "left") - np.searchsorted(en, ws, "right")
        loads[g.index] = live - 1  # exclude focal (focal is live by construction)
        # any-activity per window (for A3): any forecast by u in window
        fu = np.sort(fc2.loc[fc2["u"] == u, "fd"].values)
        cnt = np.searchsorted(fu, ws + WIN, "left") - np.searchsorted(fu, ws, "left")
        anyact[g.index] = cnt
    panel["L"] = np.maximum(loads, 0)
    panel["x"] = np.log1p(panel["L"])
    panel["nact"] = anyact
    return panel, pairs


# ---------------------------------------------------------------- estimation

def user_stats(df, ycol="M", xcol="x", cellcol=None):
    """Per-user sufficient statistics (S_xy, S_xx) after within-cell demeaning.

    cellcol=None demeans within user; otherwise within the given cell column
    (cells must nest within users, e.g. user×age-bin), and stats are summed
    back to the user level so the cluster bootstrap stays at users.
    """
    key = df["u"] if cellcol is None else df[cellcol]
    g = df.groupby(key, sort=False)
    y = df[ycol] - g[ycol].transform("mean")
    x = df[xcol] - g[xcol].transform("mean")
    s = pd.DataFrame({"sxy": x * y, "sxx": x * x, "u": df["u"].values})
    return s.groupby("u").sum()


def slope_from(stats):
    den = stats["sxx"].sum()
    return stats["sxy"].sum() / den if den > 0 else np.nan


def within_slope(df, ycol="M", xcol="x", cellcol=None):
    return slope_from(user_stats(df, ycol, xcol, cellcol))


def boot_ci_stats(stats_list, combine, n_boot=N_BOOT):
    """Cluster bootstrap over users, resampling rows of per-user stats tables.

    stats_list: list of per-user DataFrames (aligned by reindex on the union of
    users). combine: function taking the list of resampled (sxy, sxx) arrays
    -> statistic.
    """
    users = pd.Index(sorted(set().union(*[s.index for s in stats_list])))
    mats = [s.reindex(users).fillna(0.0).values for s in stats_list]
    n = len(users)
    vals = np.empty(n_boot)
    for i in range(n_boot):
        pick = rng.integers(0, n, n)
        vals[i] = combine([m[pick] for m in mats])
    return np.nanpercentile(vals, [2.5, 97.5])


def _slope(m):
    den = m[:, 1].sum()
    return m[:, 0].sum() / den if den > 0 else np.nan


def slope_and_ci(df, ycol="M", xcol="x", cellcol=None):
    s = user_stats(df, ycol, xcol, cellcol)
    return slope_from(s), boot_ci_stats([s], lambda ms: _slope(ms[0]))


def eligible(panel):
    ok = panel.groupby("u").filter(
        lambda g: len(g) >= MIN_ROWS and g["x"].std() > 0)
    return ok


def run_dataset(name, panel):
    print(f"\n================ {name} ================")
    df = eligible(panel)
    nu = df["u"].nunique()
    print(f"rows {len(df)}  users {nu}  mean M {df['M'].mean():.4f}  "
          f"median L {df['L'].median():.0f}")

    out = {}
    b, ci = slope_and_ci(df)
    out["P1"] = (b, ci)
    print(f"P1 within-user slope dM/dln(1+L): {b:+.5f}  CI [{ci[0]:+.5f}, {ci[1]:+.5f}]")

    med = df.groupby("u")["L"].transform("median")
    s_lo = user_stats(df[df["L"] <= med])
    s_hi = user_stats(df[df["L"] > med])
    bl, bh = slope_from(s_lo), slope_from(s_hi)
    d_ci = boot_ci_stats([s_hi, s_lo], lambda ms: _slope(ms[0]) - _slope(ms[1]))
    lo_ci = boot_ci_stats([s_lo], lambda ms: _slope(ms[0]))
    out["P2"] = (bl, bh, d_ci, lo_ci)
    print(f"P2 split: b_low {bl:+.5f} CI [{lo_ci[0]:+.5f}, {lo_ci[1]:+.5f}]  "
          f"b_high {bh:+.5f}  Δ(high−low) CI [{d_ci[0]:+.5f}, {d_ci[1]:+.5f}]")

    # descriptive: total-updates elasticity (user-window totals)
    uw = df.groupby(["u", "wk"]).agg(tot=("M", "sum"), L=("L", "mean")).reset_index()
    uw["lt"] = np.log1p(uw["tot"])
    uw["x"] = np.log1p(uw["L"])
    el = within_slope(uw, "lt", "x")
    print(f"descriptive: within-user elasticity ln(1+total updates) ~ ln(1+L): {el:+.4f}")
    out["elast"] = el

    # audits
    audits = {}
    a1 = df[df["days_to_end"] > WIN + 30]
    audits["A1 drop <30d-to-end"] = slope_and_ci(a1)
    bins = pd.cut(df["age_m"], [0, 1, 2, 3, 6, 12, 24], labels=False)
    df2 = df.assign(cell=df["u"].astype(str) + "|" + bins.astype(str))
    audits["A2 user×age FE"] = slope_and_ci(df2, cellcol="cell")
    a3 = df[df["nact"] > 0]
    audits["A3 active windows only"] = slope_and_ci(a3)
    ten = df.groupby("u")["wk"].transform(lambda s: s.rank(pct=True))
    a3b = df[(ten > 0.1) & (ten < 0.9)]
    audits["A3b trim tenure 10%"] = slope_and_ci(a3b)
    lag = df.copy()
    lagmap = df.set_index(["u", "pair", "wk"])["x"]
    key = pd.MultiIndex.from_arrays([lag["u"], lag["pair"], lag["wk"] - 1])
    lag["x"] = lagmap.reindex(key).values
    lag = lag.dropna(subset=["x"])
    audits["A4 lagged load"] = slope_and_ci(lag)
    for k, (v, c) in audits.items():
        print(f"audit {k}: {v:+.5f}  CI [{c[0]:+.5f}, {c[1]:+.5f}]")
    out["audits"] = audits
    return df, out


def binned_profile(df, nbins=8):
    """Within-user demeaned M vs load percentile, for the figure."""
    pct = df.groupby("u")["L"].rank(pct=True)
    dm = df["M"] - df.groupby("u")["M"].transform("mean")
    bins = np.minimum((pct * nbins).astype(int), nbins - 1)
    prof = pd.DataFrame({"b": bins, "dm": dm}).groupby("b")["dm"].agg(["mean", "sem"])
    return prof


def main():
    data = find_data()
    results = {}
    panels = {}
    for name, loader in [("PredictionBook", load_pb), ("GJP", load_gjp)]:
        fc = loader(data)
        panel, _ = build_panel(fc)
        panels[name], results[name] = run_dataset(name, panel)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    for ax, name in zip(axes, results):
        prof = binned_profile(panels[name])
        ax.errorbar(np.arange(len(prof)) / len(prof) + 0.0625, prof["mean"],
                    yerr=prof["sem"], fmt="o-", capsize=3)
        ax.axhline(0, color="gray", lw=0.8)
        b, ci = results[name]["P1"]
        ax.set_title(f"{name}: b={b:+.4f} CI[{ci[0]:+.4f},{ci[1]:+.4f}]")
        ax.set_xlabel("within-user load percentile")
        ax.set_ylabel("demeaned P(update old item)")
    fig.suptitle("exp016 — within-forecaster congestion: old-item maintenance vs portfolio load")
    fig.tight_layout()
    fig.savefig(FIGDIR / "exp016_congestion.png", dpi=150)
    print(f"\nsaved {FIGDIR / 'exp016_congestion.png'}")


if __name__ == "__main__":
    main()
