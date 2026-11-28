"""exp009: FIRST REAL-DATA TEST — does conflict exposure silence forecasters? (F6, wishlist item 1)

Data: Good Judgment Project survey forecasts (yr1-4) via the iqisa collection.
NOT committed to this repo. To obtain (see notes/data-sources.md):

    git clone --depth 1 https://github.com/niplav/iqisa

and set IQISA_GJP to <clone>/data/gjp (or place the clone at ./iqisa or the
session scratchpad; all are searched).

Design (event study on team-condition forecasters; binary questions only).
Teammates saw each other's forecasts. An EXPOSURE EVENT is: user u holds a
standing forecast p_u on question q, and a teammate v then posts p_v on q —
the first teammate post after each of u's forecasts. Classify:

    opposing   = (p_u - 0.5)(p_v - 0.5) < 0   (incompatible: other side)
    supporting = same side, matched on distance |p_v - p_u|

Distance-matching within bins {[0.1,.2),[.2,.3),[.3,.4),[.4,.6),[.6,1]}
mirrors exp005's same-sign control: the same |disagreement| with and without
the sign barrier. Windows: revision outcome needs >=7 days of question life
after the event; dropout needs >=14.

PRE-REGISTERED PREDICTIONS (written before any outcome was computed):

  P1 (signed field, F6): at matched distance, P(u forecasts q again within
     7 d | opposing) < P(... | supporting), and permanent dropout (u never
     forecasts q again) is HIGHER after opposing exposure. Conflict silences.
  P0 (Bayesian pooling, the alternative): an opposing forecast is the more
     informative signal, so revision should be at least as likely after
     opposing exposure (engagement maintained or raised), moving toward
     compromise. Confident compromise, not silence.
  Secondary S1: among revisions within 7 d, the fraction moving toward the
     exposer is lower after opposing than after supporting exposure.

Known confounds, stated in advance: news events drive both teammate activity
and own revisions, which INFLATES revision after opposing exposure (news
flips sides) — i.e. biases AGAINST P1, making a detected suppression
conservative. Team comments are unobserved. Exposure is assumed, not logged
(teammate forecasts were visible on the team page).

Inference: per-bin rate difference (opposing - supporting), pooled across
bins weighted by min(n_opp, n_sup); 95% CI by bootstrap over questions
(cluster resampling, 2000 draws, seed 0).

Run: python simulations/exp009_conflict_exposure.py
Outputs: experiments/figures/exp009_conflict_exposure.png + tables.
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
BINS = [0.1, 0.2, 0.3, 0.4, 0.6, 1.001]
BIN_LABELS = ["0.1–0.2", "0.2–0.3", "0.3–0.4", "0.4–0.6", "0.6–1.0"]
N_BOOT = 2000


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
    raise SystemExit(
        "GJP data not found. git clone --depth 1 https://github.com/niplav/iqisa "
        "and set IQISA_GJP=<clone>/data/gjp (see notes/data-sources.md)."
    )


def load(data):
    ifps = pd.read_csv(data / "ifps.csv")
    ifps = ifps[ifps["n_opts"] == 2].copy()
    ifps["actual"] = pd.to_datetime(ifps["date_closed"], errors="coerce")
    ifps = ifps.dropna(subset=["actual"])
    files = ["survey_fcasts.yr1.csv", "survey_fcasts.yr2.csv",
             "survey_fcasts.yr3.csv.zip", "survey_fcasts.yr4.csv.zip"]
    cols = ["ifp_id", "user_id", "team", "value", "answer_option",
            "timestamp", "year"]
    fc = pd.concat([pd.read_csv(data / f, usecols=cols) for f in files],
                   ignore_index=True)
    fc = fc[fc["team"].notna()]
    fc = fc[fc["ifp_id"].isin(ifps["ifp_id"])]
    fc["ts"] = pd.to_datetime(fc["timestamp"], errors="coerce", format="mixed")
    fc = fc.dropna(subset=["ts", "value"])
    # probability of option 'a'
    fc["p"] = np.where(fc["answer_option"] == "a", fc["value"], 1 - fc["value"])
    fc = fc[(fc["p"] >= 0) & (fc["p"] <= 1) & (fc["p"] != 0.5)]
    fc = fc.merge(ifps[["ifp_id", "actual"]], on="ifp_id")
    fc = fc[fc["ts"] <= fc["actual"]]
    return fc.sort_values("ts")


def build_events(fc):
    """First teammate post after each of u's forecasts -> one exposure event."""
    events = []
    day = pd.Timedelta(days=1)
    for (year, team, ifp), g in fc.groupby(["year", "team", "ifp_id"], sort=False):
        g = g.sort_values("ts")
        users = g["user_id"].to_numpy()
        ts = g["ts"].to_numpy()
        ps = g["p"].to_numpy()
        close = g["actual"].iloc[0]
        # per-user forecast time list for outcome lookups
        times_by_user = {}
        for u in np.unique(users):
            times_by_user[u] = ts[users == u]
        standing = {}   # u -> (p_u, exposure_pending)
        for i in range(len(g)):
            v, t_v, p_v = users[i], ts[i], ps[i]
            for u, (p_u, pending) in list(standing.items()):
                if u == v or not pending:
                    continue
                standing[u] = (p_u, False)
                if close < t_v + pd.Timedelta(days=REVISE_DAYS):
                    continue
                ut = times_by_user[u]
                nxt = ut[ut > t_v]
                revised = len(nxt) > 0 and (nxt[0] - t_v) / day <= REVISE_DAYS
                can_drop = close >= t_v + pd.Timedelta(days=DROPOUT_DAYS)
                dropped = len(nxt) == 0
                p_next = ps[(users == u) & (ts == nxt[0])][0] if len(nxt) else np.nan
                events.append((ifp, u, p_u, p_v, revised, can_drop, dropped, p_next))
            standing[v] = (p_v, True)
    ev = pd.DataFrame(events, columns=["ifp_id", "user_id", "p_u", "p_v",
                                       "revised", "can_drop", "dropped", "p_next"])
    ev["opposing"] = (ev["p_u"] - 0.5) * (ev["p_v"] - 0.5) < 0
    ev["dist"] = (ev["p_v"] - ev["p_u"]).abs()
    ev = ev[ev["dist"] >= BINS[0]]
    ev["bin"] = pd.cut(ev["dist"], BINS, right=False, labels=BIN_LABELS)
    return ev.dropna(subset=["bin"])


