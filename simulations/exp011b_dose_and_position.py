"""exp011b: the F6 decider — dose-gating on a genuine holdout, and commitment as position magnitude.

exp009 and exp011 are two precise pre-registered nulls for F6's individual
behavioral signature. Two escapes remain live; this experiment pre-registers
one test for each, with the decision rule below. The dose hypothesis was
suggested by patterns in exp009/exp011 data, so it is tested on data those
analyses NEVER touched: the Lumenogic market files (yr2-3, different schema,
~313k executed trades) — a genuine holdout.

Part A — DOSE-GATING (holdout: lum1/lum2 yr2, lum1/lum2/lum2a yr3).
  Executed trades only (op.type Trade/trade), agent/market-maker actions
  excluded (by.agent), binary IFPs only (ifps n_opts==2), outcomes a/b.
  Trade sign on option a: +1 if buy==long else -1, flipped for outcome b.
  Exposure events as in exp011 (first other-user trade after u's own, u
  holding a nonzero net position). Dose = exposure trade quantity, pooled
  quartiles (these files carry no price-impact field).
  PRE-REGISTERED P-A: the opposing-supporting difference REVERSES with dose:
    primary endpoint   C_retrade = diff(Q4) - diff(Q1) < 0, 95% CI excl. 0
    secondary endpoint C_dropout = diff(Q4) - diff(Q1) > 0, 95% CI excl. 0
  where diff(b) = retrade_opp(b) - retrade_sup(b) etc.

Part B — COMMITMENT = POSITION MAGNITUDE (inkling.yr3 + non-team yr4 files,
  same events as exp011 but a NEW, never-examined outcome).
  Outcome: relative change of |net position| over the 7 days after exposure,
  r = (|pos|_{t+7} - |pos|_t)/|pos|_t, clipped to [-1, 3].
  PRE-REGISTERED P-B: pooled |dprice|-quartile-matched mean r is LOWER after
  opposing exposure (opp - sup < 0, 95% CI excl. 0): conflict shrinks the
  held commitment even where participation is unchanged.

DECISION RULE (pre-registered): if P-A primary holds -> F6's real-world
content is dose-gated (SUPPORTED empirical, first pass). If P-B holds ->
commitment tracks |psi| as position magnitude (SUPPORTED empirical, first
pass). If BOTH fail -> F6 is marked toy-model-only in findings; the
population-level option remains a conjecture, no longer a defense.

Also reported, descriptive only (in-sample, not evidence): the same Q4-Q1
contrasts recomputed on exp011's primary events.

Inference: cluster bootstrap over markets/IFPs, 2000 draws, seed 0.

Run: python simulations/exp011b_dose_and_position.py
Outputs: experiments/figures/exp011b_dose_position.png + tables.
"""

import os
import pathlib

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
FIGDIR = HERE.parent / "experiments" / "figures"
FIGDIR.mkdir(parents=True, exist_ok=True)

SEED = 0
rng = np.random.default_rng(SEED)

REVISE_DAYS = 7.0
DROPOUT_DAYS = 14.0
N_BOOT = 2000
MIN_DPRICE = 0.01
CLIP = (-1.0, 3.0)

LUM_FILES = ["pm_transactions.lum1.yr2.csv", "pm_transactions.lum2.yr2.csv",
             "pm_transactions.lum1.yr3.csv", "pm_transactions.lum2.yr3.csv",
             "pm_transactions.lum2a.yr3.csv"]
PRICEFILES = ["pm_transactions.inkling.yr3.csv", "pm_transactions.control.yr4.csv",
              "pm_transactions.batch.train.yr4.csv",
              "pm_transactions.batch.notrain.yr4.csv",
              "pm_transactions.supers.yr4.csv"]


def find_data():
    cands = []
    if os.environ.get("IQISA_GJP"):
        cands.append(pathlib.Path(os.environ["IQISA_GJP"]))
    cands.append(HERE.parent / "iqisa" / "data" / "gjp")
    scratch = pathlib.Path("/tmp/claude-0/-home-user-Prediction-Field")
    if scratch.exists():
        cands += list(scratch.glob("*/scratchpad/iqisa/data/gjp"))
    for c in cands:
        if (c / "ifps.csv").exists():
            return c
    raise SystemExit("GJP data not found — see notes/data-sources.md.")


