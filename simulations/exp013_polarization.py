"""exp013: population signature of the repulsive coupling — polarization as the third macroscopic regime.

exp012 calibrated the individual-level social coupling to the exp011b
reversal: chi ≈ -0.005, REPULSIVE (observers push their prepared action away
from observed ones). This toy asks what that coupling does at population
scale in exp005's two-camp geometry, producing the macroscopic fingerprint a
future camp-level data test must look for.

Model. K = 40 agents in two camps (prepared-action targets b_u ≈ +1.5 and
-1.5 with noise); scalar prepared action psi_u (F9). Dynamics per step:
generation/anchoring dpsi = g (b_u - psi_u), plus one observation of a
random neighbor v drawn from an observation graph with cross-camp edge
probability p_out (within-camp edges complete, as exp005):
psi_u += chi (k * sign(psi_v) - psi_u). chi < 0 = repulsion (empirical),
chi > 0 = F6-type attraction, chi = 0 = control.

Metrics at t_end (ratios to the same-chi p_out = 0 baseline, as in exp005):
  commitment = mean |psi|;  separation = |mean_+ - mean_-| of camp actions.

PREDICTIONS (stated before running):
  P1 (repulsion, chi = -0.005): commitment and separation GROW with p_out —
     polarization: cross-camp exposure feeds both camps' commitment. A third
     macroscopic regime, distinct from consensus (F2) and silencing (F6).
  P2 (attraction, chi = +0.005): commitment falls with p_out — reproduces
     exp005's F6 cancellation in this agent-level model (consistency check).
  P3 (chi = 0): flat in p_out.
  P4 (within-camp corollary of repulsion): at p_out = 0 the repulsive
     population sits BELOW its chi=0 commitment level — differentiation
     pressure erodes commitment inside an echo chamber; cross-camp contact
     restores it. (If this holds it is a distinctive, testable inversion:
     repulsion predicts echo chambers are commitment-ERODING, attraction
     predicts they are protective.)

Run: python simulations/exp013_polarization.py
Outputs: experiments/figures/exp013_polarization.png + table.
"""

import pathlib

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
FIGDIR = HERE.parent / "experiments" / "figures"
FIGDIR.mkdir(parents=True, exist_ok=True)

K = 40                       # agents, two camps of 20
T_STEPS = 4000
G = 0.05                     # anchoring rate toward own target
K_FIELD = 1.0
CHIS = [-0.005, 0.0, 0.005]
P_OUTS = [0.0, 0.15, 0.5, 1.0]
SEEDS = [0, 1, 2, 3, 4]
CAMP = np.repeat([1, -1], K // 2)


def make_graph(p_out, rng):
    A = np.zeros((K, K), bool)
    for i in range(K):
        for j in range(i + 1, K):
            if CAMP[i] == CAMP[j] or rng.random() < p_out:
                A[i, j] = A[j, i] = True
    np.fill_diagonal(A, False)
    return A


def run(chi, p_out, seed):
    rng = np.random.default_rng(seed)
    b = CAMP * (1.5 + rng.normal(0, 0.3, K))
    psi = b.copy()
    A = make_graph(p_out, rng)
    neigh = [np.flatnonzero(A[i]) for i in range(K)]
    for _ in range(T_STEPS):
        psi += G * (b - psi)
        for u in range(K):
            if len(neigh[u]) == 0:
                continue
            v = neigh[u][rng.integers(len(neigh[u]))]
            psi[u] += chi * (K_FIELD * np.sign(psi[v]) - psi[u])
    commit = np.abs(psi).mean()
    sep = abs(psi[CAMP == 1].mean() - psi[CAMP == -1].mean())
    return commit, sep


print("=" * 72)
print("exp013: commitment & separation vs p_out for chi in "
      f"{CHIS} (ratios to same-chi p_out=0)")
res = {}
for chi in CHIS:
    base_c = base_s = None
    for p in P_OUTS:
        cs = np.array([run(chi, p, s) for s in SEEDS])
        res[(chi, p)] = cs.mean(axis=0)
    print(f"\nchi = {chi:+.3f}")
    print(f"{'p_out':>6} {'commit':>8} {'sep':>8} {'commit/base':>12} {'sep/base':>9}")
    c0, s0 = res[(chi, 0.0)]
    for p in P_OUTS:
        c, s = res[(chi, p)]
        print(f"{p:>6.2f} {c:>8.4f} {s:>8.4f} {c/c0:>12.4f} {s/s0:>9.4f}")

# absolute comparison at p_out = 0 (P4)
print("\nP4 check — commitment at p_out=0:")
for chi in CHIS:
    print(f"  chi={chi:+.3f}: {res[(chi, 0.0)][0]:.4f}")

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
for ax, k_, lab in [(axes[0], 0, "commitment mean |ψ|"),
                    (axes[1], 1, "camp separation")]:
    for chi, c in zip(CHIS, ["C2", "C7", "C3"]):
        ys = [res[(chi, p)][k_] / res[(chi, 0.0)][k_] for p in P_OUTS]
        ax.plot(P_OUTS, ys, "o-", color=c, label=f"χ={chi:+.3f}")
    ax.axhline(1.0, color="k", lw=0.8, ls=":")
    ax.set_xlabel("cross-camp observation density p_out")
    ax.set_ylabel(f"{lab} (ratio to p_out=0)")
    ax.legend(fontsize=8)
axes[0].set_title("repulsion: exposure feeds commitment\nattraction: exposure destroys it")
axes[1].set_title("separation: polarization vs collapse")
fig.suptitle("exp013 — three macroscopic regimes of the social coupling")
fig.tight_layout()
out = FIGDIR / "exp013_polarization.png"
fig.savefig(out, dpi=130)
print(f"figure saved: {out}")
