"""exp008: resource theory of commitment (OP3) — is decay a congestion price?

theory/03 proved lambda (commitment decay) and m(tau) < 1 cannot come from
inference: Bayesian densities normalize and nothing decays. OP3 asks for a
resource theory. The minimal one tested here: anticipations are injected at
the horizon at mass rate g, advect toward arrival (F5), and the predictor can
sustain at most a total commitment budget B. When the standing stock would
exceed B, commitment is attenuated to fit. Nothing else is posited — no
intrinsic lambda anywhere in the model.

Derived predictions (checked in writing in theory/05 before this run):

  P1 (congestion law): with uniform (proportional) attenuation, the effective
     per-item decay rate lambda is 0 below capacity (g*tau_max <= B) and
     above it solves  g(1 - e^{-lambda tau_max})/lambda = B  — i.e. lambda is
     a congestion shadow price set by (g, B, tau_max), not an intrinsic
     constant. Overload limit: lambda -> g/B.
  P2 (commitment profile): steady state m(tau) = g e^{-lambda (tau_max-tau)}
     — maximal at injection, ERODING toward arrival: under value-blind
     attenuation the anticipations closest to paying off are the most eroded.
  P3 (value-weighted attention): if attenuation protects valuable horizons —
     rate Lambda/w(tau) with w(tau) = e^{-rho tau} — the steady profile is
     m(tau) = g exp(-(Lambda/rho)(e^{rho tau_max} - e^{rho tau})): erosion is
     front-loaded at far horizons and near-arrival commitment is preserved.
  P4 (conflict under budget): a BINDING budget converts the F6 conflict sink
     into reallocation — cancelled commitment frees budget that reflows to
     survivors, pinning total mass at B. So net silencing (exp005) and
     budget-bound prediction are mutually exclusive: a sharp discriminator
     for what F6's real-world signature would mean.

Parts:
  A: g x B sweep, uniform attenuation; fit lambda_eff from the log-profile
     slope, compare to the P1 root, check the lambda=0 underload region.
  B: value-weighted attenuation; compare measured profile to the P3 form.
  C: signed two-camp cancellation (F6 interaction) with budget off vs binding;
     total-mass trajectories.

Run: python simulations/exp008_resource_budget.py
Outputs: experiments/figures/exp008_*.png + summary tables.
"""

import pathlib

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import brentq

HERE = pathlib.Path(__file__).resolve().parent
FIGDIR = HERE.parent / "experiments" / "figures"
FIGDIR.mkdir(parents=True, exist_ok=True)

SEED = 0  # model is deterministic; seed kept for convention
np.random.seed(SEED)

TAU_MAX = 6.0
N_TAU = 120
DTAU = TAU_MAX / N_TAU
DT = DTAU          # advection shifts exactly one cell per step
T_STEPS = 4000     # long enough for steady state (several residence times)


def lambda_pred(g, B, tau_max=TAU_MAX):
    """P1: congestion decay rate. 0 below capacity, else root of
    g(1-e^{-lam tau_max})/lam = B."""
    if g * tau_max <= B * (1 + 1e-12):
        return 0.0
    f = lambda lam: g * (1 - np.exp(-lam * tau_max)) / lam - B
    return brentq(f, 1e-9, 1e3)


def run_uniform(g, B):
    """Injection at tau_max, advection, proportional attenuation to budget B.
    Returns steady profile m(tau) (mass per unit tau) and mass ledger."""
    m = np.zeros(N_TAU)  # m[i] = mass in cell i, cell i spans tau ~ (i+0.5)*DTAU
    expired = injected = attenuated = 0.0
    for _ in range(T_STEPS):
        expired += m[0]
        m[:-1] = m[1:]                    # advection: one cell toward tau=0
        m[-1] = g * DT                    # injection at the horizon
        injected += g * DT
        tot = m.sum()
        if tot > B:                       # budget: proportional attenuation
            attenuated += tot - B
            m *= B / tot
    return m, dict(expired=expired, injected=injected, attenuated=attenuated)


def run_weighted(g, B, rho):
    """Attenuation rate ~ Lambda/w(tau), w = e^{-rho tau}: protect near
    horizons. Lambda solved per step (Newton on the scalar budget equation)."""
    tau = (np.arange(N_TAU) + 0.5) * DTAU
    inv_w = np.exp(rho * tau)
    m = np.zeros(N_TAU)
    Lam_last = 0.1
    for _ in range(T_STEPS):
        m[:-1] = m[1:]
        m[-1] = g * DT
        tot = m.sum()
        if tot > B:
            # solve sum m_i exp(-Lam*inv_w_i*DT) = B for Lam >= 0
            f = lambda L: (m * np.exp(-L * inv_w * DT)).sum() - B
            hi = max(Lam_last * 4, 1.0)
            while f(hi) > 0:
                hi *= 4
            Lam = brentq(f, 0.0, hi)
            Lam_last = Lam
            m *= np.exp(-Lam * inv_w * DT)
    return (np.arange(N_TAU) + 0.5) * DTAU, m, Lam_last


def run_conflict(budget_on, kappa=0.6, g=0.2, B=0.6, t_steps=2000):
    """Two camps, opposite sign, same tau band. F6-style mutual cancellation:
    each cell loses kappa*min(m+, m-)*DT from both camps. Optional budget on
    the total |commitment| of both camps."""
    mp = np.zeros(N_TAU)
    mn = np.zeros(N_TAU)
    hist = []
    for _ in range(t_steps):
        for m in (mp, mn):
            m[:-1] = m[1:]
            m[-1] = g * DT
        cancel = kappa * np.minimum(mp, mn) * DT
        mp -= cancel
        mn -= cancel
        if budget_on:
            tot = mp.sum() + mn.sum()
            if tot > B:
                s = B / tot
                mp *= s
                mn *= s
        hist.append(mp.sum() + mn.sum())
    return np.array(hist)


