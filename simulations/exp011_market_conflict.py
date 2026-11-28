"""exp011: F6 retest with REAL sign — opposing trades in GJP prediction markets.

exp009 refuted the naive bridge (opposite side of p=0.5 = opposite sign) in
collaborative teams. theory/06 (F9) supplies the operational sign the model
actually demands: sign = direction of prepared/committed ACTION, and in a
market the action direction is literal — long vs short the outcome. GJP
pm_transactions record it (Buy/Sell), in a non-collaborative context where
other traders are anonymous counterparties, not teammates.

Data: iqisa GJP pm_transactions, year-3 Inkling + year-4 files (shared
schema). See notes/data-sources.md; data not committed.

Design (mirrors exp009 for comparability). Single-stock (binary) markets
only, so trade sign is well-defined: Buy = +1 (long the outcome),
Sell = -1. User u's position sign = sign of cumulative signed quantity.
EXPOSURE EVENT = first trade by another user v on market q after u's own
trade, while u holds a nonzero position; the public signal is the price move
|price_after - price_before| (zero-impact trades are invisible -> excluded).

  opposing   = v's trade sign opposite to u's position sign
  supporting = same sign

Matched on exposure magnitude |dprice| in pooled quartile bins (the exp009
distance-matching analog). Outcomes: u trades q again within 7 days
(>=7 d of market life left); permanent dropout (>=14 d left; market life
proxied by its last observed trade).

PRE-REGISTERED PREDICTIONS (written before any outcome was computed):

  P1 (signed field, F6 + F9 bridge): at matched |dprice|, opposing exposure
     lowers re-trading and raises dropout — conflict with a genuinely
     opposite-sign (action-opposed) anticipation withdraws commitment.
  P0 (Bayesian/economic alternative): a trade against your position moves
     the price AWAY from your belief, increasing the expected profit of
     re-trading — so opposing exposure should RAISE re-trading and not
     raise dropout. Note the economic incentive points opposite to P1,
     making this design a sharper discriminator than exp009.

Declared confounds: position-size and wealth effects (not observed here);
rebalancing sells that are not belief revisions; u's position sign can be
misclassified after partial exits (cumulative-quantity mitigation). News
drives both v's trade and u's response — direction-neutral at matched
|dprice| only if news magnitude is symmetric across sides; imperfect.

Strata: primary = non-team files (inkling.yr3, control.yr4, batch.train.yr4,
batch.notrain.yr4, supers.yr4); secondary = teams.yr4 (reported separately;
team markets re-introduce shared derivation context).

Inference: per-bin rate difference (opposing - supporting), pooled with
min(n_opp, n_sup) weights, 95% CI via cluster bootstrap over markets
(2000 draws, seed 0). Same machinery as exp009.

Run: python simulations/exp011_market_conflict.py
Outputs: experiments/figures/exp011_market_conflict.png + tables.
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

PRIMARY = ["pm_transactions.inkling.yr3.csv", "pm_transactions.control.yr4.csv",
           "pm_transactions.batch.train.yr4.csv",
           "pm_transactions.batch.notrain.yr4.csv",
           "pm_transactions.supers.yr4.csv"]
SECONDARY = ["pm_transactions.teams.yr4.csv"]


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
    raise SystemExit("GJP data not found — see notes/data-sources.md "
                     "(git clone --depth 1 https://github.com/niplav/iqisa).")


def load_stratum(data, files):
    frames = []
    for f in files:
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
    # single-stock (binary) markets only, per file
    ns = df.groupby(["file", "market"])["stock"].transform("nunique")
    df = df[ns == 1]
    df["sign"] = np.where(df["type"].str.lower().str.startswith("buy"), 1, -1)
    df["dprice"] = (df["pa"] - df["pb"]).abs()
    return df.sort_values("ts")


def build_events(df):
    events = []
    day = pd.Timedelta(days=1)
    for (f, mkt), g in df.groupby(["file", "market"], sort=False):
        g = g.sort_values("ts")
        users = g["user"].to_numpy()
        ts = g["ts"].to_numpy()
        signs = g["sign"].to_numpy()
        qtys = g["qty"].to_numpy()
        dps = g["dprice"].to_numpy()
        close = ts[-1]  # market life proxy: last observed trade
        times_by_user = {u: ts[users == u] for u in np.unique(users)}
        pos = {}        # user -> cumulative signed quantity
        pending = {}    # user -> True if awaiting first exposure since own trade
        for i in range(len(g)):
            v, t_v = users[i], ts[i]
            s_v, dp = signs[i], dps[i]
            for u in list(pending.keys()):
                if u == v or not pending[u]:
                    continue
                pending[u] = False
                p_u = pos.get(u, 0)
                if p_u == 0 or dp < MIN_DPRICE:
                    continue
                if close < t_v + pd.Timedelta(days=REVISE_DAYS):
                    continue
                ut = times_by_user[u]
                nxt = ut[ut > t_v]
                revised = len(nxt) > 0 and (nxt[0] - t_v) / day <= REVISE_DAYS
                can_drop = close >= t_v + pd.Timedelta(days=DROPOUT_DAYS)
                dropped = len(nxt) == 0
                opposing = (np.sign(p_u) != s_v)
                events.append((f, mkt, u, opposing, dp, revised, can_drop, dropped))
            pos[v] = pos.get(v, 0) + s_v * qtys[i]
            pending[v] = True
    return pd.DataFrame(events, columns=["file", "market", "user", "opposing",
                                         "dprice", "revised", "can_drop", "dropped"])


def add_bins(ev):
    qs = ev["dprice"].quantile([0.25, 0.5, 0.75]).to_numpy()
    edges = np.concatenate([[MIN_DPRICE], qs, [np.inf]])
    labels = [f"Q{i+1}" for i in range(4)]
    ev = ev.copy()
    ev["bin"] = pd.cut(ev["dprice"], edges, right=False, labels=labels)
    return ev.dropna(subset=["bin"]), labels, edges


def pooled_diff(ev, outcome, labels):
    diffs, ws = [], []
    for b in labels:
        sub = ev[ev["bin"] == b]
        o, s = sub[sub["opposing"]], sub[~sub["opposing"]]
        if len(o) < 20 or len(s) < 20:
            continue
        diffs.append(o[outcome].mean() - s[outcome].mean())
        ws.append(min(len(o), len(s)))
    return float(np.average(diffs, weights=ws)) if ws else np.nan


def boot_ci(ev, outcome, labels):
    mkts = ev["market"].unique()
    idx = {m: ev.index[ev["market"] == m].to_numpy() for m in mkts}
    stats = []
    for _ in range(N_BOOT):
        pick = rng.choice(mkts, size=len(mkts), replace=True)
        sample = ev.loc[np.concatenate([idx[m] for m in pick])]
        stats.append(pooled_diff(sample, outcome, labels))
    stats = np.array([s for s in stats if np.isfinite(s)])
    return np.percentile(stats, [2.5, 97.5])


def report(name, ev, labels):
    n_opp = int(ev["opposing"].sum())
    print(f"\n--- {name}: {len(ev)} events (opposing {n_opp}, supporting "
          f"{len(ev)-n_opp}), {ev['market'].nunique()} markets, "
          f"{ev['user'].nunique()} users")
    print(f"{'bin':>4} {'n_opp':>7} {'n_sup':>7} {'retrade_opp':>11} "
          f"{'retrade_sup':>11} {'drop_opp':>9} {'drop_sup':>9}")
    for b in labels:
        sub = ev[ev["bin"] == b]
        o, s = sub[sub["opposing"]], sub[~sub["opposing"]]
        od, sd = o[o["can_drop"]], s[s["can_drop"]]
        print(f"{b:>4} {len(o):>7} {len(s):>7} {o['revised'].mean():>11.4f} "
              f"{s['revised'].mean():>11.4f} {od['dropped'].mean():>9.4f} "
              f"{sd['dropped'].mean():>9.4f}")
    d_rev = pooled_diff(ev, "revised", labels)
    ci_rev = boot_ci(ev, "revised", labels)
    evd = ev[ev["can_drop"]]
    d_drop = pooled_diff(evd, "dropped", labels)
    ci_drop = boot_ci(evd, "dropped", labels)
    print(f"re-trade within 7d, opp−sup: {d_rev:+.4f}  "
          f"95% CI [{ci_rev[0]:+.4f}, {ci_rev[1]:+.4f}]")
    print(f"dropout,            opp−sup: {d_drop:+.4f}  "
          f"95% CI [{ci_drop[0]:+.4f}, {ci_drop[1]:+.4f}]")
    return d_rev, ci_rev, d_drop, ci_drop


def main():
    data = find_data()
    print(f"data: {data}")
    results = {}
    figdat = {}
    for name, files in [("primary (non-team markets)", PRIMARY),
                        ("secondary (team markets, yr4)", SECONDARY)]:
        df = load_stratum(data, files)
        print(f"\n{name}: {len(df)} binary-market trades")
        ev = build_events(df)
        ev, labels, edges = add_bins(ev)
        results[name] = report(name, ev, labels)
        figdat[name] = (ev, labels)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    (ev, labels) = figdat["primary (non-team markets)"]
    x = np.arange(len(labels))
    for ax, outcome, sub, title in [
            (axes[0], "revised", ev, "re-trade within 7 d of exposure"),
            (axes[1], "dropped", ev[ev["can_drop"]], "never trade the market again")]:
        for opp, lab, c in [(True, "opposing trade (real sign)", "C3"),
                            (False, "supporting trade", "C0")]:
            rates, errs = [], []
            for b in labels:
                s = sub[(sub["bin"] == b) & (sub["opposing"] == opp)][outcome]
                p, n = s.mean(), len(s)
                rates.append(p)
                errs.append(1.96 * np.sqrt(p * (1 - p) / n) if n else np.nan)
            ax.errorbar(x, rates, yerr=errs, fmt="o-", color=c, label=lab, capsize=3)
        ax.set_xticks(x, labels)
        ax.set_xlabel("|Δprice| quartile (exposure-magnitude matched)")
        ax.set_ylabel(f"P({outcome})")
        ax.set_title(title)
        ax.legend(fontsize=8)
    fig.suptitle("exp011 — GJP markets: engagement after action-opposed vs "
                 "action-aligned exposure (primary stratum)")
    fig.tight_layout()
    out = FIGDIR / "exp011_market_conflict.png"
    fig.savefig(out, dpi=130)
    print(f"\nfigure saved: {out}")


if __name__ == "__main__":
    main()
