"""exp014: camp-level GJP test of the polarization fingerprint (exp013) — pre-registered.

The chain being tested: exp011b found individual contrarian reinforcement
(+0.042); exp012 calibrated it to a REPULSIVE social coupling; exp013 showed
that coupling's population signature is polarization — cross-camp exposure
should FEED commitment. This is the camp-level data test.

Data: GJP pm_transactions, market-maker files only (inkling.yr3 + four
non-team yr4 files) — chosen because trades execute against an automated
market maker, so another user's trade is never mechanically your
counterparty (M2 audit consideration #2). Lum order-book files are excluded
from the primary analysis for exactly that reason. Single-stock (binary)
markets; positions = cumulative signed quantity.

Design. Weekly buckets per market. Unit: (user u, market m, week t) with
|pos_u| != 0 at end of week t and market alive through week t+1.
  EXPOSURE: among OTHER users' trades in week t (u's own trades excluded),
    share_opp = volume by opposite-camp traders / total other volume,
    where a trader's camp at trade time = sign of their position before the
    trade (position-0 trades contribute to neither camp). Requires total
    other volume > 0.
  OUTCOME: r = relative change of |pos_u| over week t+1, clipped [-1, 3].
  STATISTIC: within strata = (tertile of total other volume) x (tertile of
    baseline |pos_u|), D_camp = mean r of top share_opp tertile - bottom
    tertile, pooled across strata with min-n weights; 95% CI by cluster
    bootstrap over markets (2000 draws, seed 0).

PRE-REGISTERED PREDICTIONS (before any outcome computed):
  P1 (polarization / repulsive coupling): D_camp > 0, CI excluding 0 —
     weeks of heavier cross-camp exposure are followed by commitment GROWTH.
  P0 (Bayesian pooling AND F6 attraction both): D_camp < 0 — opposing
     exposure shrinks positions (convergence or cancellation).
  Power note: expected n in the tens of thousands; MDE ~2-3 pp on r —
     adequate for the exp011b-scale (+4 pp) effect, marginal for smaller.

M2 AUDIT PLAN (written in advance; run before interpreting):
  A1 composition: report share_opp distribution and event counts per
     stratum; flag if opposing-share extremes are dominated by few markets
     (>50% of a tertile from <=3 markets).
  A2 mechanical entailment: outcome moves only via u's OWN trades; exposure
     excludes them by construction. Verify by checking that events where u
     does not trade in week t+1 have r exactly 0 and are balanced across
     exposure tertiles (imbalance would signal activity confounding).
  A3 baseline balance: mean baseline |pos_u| in top vs bottom share_opp
     tertile within strata (residual imbalance > 20% flags the matching).

Run: python simulations/exp014_camp_polarization.py
Outputs: experiments/figures/exp014_camp_polarization.png + tables.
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
N_BOOT = 2000
CLIP = (-1.0, 3.0)
WEEK = pd.Timedelta(days=7)

FILES = ["pm_transactions.inkling.yr3.csv", "pm_transactions.control.yr4.csv",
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


def load(data):
    frames = []
    for f in FILES:
        df = pd.read_csv(data / f)
        df.columns = [c.lower().replace("trade.type", "type") for c in df.columns]
        ren = {"market.name": "market", "stock.name": "stock", "created.at": "ts",
               "gjp.user.id": "user", "quantity": "qty"}
        df = df.rename(columns=ren)
        df["ts"] = pd.to_datetime(df["ts"], errors="coerce", format="mixed")
        df["file"] = f
        frames.append(df[["market", "stock", "type", "qty", "ts", "user", "file"]])
    df = pd.concat(frames, ignore_index=True).dropna(subset=["ts", "qty"])
    ns = df.groupby(["file", "market"])["stock"].transform("nunique")
    df = df[ns == 1]
    df["sign"] = np.where(df["type"].str.lower().str.startswith("buy"), 1, -1)
    df["sq"] = df["sign"] * pd.to_numeric(df["qty"], errors="coerce")
    return df.dropna(subset=["sq"]).sort_values("ts")


def build_units(df):
    units = []
    for (f, mkt), g in df.groupby(["file", "market"], sort=False):
        g = g.sort_values("ts")
        users = g["user"].to_numpy()
        ts = g["ts"].to_numpy()
        sq = g["sq"].to_numpy()
        t0, t1 = ts[0], ts[-1]
        wk = np.timedelta64(7, "D")
        n_weeks = int((t1 - t0) / wk)
        if n_weeks < 2:
            continue
        vol = np.abs(sq)
        # trader's camp before each trade
        pos_before = np.zeros(len(g))
        run_pos = {}
        for i in range(len(g)):
            pos_before[i] = run_pos.get(users[i], 0.0)
            run_pos[users[i]] = pos_before[i] + sq[i]
        camp_tr = np.sign(pos_before)
        # weekly position snapshots per user
        week_of = np.minimum(((ts - t0) / wk).astype(int), n_weeks - 1)
        all_users = np.unique(users)
        # pos at end of each week
        posw = np.zeros((n_weeks, len(all_users)))
        uidx = {u: j for j, u in enumerate(all_users)}
        cur = np.zeros(len(all_users))
        wi = 0
        for i in range(len(g)):
            while week_of[i] > wi:
                posw[wi] = cur
                wi += 1
            cur[uidx[users[i]]] += sq[i]
        posw[wi:] = cur
        for t in range(n_weeks - 1):
            wmask = week_of == t
            for j, u in enumerate(all_users):
                p0 = posw[t, j]
                if p0 == 0:
                    continue
                others = wmask & (users != u) & (camp_tr != 0)
                tot = vol[others].sum()
                if tot <= 0:
                    continue
                opp = vol[others & (camp_tr != np.sign(p0))].sum()
                r = np.clip((abs(posw[t + 1, j]) - abs(p0)) / abs(p0), *CLIP)
                traded_next = np.any((week_of == t + 1) & (users == u))
                units.append((f, mkt, u, t, opp / tot, tot, abs(p0), r, traded_next))
    return pd.DataFrame(units, columns=["file", "market", "user", "week",
                                        "share_opp", "tot_vol", "base_pos",
                                        "r", "traded_next"])


def tertiles(x):
    q = np.quantile(x, [1 / 3, 2 / 3])
    return np.searchsorted(q, x)


def pooled_D(un):
    diffs, ws = [], []
    for sv in range(3):
        for sp in range(3):
            sub = un[(un["s_vol"] == sv) & (un["s_pos"] == sp)]
            if len(sub) < 60:
                continue
            e = tertiles(sub["share_opp"].to_numpy())
            hi, lo = sub[e == 2], sub[e == 0]
            if len(hi) < 20 or len(lo) < 20:
                continue
            diffs.append(hi["r"].mean() - lo["r"].mean())
            ws.append(min(len(hi), len(lo)))
    return float(np.average(diffs, weights=ws)) if ws else np.nan


def boot(un, fn):
    mkts = un["market"].unique()
    idx = {m: un.index[un["market"] == m].to_numpy() for m in mkts}
    out = []
    for _ in range(N_BOOT):
        pick = rng.choice(mkts, size=len(mkts), replace=True)
        out.append(fn(un.loc[np.concatenate([idx[m] for m in pick])]))
    out = np.array([s for s in out if np.isfinite(s)])
    return np.percentile(out, [2.5, 97.5])


def main():
    data = find_data()
    print(f"data: {data}")
    df = load(data)
    print(f"binary-market trades (MM files): {len(df)}")
    un = build_units(df)
    un["s_vol"] = tertiles(un["tot_vol"].to_numpy())
    un["s_pos"] = tertiles(un["base_pos"].to_numpy())
    print(f"units (user-market-week): {len(un)} | markets {un['market'].nunique()} "
          f"| users {un['user'].nunique()}")

    # -------- M2 audit plan, run before the headline number is interpreted
    print("\nA1 composition: share_opp quantiles:",
          np.round(np.quantile(un["share_opp"], [0.1, 0.25, 0.5, 0.75, 0.9]), 3))
    e_glob = tertiles(un["share_opp"].to_numpy())
    for t_ in (0, 2):
        sub = un[e_glob == t_]
        top3 = sub["market"].value_counts().head(3).sum() / len(sub)
        print(f"   tertile {t_}: n={len(sub)}, top-3-market share {top3:.2f}"
              + ("  <-- FLAG" if top3 > 0.5 else ""))
    nt = un[~un["traded_next"]]
    print(f"A2 mechanical: non-traders r==0: {(nt['r'] == 0).all()} "
          f"(n={len(nt)}); non-trader rate by exposure tertile: "
          + " ".join(f"{(~un[e_glob == t_]['traded_next']).mean():.3f}"
                     for t_ in range(3)))
    for sv in range(3):
        for sp in range(3):
            sub = un[(un["s_vol"] == sv) & (un["s_pos"] == sp)]
            if len(sub) < 60:
                continue
            e = tertiles(sub["share_opp"].to_numpy())
            hi, lo = sub[e == 2], sub[e == 0]
            if len(hi) < 20 or len(lo) < 20:
                continue
            imb = abs(hi["base_pos"].mean() - lo["base_pos"].mean()) / lo["base_pos"].mean()
            if imb > 0.2:
                print(f"A3 FLAG stratum (vol {sv}, pos {sp}): baseline imbalance {imb:.2f}")
    print("A3 baseline balance check done (flags above if any)")

    # -------- pre-registered statistic
    D = pooled_D(un)
    ci = boot(un, pooled_D)
    print(f"\nPRE-REGISTERED D_camp (top - bottom share_opp tertile, matched) "
          f"= {D:+.4f}  95% CI [{ci[0]:+.4f}, {ci[1]:+.4f}]")
    print("P1 (polarization) predicts > 0; P0 (Bayes/F6) predicts < 0")

    # figure: r by share_opp tertile, per volume stratum
    fig, ax = plt.subplots(figsize=(7, 4.4))
    width = 0.25
    for sv, c in zip(range(3), ["C0", "C1", "C3"]):
        sub = un[un["s_vol"] == sv]
        e = tertiles(sub["share_opp"].to_numpy())
        means = [sub[e == t_]["r"].mean() for t_ in range(3)]
        ns = [len(sub[e == t_]) for t_ in range(3)]
        errs = [1.96 * sub[e == t_]["r"].std() / np.sqrt(n) for t_, n in zip(range(3), ns)]
        ax.bar(np.arange(3) + (sv - 1) * width, means, width, yerr=errs,
               color=c, label=f"volume tertile {sv}", capsize=3)
    ax.set_xticks(range(3), ["low", "mid", "high"])
    ax.set_xlabel("cross-camp exposure (share_opp tertile, week t)")
    ax.set_ylabel("mean rel. Δ|position| (week t+1)")
    ax.set_title("exp014 — camp-level polarization test on GJP markets")
    ax.axhline(0, color="k", lw=0.8)
    ax.legend(fontsize=8)
    fig.tight_layout()
    out = FIGDIR / "exp014_camp_polarization.png"
    fig.savefig(out, dpi=130)
    print(f"figure saved: {out}")


if __name__ == "__main__":
    main()