def pooled_diff(ev, outcome, mask=None):
    """Weighted (by min(n_opp,n_sup)) per-bin rate difference opp - sup."""
    if mask is not None:
        ev = ev[mask]
    diffs, ws = [], []
    for b in BIN_LABELS:
        sub = ev[ev["bin"] == b]
        o, s = sub[sub["opposing"]], sub[~sub["opposing"]]
        if len(o) < 20 or len(s) < 20:
            continue
        diffs.append(o[outcome].mean() - s[outcome].mean())
        ws.append(min(len(o), len(s)))
    if not ws:
        return np.nan
    return float(np.average(diffs, weights=ws))


def boot_ci(ev, outcome, mask=None):
    qs = ev["ifp_id"].unique()
    idx = {q: ev.index[ev["ifp_id"] == q].to_numpy() for q in qs}
    stats = []
    for _ in range(N_BOOT):
        pick = rng.choice(qs, size=len(qs), replace=True)
        sample = ev.loc[np.concatenate([idx[q] for q in pick])]
        m = None if mask is None else mask.loc[sample.index]
        stats.append(pooled_diff(sample, outcome, m))
    stats = np.array([s for s in stats if np.isfinite(s)])
    return np.percentile(stats, [2.5, 97.5])


def main():
    data = find_data()
    print(f"data: {data}")
    fc = load(data)
    print(f"team-condition binary-question forecasts: {len(fc)} "
          f"({fc['ifp_id'].nunique()} questions, {fc['user_id'].nunique()} users)")
    ev = build_events(fc)
    n_opp, n_sup = int(ev["opposing"].sum()), int((~ev["opposing"]).sum())
    print(f"exposure events (dist>=0.1, >=7d question life left): {len(ev)} "
          f"(opposing {n_opp}, supporting {n_sup}, {ev['ifp_id'].nunique()} questions)")

    print(f"\n{'bin':>8} {'n_opp':>7} {'n_sup':>7} {'revise_opp':>10} "
          f"{'revise_sup':>10} {'drop_opp':>9} {'drop_sup':>9}")
    for b in BIN_LABELS:
        sub = ev[ev["bin"] == b]
        o, s = sub[sub["opposing"]], sub[~sub["opposing"]]
        od, sd = o[o["can_drop"]], s[s["can_drop"]]
        print(f"{b:>8} {len(o):>7} {len(s):>7} {o['revised'].mean():>10.4f} "
              f"{s['revised'].mean():>10.4f} {od['dropped'].mean():>9.4f} "
              f"{sd['dropped'].mean():>9.4f}")

    d_rev = pooled_diff(ev, "revised")
    ci_rev = boot_ci(ev, "revised")
    evd = ev[ev["can_drop"]]
    d_drop = pooled_diff(evd, "dropped")
    ci_drop = boot_ci(evd, "dropped")
    print(f"\nP1 primary  — revise-within-7d, opposing−supporting (pooled, "
          f"distance-matched): {d_rev:+.4f}  95% CI [{ci_rev[0]:+.4f}, {ci_rev[1]:+.4f}]")
    print(f"P1 secondary — dropout,          opposing−supporting: "
          f"{d_drop:+.4f}  95% CI [{ci_drop[0]:+.4f}, {ci_drop[1]:+.4f}]")

    # S1: among revisions, movement toward the exposer
    rev = ev[ev["revised"] & ev["p_next"].notna()].copy()
    rev["toward"] = (rev["p_next"] - rev["p_u"]) * (rev["p_v"] - rev["p_u"]) > 0
    d_tow = pooled_diff(rev, "toward")
    ci_tow = boot_ci(rev, "toward")
    print(f"S1 — revisions moving toward exposer, opposing−supporting: "
          f"{d_tow:+.4f}  95% CI [{ci_tow[0]:+.4f}, {ci_tow[1]:+.4f}]")

    # figure
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    x = np.arange(len(BIN_LABELS))
    for ax, outcome, sub, title in [
            (axes[0], "revised", ev, "revise within 7 d of exposure"),
            (axes[1], "dropped", evd, "never forecast the question again")]:
        for opp, lab, c in [(True, "opposing (sign barrier)", "C3"),
                            (False, "supporting (same side)", "C0")]:
            rates, los, his = [], [], []
            for b in BIN_LABELS:
                s = sub[(sub["bin"] == b) & (sub["opposing"] == opp)][outcome]
                p, n = (s.mean(), len(s)) if len(s) else (np.nan, 0)
                se = np.sqrt(p * (1 - p) / n) if n else np.nan
                rates.append(p); los.append(p - 1.96 * se); his.append(p + 1.96 * se)
            ax.errorbar(x, rates, yerr=[np.array(rates) - np.array(los),
                                        np.array(his) - np.array(rates)],
                        fmt="o-", color=c, label=lab, capsize=3)
        ax.set_xticks(x, BIN_LABELS)
        ax.set_xlabel("|p_teammate − p_own| (distance-matched)")
        ax.set_ylabel(f"P({outcome})")
        ax.set_title(title)
        ax.legend(fontsize=8)
    fig.suptitle("exp009 — GJP teams: engagement after opposing vs supporting exposure")
    fig.tight_layout()
    out = FIGDIR / "exp009_conflict_exposure.png"
    fig.savefig(out, dpi=130)
    print(f"figure saved: {out}")


if __name__ == "__main__":
    main()
