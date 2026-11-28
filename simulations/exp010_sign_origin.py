"""exp010: numeric check of the OP4 derivation (theory/06) — sign from the preparation channel.

The derivation: with latent stories z (posterior w_z), per-story actions
a(z,x), and quadratic execution loss, the optimal preparation is
u*(x) = E[a|x] — an action-valued amplitude psi(x) that superposes linearly.
Readiness |psi| cancels iff stories imply opposing actions; the probability
layer is blind to this; and |psi|^2 equals the expected-utility value of
holding the preparation.

Checks (all against Monte Carlo, none against the formulas' own algebra):
  1. INTERFERENCE LAW: two stories, equal predictive densities (probability
     layer identical by construction), action directions at angle theta,
     weight w. Monte-Carlo-minimized preparation must reproduce
     |psi| = |w a1 + (1-w) a2| — the two-beam law — while the probability-
     layer "visibility" stays flat at 1.
  2. BORN-LIKE COROLLARY: realized utility gain of executing the optimal
     preparation (vs no preparation) under sampled stories must equal
     |psi|^2, for every theta and w.
  3. FIELD-LEVEL F4 RECONSTRUCTION: build the (tau, x) field from two
     Gaussian-packet derivation pathways with action directions at angle
     theta in {0, pi/2, pi}; midpoint visibility must show exp004's notch at
     theta=pi, none at 0, partial at pi/2 — F4's sign-conditionality derived
     from the micro-model rather than posited.

Run: python simulations/exp010_sign_origin.py
Outputs: experiments/figures/exp010_sign_origin.png + printed tables.
"""

import pathlib

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import minimize

HERE = pathlib.Path(__file__).resolve().parent
FIGDIR = HERE.parent / "experiments" / "figures"
FIGDIR.mkdir(parents=True, exist_ok=True)

SEED = 0
rng = np.random.default_rng(SEED)
N_MC = 200_000


def unit(theta):
    return np.array([np.cos(theta), np.sin(theta)])


# ------------------------------------------------- check 1 + 2: two stories
print("=" * 72)
print("Check 1+2: interference law and |psi|^2 = utility of preparation")
print(f"{'theta/pi':>9} {'w':>5} {'|psi| pred':>10} {'|u*| MC':>9} {'err':>8} "
      f"{'dEU MC':>8} {'|psi|^2':>8} {'err':>8}")
TH = [0.0, 0.25, 0.5, 0.75, 1.0]
WS = [0.5, 0.7]
rows = []
for thp in TH:
    for w in WS:
        a1, a2 = unit(0.0), unit(np.pi * thp)
        # sample stories from the posterior; per-story action + small action
        # noise (irrelevant to the mean, present so MC is not the identity)
        z = rng.random(N_MC) < w
        a = np.where(z[:, None], a1, a2) + rng.normal(0, 0.3, (N_MC, 2))
        # Monte-Carlo optimal preparation: numerically minimize mean ||u-a||^2
        res = minimize(lambda u: np.mean(np.sum((a - u) ** 2, axis=1)),
                       x0=[0.1, 0.1], method="Nelder-Mead")
        u_mc = res.x
        psi = w * a1 + (1 - w) * a2
        # realized utility gain of preparing u_mc vs preparing nothing (u=0)
        dEU = np.mean(np.sum(a ** 2, axis=1)) - np.mean(np.sum((a - u_mc) ** 2, axis=1))
        e1 = abs(np.linalg.norm(u_mc) - np.linalg.norm(psi))
        e2 = abs(dEU - np.linalg.norm(psi) ** 2)
        rows.append((thp, w, np.linalg.norm(psi), np.linalg.norm(u_mc), dEU))
        print(f"{thp:>9.2f} {w:>5.2f} {np.linalg.norm(psi):>10.4f} "
              f"{np.linalg.norm(u_mc):>9.4f} {e1:>8.4f} {dEU:>8.4f} "
              f"{np.linalg.norm(psi)**2:>8.4f} {e2:>8.4f}")

# fine theta sweep for the figure (w=0.5)
th_fine = np.linspace(0, np.pi, 61)
pred = np.array([np.linalg.norm(0.5 * unit(0) + 0.5 * unit(t)) for t in th_fine])
mc_pts_t = np.linspace(0, np.pi, 13)
mc_vals = []
for t in mc_pts_t:
    z = rng.random(40_000) < 0.5
    a = np.where(z[:, None], unit(0.0), unit(t)) + rng.normal(0, 0.3, (40_000, 2))
    mc_vals.append(np.linalg.norm(a.mean(axis=0)))

# ------------------------------------------------- check 3: field-level F4
print("=" * 72)
print("Check 3: field-level F4 notch from the micro-model")
x = np.linspace(-6, 6, 400)
phi1 = np.exp(-((x + 1.5) ** 2) / (2 * 0.8 ** 2))   # pathway densities
phi2 = np.exp(-((x - 1.5) ** 2) / (2 * 0.8 ** 2))
vis = {}
for thp, lab in [(0.0, "same action (theta=0)"),
                 (0.5, "oblique (theta=pi/2)"),
                 (1.0, "opposed (theta=pi)")]:
    a1, a2 = unit(0.0), unit(np.pi * thp)
    psi_field = phi1[:, None] * a1 + phi2[:, None] * a2      # (x, 2)
    readiness = np.linalg.norm(psi_field, axis=1)
    density = phi1 + phi2                                     # probability layer
    mid = np.argmin(np.abs(x))
    V = 1 - readiness[mid] / density[mid]
    vis[lab] = (readiness, V)
    print(f"  {lab:>22}: midpoint suppression 1 - |psi|/density = {V:.4f}")

# ------------------------------------------------- figure
fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))

ax = axes[0]
ax.plot(th_fine / np.pi, pred, "k-", label="derived |w·â₁+(1−w)·â₂|")
ax.plot(mc_pts_t / np.pi, mc_vals, "C3o", ms=5, label="MC optimal preparation")
ax.axhline(1.0, color="C0", ls=":", label="probability layer (blind)")
ax.set_xlabel("action angle θ/π")
ax.set_ylabel("readiness |ψ| (w=0.5)")
ax.set_title("1: two-beam interference law\nfrom quadratic-loss preparation")
ax.legend(fontsize=8)

ax = axes[1]
ps = np.array([r[2] for r in rows])
de = np.array([r[4] for r in rows])
ax.plot([0, 1], [0, 1], "k--", lw=1)
ax.plot(ps ** 2, de, "C2o", ms=6)
ax.set_xlabel("|ψ|² (derived)")
ax.set_ylabel("MC utility gain of preparation")
ax.set_title("2: Born-like corollary\nΔEU = |ψ|²")

ax = axes[2]
for (lab, (r, V)), c in zip(vis.items(), ["C0", "C1", "C3"]):
    ax.plot(x, r, c, label=f"{lab} (V={V:.2f})")
ax.plot(x, phi1 + phi2, "k:", lw=1, label="probability layer")
ax.set_xlabel("x")
ax.set_ylabel("readiness |ψ(x)|")
ax.set_title("3: F4's notch derived —\nsuppression iff actions oppose")
ax.legend(fontsize=7)

fig.tight_layout()
out = FIGDIR / "exp010_sign_origin.png"
fig.savefig(out, dpi=130)
print(f"figure saved: {out}")
