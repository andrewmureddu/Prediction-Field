"""exp011b POST-HOC ROBUSTNESS AUDIT (written after exp011b's results, before interpretation).

exp011b Part A returned a HIT on the lum holdout (C_retrade = -0.039,
CI [-0.068, -0.011]; pooled retrade diff -0.056). Before interpreting, the
M1 discipline flagged a mechanical confound specific to double-auction
markets: the "opposing trade" following your own is often the COUNTERPARTY
FILLING YOUR ORDER — opposing by construction — after which you mechanically
have less reason to re-trade (your intended transaction is complete), with
larger fills satisfying more demand (a fake dose effect).

The lum files identify counterparties (order.ID / matching.order.ID, with
ownership recoverable for 100% of trades). This script rebuilds Part A's
events EXCLUDING every exposure event in which v's trade filled u's own
order, and recomputes the pre-registered statistics.

Result (recorded in exp011b's writeup): the effect vanishes entirely —
pooled retrade diff -0.0004 CI [-0.015, +0.015]; C_retrade -0.015
CI [-0.058, +0.029]; dropout likewise null. The holdout HIT was the
mechanical artifact. 69% of the original 56,759 events were counterparty
fills, which also explains the anomalous opposing-majority (39,358 of
56,759) in the raw event set.

Run: python simulations/exp011b_robustness_counterparty.py
"""

import pathlib
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import exp011b_dose_and_position as m


def main():
    data = m.find_data()
    ifps = pd.read_csv(data / "ifps.csv")
    ifps["base"] = ifps["ifp_id"].astype(str).str.split("-").str[0].astype(int)
    binary = set(ifps.loc[ifps["n_opts"] == 2, "base"])
    frames = []
    for f in m.LUM_FILES:
        df = pd.read_csv(data / f, low_memory=False)
        df.columns = [c.lower() for c in df.columns]
        oid = pd.to_numeric(df.get("order.id"), errors="coerce")
        own = pd.DataFrame({"oid": oid, "user": df["user.id"]}).dropna()
        ownmap = dict(zip(own["oid"], own["user"]))
        df = df[df["op.type"].str.lower() == "trade"]
        if "by.agent" in df.columns:
            df = df[~m.truthy(df["by.agent"])]
        buy = df["buy"] if "buy" in df.columns else df["isbuy"]
        lng = df["long"] if "long" in df.columns else df["islong"]
        qty = df["qty"] if "qty" in df.columns else df["trade.qty"]
        mid = pd.to_numeric(df.get("matching.order.id"), errors="coerce")
        out = pd.DataFrame({
            "market": df["ifpid"].astype(int), "user": df["user.id"],
            "ts": pd.to_datetime(df["timestamp"], errors="coerce", format="mixed"),
            "qty": pd.to_numeric(qty, errors="coerce"),
            "sign": np.where(m.truthy(buy) == m.truthy(lng), 1, -1),
            "outcome": df["outcome"].astype(str).str.strip().str.lower(),
            "counterparty": mid.map(ownmap), "file": f})
        out = out[out["market"].isin(binary) & out["outcome"].isin(["a", "b"])]
        out.loc[out["outcome"] == "b", "sign"] *= -1
        frames.append(out.dropna(subset=["ts", "qty"]))
    lum = pd.concat(frames, ignore_index=True).sort_values("ts")
    print("share of trades with identified counterparty:",
          round(lum["counterparty"].notna().mean(), 3))

    events = []
    day = pd.Timedelta(days=1)
    for (f, mkt), g in lum.groupby(["file", "market"], sort=False):
        g = g.sort_values("ts")
        users = g["user"].to_numpy()
        ts = g["ts"].to_numpy()
        signs = g["sign"].to_numpy()
        doses = g["qty"].to_numpy()
        cps = g["counterparty"].to_numpy()
        close = ts[-1]
        order = {u: np.flatnonzero(users == u) for u in np.unique(users)}
        pos, pending = {}, {}
        for i in range(len(g)):
            v, t_v, s_v, dose, cp = users[i], ts[i], signs[i], doses[i], cps[i]
            for u in list(pending.keys()):
                if u == v or not pending[u]:
                    continue
                pending[u] = False
                p_u = pos.get(u, 0)
                if p_u == 0:
                    continue
                if cp == u:      # v filled u's own order -> mechanical, exclude
                    continue
                if close < t_v + pd.Timedelta(days=m.REVISE_DAYS):
                    continue
                ui = order[u]
                nxt = ui[ts[ui] > t_v]
                revised = len(nxt) > 0 and (ts[nxt[0]] - t_v) / day <= m.REVISE_DAYS
                can_drop = close >= t_v + pd.Timedelta(days=m.DROPOUT_DAYS)
                events.append((f, mkt, u, np.sign(p_u) != s_v, dose,
                               revised, can_drop, len(nxt) == 0, np.nan))
            pos[v] = pos.get(v, 0) + s_v * doses[i]
            pending[v] = True
    ev = pd.DataFrame(events, columns=["file", "market", "user", "opposing",
                                       "dose", "revised", "can_drop",
                                       "dropped", "dpos"])
    ev, lab = m.add_bins(ev)
    print(f"events after excluding counterparty fills: {len(ev)} "
          f"(opposing {int(ev['opposing'].sum())})")
    m.table(ev, lab, ["revised", "dropped"])
    cR = m.contrast(ev, "revised", lab)
    ciR = m.boot(ev, lambda e: m.contrast(e, "revised", lab))
    pR = m.pooled(ev, "revised", lab)
    ciP = m.boot(ev, lambda e: m.pooled(e, "revised", lab))
    evd = ev[ev["can_drop"]]
    cD = m.contrast(evd, "dropped", lab)
    ciD = m.boot(evd, lambda e: m.contrast(e, "dropped", lab))
    pD = m.pooled(evd, "dropped", lab)
    ciPD = m.boot(evd, lambda e: m.pooled(e, "dropped", lab))
    print(f"ROBUST C_retrade (top-bottom bin) = {cR:+.4f} CI [{ciR[0]:+.4f}, {ciR[1]:+.4f}]")
    print(f"ROBUST pooled retrade diff        = {pR:+.4f} CI [{ciP[0]:+.4f}, {ciP[1]:+.4f}]")
    print(f"ROBUST C_dropout                  = {cD:+.4f} CI [{ciD[0]:+.4f}, {ciD[1]:+.4f}]")
    print(f"ROBUST pooled dropout diff        = {pD:+.4f} CI [{ciPD[0]:+.4f}, {ciPD[1]:+.4f}]")


if __name__ == "__main__":
    main()
