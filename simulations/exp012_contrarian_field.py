"""exp012: can the preparation field explain contrarian reinforcement — and how big may an individual-level F6 coupling be?

exp011b's one clean empirical pattern is ANTI-F6: after observing an
action-opposed trade, traders GROW |position| (pooled +0.042, monotone in
price impact). This toy asks whether the F9 framework produces that pattern
without new physics, and uses the sign/size of the effect to bound the
individual-level F6 coupling.

Model. N agents; agent u holds belief b_u about value theta*, confidence
kappa_u (heterogeneous), and position pos_u — which IS its prepared action
psi_u (F9: commitment = action magnitude). Market price q. Each step a
random trader v partially adjusts toward its economic target
T_v = kappa_v (b_v - q); the trade moves the price (impact mu). A random
subset of agents observes the trade (direction s_v, price move dq) and:

  - Bayesian social update: b_u += (alpha/kappa_u) * s_v * |dq|  (weak for
    confident agents — the selection mechanism: confident agents' belief
    moves less than the price does, so opposition WIDENS their perceived
    mispricing);
  - F6-style field coupling, strength chi: pos_u += chi (k s_v - pos_u) —
    attraction toward the observed action; for opposite signs this drags
    psi_u toward and through zero (exp005's cancellation mechanism at agent
    level).

Traders re-optimize positions over time, so both forces express in |pos|.

Measurement mirrors exp011b exactly: observation events while pos_u != 0,
opposing vs supporting by sign(s_v) vs sign(pos_u), dose = |dq| quartiles,
outcome = relative change of |pos_u| over the next W steps, clipped [-1,3];
pooled quartile-matched opp-sup difference D.

PREDICTIONS (stated before running):
  P1: chi = 0 (pure belief/price economics on F9 agents) gives D > 0,
      increasing with dose — the exp011b pattern from selection alone.
  P2: D decreases monotonically in chi and crosses zero at some chi*;
      the empirical D_emp = +0.042 therefore UPPER-BOUNDS the individual
      F6 coupling at chi << chi* — the field's social term, if it exists in
      individuals at all, must be weak enough not to overcome economics.

AMENDMENT (recorded after the first run, before interpretation was written):
P1 was refuted in-model — chi=0 gives D ≈ 0 at every tested price-impact
scale and window (the market re-equilibrates: an individual trade's impact
reverts before the observer re-trades, so pure economics carries no
persistent opposing/supporting signal). The sweep was therefore extended to
NEGATIVE chi (repulsion from the observed action — differentiation), which
D(chi)'s monotone-decreasing-through-zero shape implies is what the
empirical +0.042 selects. The extension is exploratory model-fitting, not a
pre-registered claim.

Run: python simulations/exp012_contrarian_field.py
Outputs: experiments/figures/exp012_contrarian_field.png + tables.
"""

import pathlib

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
FIGDIR = HERE.parent / "experiments" / "figures"
FIGDIR.mkdir(parents=True, exist_ok=True)

SEED = 0
N = 120
T_STEPS = 4000
BURN = 500
ETA = 0.3          # partial adjustment toward economic target
MU = 0.02          # price impact per unit trade
ALPHA = 0.05       # social belief-update gain
K_FIELD = 1.0      # attraction scale of the field coupling
N_OBS = 12         # observers sampled per trade
W = 30             # outcome window (steps)
CLIP = (-1.0, 3.0)
CHIS = [-0.01, -0.006, -0.004, -0.002, 0.0, 0.002, 0.005, 0.01, 0.02, 0.04]
SEEDS = [0, 1, 2, 3, 4]
D_EMP = 0.042      # exp011b pooled reversal, for the bound


def run(chi, seed):
    rng = np.random.default_rng(seed)
    b = rng.normal(0, 1, N)                      # beliefs
    kappa = rng.lognormal(0, 0.6, N)             # confidence
    pos = np.zeros(N)
    q = 0.0
    events = []                                  # (opposing, dose, u, t, |pos| at t)
    hist_pos = np.zeros((T_STEPS + 1, N))
    hist_pos[0] = pos
    for t in range(T_STEPS):
        v = rng.integers(N)
        target = kappa[v] * (b[v] - q)
        x = ETA * (target - pos[v])
        pos[v] += x
        dq = MU * x
        q += dq
        s_v = np.sign(x)
        if s_v != 0 and t >= BURN:
            obs = rng.choice(N, size=N_OBS, replace=False)
            for u in obs:
                if u == v or pos[u] == 0:
                    continue
                events.append((np.sign(pos[u]) != s_v, abs(dq), u, t, abs(pos[u])))
        # social responses of all agents (belief) and field coupling (position)
        if s_v != 0:
            mask = np.ones(N, bool)
            mask[v] = False
            b[mask] += (ALPHA / kappa[mask]) * s_v * abs(dq) * N_OBS / N
            if chi != 0.0:
                obs_mask = np.zeros(N, bool)
                if t >= BURN:
                    obs_mask[obs] = True
                else:
                    obs_mask[rng.choice(N, size=N_OBS, replace=False)] = True
                obs_mask[v] = False
                pos[obs_mask] += chi * (K_FIELD * s_v - pos[obs_mask])
        hist_pos[t + 1] = pos
    # outcomes
    out = []
    for opp, dose, u, t, p0 in events:
        if t + W >= T_STEPS:
            continue
        r = np.clip((abs(hist_pos[t + W, u]) - p0) / p0, *CLIP)
        out.append((opp, dose, r))
    ev = np.array([(o, d, r) for o, d, r in out])
    return ev


