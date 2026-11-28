"""exp015: the D(τ) signature (F5, wishlist 3) — does revision variance track the world's mean reversion?

theory/03 DERIVED the confidence-diffusion profile D(τ) = (γ/2) e^{−2θτ}:
for a mean-reverting world (rate θ), internally-generated forecast noise is
CONTRACTED at long horizons — so the per-unit-time variance of forecast
revisions should fall with lead time τ at rate 2θ, be flat for
random-walk-like targets (θ≈0), and this REFUTED the v0 posit (which had
D increasing with τ). This is the first real-data test of the non-social,
derivation-backed sector.

The quantitative form makes the discriminating fingerprint a CORRELATION,
not an overall slope: news flow ramping toward resolution predicts falling
variance-with-τ for EVERY question; the derivation predicts each question's
τ-slope tracks that question's OWN mean-reversion rate θ.

Data: GJP survey forecasts yr1-4 (primary), Metaculus dump (secondary),
binary questions, log-odds transform (p clipped [0.02, 0.98]).

Per question q:
  θ̂_q  — crowd-based: daily median log-odds series over the FIRST 60% of
         the question's life (semi-independent of the revision measure);
         AR(1) pullback: OLS of Δℓ_d on (ℓ_d − mean ℓ), θ̂ = −coef, per day.
         Require ≥ 20 days. θ̂ clipped to [−0.1, 0.5].
  β_q  — individual-based: consecutive same-user forecast pairs with gap
         Δt ∈ [0.25, 14] d; revision rate v = (Δℓ)²/Δt at lead time
         τ = days to actual close; τ bins {0-7, 7-14, 14-30, 30-60, 60-120,
         120-240}; β_q = OLS slope of ln(mean v) on bin-center τ over bins
         with ≥ 20 revisions; require ≥ 3 such bins.

PRE-REGISTERED PREDICTIONS (before any outcome computed):
  P1 (derived D(τ)): Spearman ρ(β_q, θ̂_q) < 0 with 95% bootstrap CI
     (over questions) excluding 0 — more mean-reverting questions have more
     steeply falling revision variance with horizon.
  P0 (news-clock alternative): β_q generally < 0 but UNCORRELATED with θ̂_q.
  Descriptive (quantitative check, not gated): OLS of β_q on θ̂_q should
     have coefficient ≈ −2 if the derivation is quantitatively right.

Confounds declared: bounded-probability geometry near resolution (log-odds
mitigates; clipped extremes dropped); news intensity may correlate with the
crowd process's apparent θ (partial circularity — mitigated by estimating θ
from the early window and crowd medians vs revisions from individuals over
the whole life); θ̂ measures the forecast process, not the world directly
(it is the predictor-accessible proxy).

Run: python simulations/exp015_D_tau_signature.py
Outputs: experiments/figures/exp015_D_tau.png + tables.
"""

import os
import pathlib
import zipfile

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import spearmanr

HERE = pathlib.Path(__file__).resolve().parent
FIGDIR = HERE.parent / "experiments" / "figures"
FIGDIR.mkdir(parents=True, exist_ok=True)

SEED = 0
rng = np.random.default_rng(SEED)
N_BOOT = 2000
P_CLIP = (0.02, 0.98)
GAP = (0.25, 14.0)
TAU_BINS = [0, 7, 14, 30, 60, 120, 240]
MIN_REV_BIN = 20
MIN_BINS = 3
MIN_DAYS = 20
THETA_CLIP = (-0.1, 0.5)
EARLY_FRAC = 0.6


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


def logit(p):
    return np.log(p / (1 - p))