# ---------------------------------------------------------------- Part A
print("=" * 72)
print("Part A: congestion law — lambda_eff vs predicted root, g x B sweep")
print(f"{'g':>6} {'B':>6} {'load g*tau/B':>12} {'lam_pred':>9} {'lam_fit':>9} "
      f"{'rel.err':>8} {'mass/B':>7}")
GS = [0.05, 0.1, 0.2, 0.4]
BS = [0.3, 0.6, 1.2, 2.4]
tau = (np.arange(N_TAU) + 0.5) * DTAU
rowsA = []
for g in GS:
    for B in BS:
        m, ledger = run_uniform(g, B)
        # M1 flux audit: injected must equal expired + attenuated + standing
        bal = ledger["injected"] - ledger["expired"] - ledger["attenuated"] - m.sum()
        assert abs(bal) < 1e-9 * ledger["injected"], f"mass leak: {bal}"
        lam_p = lambda_pred(g, B)
        dens = m / DTAU
        # fit slope of ln m(tau) over interior cells with meaningful mass
        sel = dens > dens.max() * 1e-6
        slope = np.polyfit(tau[sel], np.log(dens[sel]), 1)[0]
        lam_f = max(slope, 0.0)  # theory: d ln m / d tau = +lambda
        err = abs(lam_f - lam_p) / lam_p if lam_p > 0 else abs(lam_f)
        rowsA.append((g, B, g * TAU_MAX / B, lam_p, lam_f, err, m.sum() / B))
        print(f"{g:6.2f} {B:6.2f} {g*TAU_MAX/B:12.2f} {lam_p:9.4f} "
              f"{lam_f:9.4f} {err:8.4f} {m.sum()/B:7.3f}")

# ---------------------------------------------------------------- Part B
print("=" * 72)
print("Part B: value-weighted attention, w(tau)=e^{-rho tau}")
RHO = 0.5
gB, BB = 0.2, 0.6
tauB, mB, LamB = run_weighted(gB, BB, RHO)
densB = mB / DTAU
pred_shape = gB * np.exp(-(LamB / RHO) * (np.exp(RHO * TAU_MAX) - np.exp(RHO * tauB)))
sel = densB > densB.max() * 1e-8
relB = np.abs(densB[sel] - pred_shape[sel]) / pred_shape[sel]
print(f"steady Lambda = {LamB:.4f}; profile vs P3 form: median rel err "
      f"{np.median(relB):.4f}, max {relB.max():.4f} over {sel.sum()} cells")

# ---------------------------------------------------------------- Part C
print("=" * 72)
print("Part C: F6 conflict sink with budget off vs binding")
h_off = run_conflict(False)
h_on = run_conflict(True)
h_ctrl = run_conflict(False, kappa=0.0)   # no-conflict reference, no budget
print(f"final total mass: no-conflict {h_ctrl[-1]:.4f} | conflict, "
      f"no budget {h_off[-1]:.4f} | conflict, budget B=0.6 {h_on[-1]:.4f}")
print(f"conflict destroys {(1 - h_off[-1]/h_ctrl[-1])*100:.1f}% of mass "
      f"unbudgeted; binding budget pins mass at "
      f"{h_on[-1]/0.6:.4f} of B (reallocation)")

# ---------------------------------------------------------------- figures
fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))

ax = axes[0]
loads = np.array([r[2] for r in rowsA])
lp = np.array([r[3] for r in rowsA])
lf = np.array([r[4] for r in rowsA])
order = np.argsort(loads)
ax.plot(loads[order], lp[order], "k-", lw=1, label="P1 predicted root")
ax.plot(loads, lf, "o", ms=5, alpha=0.7, label="fitted from profile")
ax.axvline(1.0, color="gray", ls=":", lw=1)
ax.set_xlabel("load  g·τ_max / B")
ax.set_ylabel("decay rate λ")
ax.set_title("A: λ is a congestion price\n(0 below capacity, root above)")
ax.legend(fontsize=8)

ax = axes[1]
g_show, B_show = 0.2, 0.6
m_show, _ = run_uniform(g_show, B_show)
ax.plot(tau, m_show / DTAU, "C0-", label="uniform attenuation (sim)")
lam_show = lambda_pred(g_show, B_show)
ax.plot(tau, g_show * np.exp(-lam_show * (TAU_MAX - tau)), "k--",
        label="P2: g·e^{−λ(τ_max−τ)}")
ax.plot(tauB, densB, "C1-", label="value-weighted (sim)")
ax.plot(tauB, pred_shape, "k:", label="P3 form")
ax.set_xlabel("lead time τ")
ax.set_ylabel("commitment density m(τ)")
ax.set_title("B: commitment erodes with age;\nweighting shifts erosion to far horizons")
ax.legend(fontsize=8)

ax = axes[2]
t = np.arange(len(h_off)) * DT
ax.plot(t, h_ctrl, "gray", label="no conflict, no budget")
ax.plot(t, h_off, "C3-", label="conflict, no budget (F6 sink)")
ax.plot(t, h_on, "C2-", label="conflict, budget B=0.6")
ax.axhline(0.6, color="k", ls=":", lw=1)
ax.set_xlabel("t")
ax.set_ylabel("total commitment mass")
ax.set_title("C: binding budget turns the conflict\nsink into reallocation")
ax.legend(fontsize=8)

fig.tight_layout()
out = FIGDIR / "exp008_resource_budget.png"
fig.savefig(out, dpi=130)
print(f"figure saved: {out}")