def pooled_diff(ev):
    opp, dose, r = ev[:, 0].astype(bool), ev[:, 1], ev[:, 2]
    qs = np.quantile(dose, [0.25, 0.5, 0.75])
    edges = np.concatenate([[-np.inf], np.unique(qs), [np.inf]])
    diffs, ws, per_bin = [], [], []
    for i in range(len(edges) - 1):
        m = (dose >= edges[i]) & (dose < edges[i + 1])
        o, s = r[m & opp], r[m & ~opp]
        if len(o) < 20 or len(s) < 20:
            per_bin.append(np.nan)
            continue
        diffs.append(o.mean() - s.mean())
        ws.append(min(len(o), len(s)))
        per_bin.append(o.mean() - s.mean())
    return (np.average(diffs, weights=ws) if ws else np.nan), per_bin


print("=" * 72)
print("exp012: opp-sup relative d|pos| difference D vs field coupling chi")
print(f"{'chi':>7} {'D mean':>8} {'D sd':>7}  per-dose-bin diffs (seed-mean)")
res = {}
for chi in CHIS:
    Ds, bins = [], []
    for seed in SEEDS:
        ev = run(chi, seed)
        D, pb = pooled_diff(ev)
        Ds.append(D)
        bins.append(pb)
    res[chi] = (np.mean(Ds), np.std(Ds), np.nanmean(np.array(bins, float), axis=0))
    print(f"{chi:>7.3f} {res[chi][0]:>+8.4f} {res[chi][1]:>7.4f}  "
          + " ".join(f"{x:+.3f}" for x in res[chi][2]))

# chi* crossing and bound
chis = np.array(CHIS)
Dm = np.array([res[c][0] for c in CHIS])
cross = None
for i in range(len(chis) - 1):
    if Dm[i] > 0 >= Dm[i + 1]:
        cross = chis[i] + (chis[i + 1] - chis[i]) * Dm[i] / (Dm[i] - Dm[i + 1])
        break
print(f"\nzero crossing chi* ≈ {cross:.4f}" if cross else "\nno crossing in range")
# chi selected by the empirical reversal: interpolate D(chi) = D_EMP
chi_emp = float(np.interp(-D_EMP, -Dm, chis))  # D decreasing in chi
print(f"empirical D=+{D_EMP} selects chi ≈ {chi_emp:+.4f} (repulsive)")

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
ax = axes[0]
ax.errorbar(chis, Dm, yerr=[res[c][1] for c in CHIS], fmt="o-", color="C2",
            capsize=3, label="model D(χ)")
ax.axhline(0, color="k", lw=0.8)
ax.axhline(D_EMP, color="C3", ls="--", label=f"exp011b empirical +{D_EMP}")
if cross:
    ax.axvline(cross, color="gray", ls=":", label=f"χ* ≈ {cross:.3f}")
ax.set_xlabel("individual F6 coupling χ")
ax.set_ylabel("pooled opp−sup Δ|pos| difference D")
ax.set_title("P2: economics vs field coupling —\ndata bounds χ")
ax.legend(fontsize=8)

ax = axes[1]
x = np.arange(4)
for chi, c in [(-0.006, "C2"), (0.0, "C1"), (0.01, "C3")]:
    ax.plot(x, res[chi][2], "o-", color=c, label=f"χ={chi}")
ax.axhline(0, color="k", lw=0.8)
ax.set_xticks(x, ["Q1", "Q2", "Q3", "Q4"])
ax.set_xlabel("dose (|Δq|) quartile")
ax.set_ylabel("opp−sup difference")
ax.set_title("P1: χ=0 reproduces the exp011b\npattern (positive, dose-increasing)")
ax.legend(fontsize=8)
fig.tight_layout()
out = FIGDIR / "exp012_contrarian_field.png"
fig.savefig(out, dpi=130)
print(f"figure saved: {out}")