def load_gjp(data):
    ifps = pd.read_csv(data / "gjp" / "ifps.csv")
    ifps = ifps[ifps["n_opts"] == 2].copy()
    ifps["close"] = pd.to_datetime(ifps["date_closed"], errors="coerce")
    files = ["survey_fcasts.yr1.csv", "survey_fcasts.yr2.csv",
             "survey_fcasts.yr3.csv.zip", "survey_fcasts.yr4.csv.zip"]
    fr = []
    for f in files:
        df = pd.read_csv(data / "gjp" / f,
                         usecols=["ifp_id", "user_id", "value",
                                  "answer_option", "timestamp"])
        fr.append(df)
    fc = pd.concat(fr, ignore_index=True)
    fc["ts"] = pd.to_datetime(fc["timestamp"], errors="coerce", format="mixed")
    fc["p"] = np.where(fc["answer_option"] == "a", fc["value"], 1 - fc["value"])
    fc = fc.dropna(subset=["ts", "p"])
    fc = fc[(fc["p"] > 0) & (fc["p"] < 1)]
    fc = fc.merge(ifps[["ifp_id", "close"]], on="ifp_id").dropna(subset=["close"])
    fc = fc[fc["ts"] <= fc["close"]]
    return fc.rename(columns={"ifp_id": "q", "user_id": "u"})


def load_metaculus(data):
    z = zipfile.ZipFile(data / "metaculus" / "public.csv.zip")
    with z.open(z.namelist()[0]) as fh:
        df = pd.read_csv(fh, usecols=["question_id", "user_id", "probability",
                                      "timestamp", "close_time", "q_type"])
    df = df[df["q_type"].astype(str).isin(["0", "binary"])]
    df["ts"] = pd.to_datetime(df["timestamp"], errors="coerce", utc=True)
    df["close"] = pd.to_datetime(df["close_time"], errors="coerce", utc=True)
    df["p"] = pd.to_numeric(df["probability"], errors="coerce")
    df = df.dropna(subset=["ts", "close", "p"])
    df = df[(df["p"] > 0) & (df["p"] < 1) & (df["ts"] <= df["close"])]
    df["ts"] = df["ts"].dt.tz_localize(None)
    df["close"] = df["close"].dt.tz_localize(None)
    return df.rename(columns={"question_id": "q", "user_id": "u"})


def per_question_stats(fc):
    out = []
    day = pd.Timedelta(days=1)
    for q, g in fc.groupby("q", sort=False):
        g = g.sort_values("ts")
        pc = g["p"].clip(*P_CLIP)
        ell = logit(pc.to_numpy())
        dayix = ((g["ts"] - g["ts"].iloc[0]) / day).astype(int).to_numpy()
        close = g["close"].iloc[0]
        # theta from early-window daily crowd medians
        life = dayix.max()
        early = dayix <= EARLY_FRAC * life
        dd = pd.DataFrame({"d": dayix[early], "l": ell[early]})
        med = dd.groupby("d")["l"].median()
        if len(med) < MIN_DAYS:
            continue
        d = med.index.to_numpy(float)
        l = med.to_numpy()
        # AR(1) pullback on consecutive observed days
        keep = np.diff(d) == 1
        if keep.sum() < MIN_DAYS - 5:
            # allow gaps: use rate form dl/dt vs deviation
            dl = np.diff(l) / np.diff(d)
            dev = l[:-1] - l.mean()
        else:
            dl = np.diff(l)[keep]
            dev = (l[:-1] - l.mean())[keep]
        if len(dl) < 10 or np.std(dev) == 0:
            continue
        theta = float(np.clip(-np.polyfit(dev, dl, 1)[0], *THETA_CLIP))
        # individual revision-rate profile over the whole life
        g = g.assign(ell=ell, tau=((close - g["ts"]) / day).to_numpy())
        revs = []
        for _, gu in g.groupby("u", sort=False):
            if len(gu) < 2:
                continue
            e = gu["ell"].to_numpy()
            t = ((gu["ts"] - gu["ts"].iloc[0]) / day).to_numpy()
            tau = gu["tau"].to_numpy()
            dt = np.diff(t)
            m = (dt >= GAP[0]) & (dt <= GAP[1])
            v = (np.diff(e) ** 2)[m] / dt[m]
            revs += list(zip(tau[1:][m], v))
        if not revs:
            continue
        rt = np.array([r[0] for r in revs])
        rv = np.array([r[1] for r in revs])
        xs, ys = [], []
        for i in range(len(TAU_BINS) - 1):
            mm = (rt >= TAU_BINS[i]) & (rt < TAU_BINS[i + 1])
            if mm.sum() >= MIN_REV_BIN and rv[mm].mean() > 0:
                xs.append((TAU_BINS[i] + TAU_BINS[i + 1]) / 2)
                ys.append(np.log(rv[mm].mean()))
        if len(xs) < MIN_BINS:
            continue
        beta = float(np.polyfit(xs, ys, 1)[0])
        out.append((q, theta, beta, len(rt)))
    return pd.DataFrame(out, columns=["q", "theta", "beta", "n_rev"])