def truthy(s):
    return s.astype(str).str.strip().str.lower().isin(["true", "1", "1.0", "t"])


def load_lum(data):
    ifps = pd.read_csv(data / "ifps.csv")
    ifps["base"] = ifps["ifp_id"].astype(str).str.split("-").str[0].astype(int)
    binary = set(ifps.loc[ifps["n_opts"] == 2, "base"])
    frames = []
    for f in LUM_FILES:
        df = pd.read_csv(data / f, low_memory=False)
        df.columns = [c.lower() for c in df.columns]
        df = df[df["op.type"].str.lower() == "trade"]
        if "by.agent" in df.columns:
            df = df[~truthy(df["by.agent"])]
        buy = df["buy"] if "buy" in df.columns else df["isbuy"]
        lng = df["long"] if "long" in df.columns else df["islong"]
        qty = df["qty"] if "qty" in df.columns else df["trade.qty"]
        out = pd.DataFrame({
            "market": df["ifpid"].astype(int),
            "user": df["user.id"],
            "ts": pd.to_datetime(df["timestamp"], errors="coerce", format="mixed"),
            "qty": pd.to_numeric(qty, errors="coerce"),
            "sign": np.where(truthy(buy) == truthy(lng), 1, -1),
            "outcome": df["outcome"].astype(str).str.strip().str.lower(),
            "file": f,
        })
        out = out[out["market"].isin(binary) & out["outcome"].isin(["a", "b"])]
        out.loc[out["outcome"] == "b", "sign"] *= -1
        frames.append(out.dropna(subset=["ts", "qty"]))
    df = pd.concat(frames, ignore_index=True)
    return df.sort_values("ts")


def load_priced(data):
    frames = []
    for f in PRICEFILES:
        df = pd.read_csv(data / f)
        df.columns = [c.lower().replace("trade.type", "type") for c in df.columns]
        ren = {"market.name": "market", "stock.name": "stock", "created.at": "ts",
               "price.before": "pb", "price.after": "pa", "price_before": "pb",
               "price_after": "pa", "gjp.user.id": "user", "quantity": "qty"}
        df = df.rename(columns=ren)
        df["ts"] = pd.to_datetime(df["ts"], errors="coerce", format="mixed")
        for c in ("pb", "pa"):
            df[c] = pd.to_numeric(df[c].astype(str).str.rstrip("%"), errors="coerce")
        df["file"] = f
        frames.append(df[["market", "stock", "type", "qty", "ts", "pb", "pa",
                          "user", "file"]])
    df = pd.concat(frames, ignore_index=True).dropna(subset=["ts", "pb", "pa"])
    ns = df.groupby(["file", "market"])["stock"].transform("nunique")
    df = df[ns == 1]
    df["sign"] = np.where(df["type"].str.lower().str.startswith("buy"), 1, -1)
    df["dprice"] = (df["pa"] - df["pb"]).abs()
    return df.sort_values("ts")


def build_events(df, dose_col, min_dose=0.0, track_position=False):
    events = []
    day = pd.Timedelta(days=1)
    for (f, mkt), g in df.groupby(["file", "market"], sort=False):
        g = g.sort_values("ts")
        users = g["user"].to_numpy()
        ts = g["ts"].to_numpy()
        signs = g["sign"].to_numpy()
        qtys = pd.to_numeric(g["qty"], errors="coerce").fillna(0).to_numpy()
        doses = g[dose_col].to_numpy()
        close = ts[-1]
        order = {u: np.flatnonzero(users == u) for u in np.unique(users)}
        pos = {}
        pending = {}
        for i in range(len(g)):
            v, t_v = users[i], ts[i]
            s_v, dose = signs[i], doses[i]
            for u in list(pending.keys()):
                if u == v or not pending[u]:
                    continue
                pending[u] = False
                p_u = pos.get(u, 0)
                if p_u == 0 or dose < min_dose:
                    continue
                if close < t_v + pd.Timedelta(days=REVISE_DAYS):
                    continue
                ui = order[u]
                nxt = ui[ts[ui] > t_v]
                revised = len(nxt) > 0 and (ts[nxt[0]] - t_v) / day <= REVISE_DAYS
                can_drop = close >= t_v + pd.Timedelta(days=DROPOUT_DAYS)
                dropped = len(nxt) == 0
                r = np.nan
                if track_position:
                    win = nxt[(ts[nxt] - t_v) / day <= REVISE_DAYS]
                    pos_after = p_u + np.sum(signs[win] * qtys[win])
                    r = np.clip((abs(pos_after) - abs(p_u)) / abs(p_u), *CLIP)
                events.append((f, mkt, u, np.sign(p_u) != s_v, dose,
                               revised, can_drop, dropped, r))
            pos[v] = pos.get(v, 0) + s_v * qtys[i]
            pending[v] = True
    return pd.DataFrame(events, columns=["file", "market", "user", "opposing",
                                         "dose", "revised", "can_drop",
                                         "dropped", "dpos"])


def add_bins(ev):
    qs = ev["dose"].quantile([0.25, 0.5, 0.75]).to_numpy()
    edges = np.unique(np.concatenate([[-np.inf], qs, [np.inf]]))
    labels = [f"Q{i+1}" for i in range(len(edges) - 1)]
    ev = ev.copy()
    ev["bin"] = pd.cut(ev["dose"], edges, labels=labels)
    return ev.dropna(subset=["bin"]), labels


def bin_diff(ev, outcome, b):
    sub = ev[ev["bin"] == b]
    o, s = sub[sub["opposing"]], sub[~sub["opposing"]]
    if len(o) < 20 or len(s) < 20:
        return np.nan
    return o[outcome].mean() - s[outcome].mean()


def contrast(ev, outcome, labels):
    return bin_diff(ev, outcome, labels[-1]) - bin_diff(ev, outcome, labels[0])


def pooled(ev, outcome, labels):
    diffs, ws = [], []
    for b in labels:
        d = bin_diff(ev, outcome, b)
        if np.isfinite(d):
            sub = ev[ev["bin"] == b]
            ws.append(min(sub["opposing"].sum(), (~sub["opposing"]).sum()))
            diffs.append(d)
    return float(np.average(diffs, weights=ws)) if ws else np.nan


def boot(ev, stat_fn):
    mkts = ev["market"].unique()
    idx = {m: ev.index[ev["market"] == m].to_numpy() for m in mkts}
    out = []
    for _ in range(N_BOOT):
        pick = rng.choice(mkts, size=len(mkts), replace=True)
        out.append(stat_fn(ev.loc[np.concatenate([idx[m] for m in pick])]))
    out = np.array([s for s in out if np.isfinite(s)])
    return np.percentile(out, [2.5, 97.5])


def table(ev, labels, outcomes):
    print(f"{'bin':>4} {'n_opp':>7} {'n_sup':>7}", end="")
    for oc in outcomes:
        print(f" {oc+'_opp':>12} {oc+'_sup':>12}", end="")
    print()
    for b in labels:
        sub = ev[ev["bin"] == b]
        o, s = sub[sub["opposing"]], sub[~sub["opposing"]]
        print(f"{b:>4} {len(o):>7} {len(s):>7}", end="")
        for oc in outcomes:
            oo = o[o["can_drop"]] if oc == "dropped" else o
            ss = s[s["can_drop"]] if oc == "dropped" else s
            print(f" {oo[oc].mean():>12.4f} {ss[oc].mean():>12.4f}", end="")
        print()