def analyze(name, st):
    print(f"\n--- {name}: {len(st)} questions with (theta, beta) "
          f"(median revisions/question {st['n_rev'].median():.0f})")
    rho, _ = spearmanr(st["beta"], st["theta"])
    boots = []
    idx = np.arange(len(st))
    for _ in range(N_BOOT):
        pick = rng.choice(idx, size=len(idx), replace=True)
        r, _ = spearmanr(st["beta"].to_numpy()[pick], st["theta"].to_numpy()[pick])
        boots.append(r)
    ci = np.percentile(boots, [2.5, 97.5])
    coef = np.polyfit(st["theta"], st["beta"], 1)[0]
    print(f"P1: Spearman rho(beta, theta) = {rho:+.3f}  "
          f"95% CI [{ci[0]:+.3f}, {ci[1]:+.3f}]  (predicted < 0)")
    print(f"share beta<0: {(st['beta'] < 0).mean():.2f} "
          f"(P0 expects mostly negative regardless)")
    print(f"descriptive: OLS beta-on-theta coefficient = {coef:+.2f} "
          f"(derivation predicts ≈ -2)")
    return rho, ci, coef


def main():
    data = find_data()
    print(f"data: {data}")
    results = {}
    st_g = per_question_stats(load_gjp(data))
    results["GJP (primary)"] = (st_g, *analyze("GJP (primary)", st_g))
    try:
        st_m = per_question_stats(load_metaculus(data))
        results["Metaculus (secondary)"] = (st_m, *analyze("Metaculus (secondary)", st_m))
    except Exception as e:  # secondary stratum is best-effort
        print(f"Metaculus stratum failed: {e}")

    fig, axes = plt.subplots(1, len(results), figsize=(6 * len(results), 4.4),
                             squeeze=False)
    for ax, (name, (st, rho, ci, coef)) in zip(axes[0], results.items()):
        ax.scatter(st["theta"], st["beta"], s=12, alpha=0.5, color="C0")
        xs = np.linspace(st["theta"].min(), st["theta"].max(), 10)
        ax.plot(xs, np.poly1d(np.polyfit(st["theta"], st["beta"], 1))(xs),
                "C3-", label=f"OLS (coef {coef:+.2f})")
        ax.plot(xs, -2 * xs + np.median(st["beta"] + 2 * st["theta"]), "k--",
                lw=1, label="derived slope −2θ")
        ax.axhline(0, color="k", lw=0.6)
        ax.set_xlabel("crowd mean-reversion θ̂ (early window)")
        ax.set_ylabel("revision-variance τ-slope β")
        ax.set_title(f"{name}\nρ = {rho:+.3f} CI [{ci[0]:+.3f}, {ci[1]:+.3f}]")
        ax.legend(fontsize=8)
    fig.suptitle("exp015 — D(τ) signature: does the τ-profile track θ?")
    fig.tight_layout()
    out = FIGDIR / "exp015_D_tau.png"
    fig.savefig(out, dpi=130)
    print(f"\nfigure saved: {out}")


if __name__ == "__main__":
    main()