def main():
    data = find_data()
    print(f"data: {data}")

    print("=" * 72)
    print("Part A — dose-gating on the HOLDOUT (lum yr2-3), dose = trade qty")
    lum = load_lum(data)
    print(f"holdout executed human trades on binary IFPs: {len(lum)} "
          f"({lum['market'].nunique()} IFPs, {lum['user'].nunique()} users)")
    evA = build_events(lum, dose_col="qty")
    evA, labA = add_bins(evA)
    print(f"exposure events: {len(evA)} (opposing {int(evA['opposing'].sum())})")
    table(evA, labA, ["revised", "dropped"])
    cR = contrast(evA, "revised", labA)
    ciR = boot(evA, lambda e: contrast(e, "revised", labA))
    evAd = evA[evA["can_drop"]]
    cD = contrast(evAd, "dropped", labA)
    ciD = boot(evAd, lambda e: contrast(e, "dropped", labA))
    pR = pooled(evA, "revised", labA)
    ciPR = boot(evA, lambda e: pooled(e, "revised", labA))
    print(f"\nP-A primary   C_retrade = diff(Q4)-diff(Q1) = {cR:+.4f}  "
          f"CI [{ciR[0]:+.4f}, {ciR[1]:+.4f}]  (predicted < 0)")
    print(f"P-A secondary C_dropout = diff(Q4)-diff(Q1) = {cD:+.4f}  "
          f"CI [{ciD[0]:+.4f}, {ciD[1]:+.4f}]  (predicted > 0)")
    print(f"(pooled retrade diff on holdout, context: {pR:+.4f} "
          f"CI [{ciPR[0]:+.4f}, {ciPR[1]:+.4f}])")

    print("=" * 72)
    print("Part B — commitment as |position| change (priced files, new outcome)")
    pr = load_priced(data)
    evB = build_events(pr.rename(columns={"dprice": "dose"}), dose_col="dose",
                       min_dose=MIN_DPRICE, track_position=True)
    evB, labB = add_bins(evB)
    evBp = evB.dropna(subset=["dpos"])
    print(f"events with position outcome: {len(evBp)} "
          f"(opposing {int(evBp['opposing'].sum())})")
    table(evBp, labB, ["dpos"])
    dB = pooled(evBp, "dpos", labB)
    ciB = boot(evBp, lambda e: pooled(e, "dpos", labB))
    print(f"\nP-B  pooled mean rel. Δ|pos|, opp−sup = {dB:+.4f}  "
          f"CI [{ciB[0]:+.4f}, {ciB[1]:+.4f}]  (predicted < 0)")

    print("=" * 72)
    print("Descriptive only (in-sample, NOT evidence): exp011 primary contrasts")
    cR2 = contrast(evB, "revised", labB)
    evBd = evB[evB["can_drop"]]
    cD2 = contrast(evBd, "dropped", labB)
    print(f"in-sample C_retrade = {cR2:+.4f}, C_dropout = {cD2:+.4f}")

    hitA = np.isfinite(cR) and ciR[1] < 0
    hitB = np.isfinite(dB) and ciB[1] < 0
    print("=" * 72)
    print("DECISION RULE:")
    print(f"  P-A primary (dose-gating, holdout): {'HIT' if hitA else 'MISS'}")
    print(f"  P-B (position-magnitude commitment): {'HIT' if hitB else 'MISS'}")
    if not hitA and not hitB:
        print("  => both fail: F6 to be marked toy-model-only.")

    # figure
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
    for ax, ev_, labels, outcome, title in [
            (axes[0], evA, labA, "revised", "A holdout: re-trade by dose"),
            (axes[1], evAd, labA, "dropped", "A holdout: dropout by dose")]:
        x = np.arange(len(labels))
        for opp, lab, c in [(True, "opposing", "C3"), (False, "supporting", "C0")]:
            rates, errs = [], []
            for b in labels:
                s = ev_[(ev_["bin"] == b) & (ev_["opposing"] == opp)][outcome]
                p, n = s.mean(), len(s)
                rates.append(p)
                errs.append(1.96 * np.sqrt(p * (1 - p) / n) if n else np.nan)
            ax.errorbar(x, rates, yerr=errs, fmt="o-", color=c, label=lab, capsize=3)
        ax.set_xticks(x, labels)
        ax.set_xlabel("exposure qty quartile")
        ax.set_ylabel(f"P({outcome})")
        ax.set_title(title)
        ax.legend(fontsize=8)
    ax = axes[2]
    x = np.arange(len(labB))
    for opp, lab, c in [(True, "opposing", "C3"), (False, "supporting", "C0")]:
        means, errs = [], []
        for b in labB:
            s = evBp[(evBp["bin"] == b) & (evBp["opposing"] == opp)]["dpos"]
            means.append(s.mean())
            errs.append(1.96 * s.std() / np.sqrt(len(s)) if len(s) else np.nan)
        ax.errorbar(x, means, yerr=errs, fmt="o-", color=c, label=lab, capsize=3)
    ax.set_xticks(x, labB)
    ax.set_xlabel("|Δprice| quartile")
    ax.set_ylabel("mean rel. Δ|position| (7 d)")
    ax.set_title("B: commitment magnitude after exposure")
    ax.legend(fontsize=8)
    fig.tight_layout()
    out = FIGDIR / "exp011b_dose_position.png"
    fig.savefig(out, dpi=130)
    print(f"figure saved: {out}")


if __name__ == "__main__":
    main()
