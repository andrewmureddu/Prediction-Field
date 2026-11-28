"""exp017: contextuality audit of the prediction-field formalism (theory/08 Thread 1).

Part A: maximize CHSH S over signed bipartite fields and threshold readouts under the
        F9 rule p = psi^2 / Z (re-anchor settings are absorbed into thresholds — see
        correlator docstring). Prediction P1: S_max = 2.
Part B: sequential projection vs re-anchor measurements; order-effect magnitude and the
        Wang-Busemeyer QQ statistic (0 for all projective quantum measurements).

Run: python simulations/exp017_contextuality_bound.py
Outputs: experiments/figures/exp017_contextuality.png + printed tables.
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

N = 96
X = np.linspace(-4, 4, N)
K = 3  # signed packets in the bipartite field


def gauss(m, s=0.6):
    return np.exp(-((X - m) ** 2) / (2 * s * s))


def build_field(params):
    """psi(xA, xB) = sum_k c_k g(xA - mu_k) g(xB - nu_k), signed coefficients."""
    c = params[:K]
    mu = params[K:2 * K]
    nu = params[2 * K:3 * K]
    psi = np.zeros((N, N))
    for k in range(K):
        psi += c[k] * np.outer(gauss(mu[k]), gauss(nu[k]))
    return psi


def correlator(p, ca, cb):
    """E(a,b) under the F9 readout: threshold observables on the joint density.

    NOTE (gauge argument, part of the result): a local re-anchor shift of the field by
    d followed by a threshold at c gives identical statistics to thresholding the
    unshifted field at c + d (translation covariance; edge clipping aside). The exp002
    transformative settings are therefore absorbed into the thresholds — settings never
    change the basis, only the label — which is the LHV structure made manifest.
    """
    sa = np.sign(X - ca)
    sb = np.sign(X - cb)
    return float(sa @ p @ sb)


def chsh(params):
    psi = build_field(params[:3 * K])
    p = psi * psi
    z = p.sum()
    if z <= 0:
        return 0.0
    p = p / z
    ca, cap, cb, cbp = params[3 * K:3 * K + 4]
    return (correlator(p, ca, cb) + correlator(p, ca, cbp)
            + correlator(p, cap, cb) - correlator(p, cap, cbp))


def maximize_chsh(n_restarts=200):
    """Random-restart maximization of S over field parameters and thresholds."""
    best, vals = -np.inf, []
    npar = 3 * K + 4
    # include a hand-built singlet-like start: anti-correlated signed superposition
    singlet = np.concatenate([[1.0, -1.0, 0.0], [-1.2, 1.2, 0.0], [1.2, -1.2, 0.0],
                              np.zeros(4)])
    starts = [singlet] + [rng.uniform(-2, 2, npar) for _ in range(n_restarts - 1)]
    for s0 in starts:
        r = minimize(lambda p: -chsh(p), s0, method="Nelder-Mead",
                     options={"maxiter": 4000, "fatol": 1e-10, "xatol": 1e-6})
        vals.append(-r.fun)
        best = max(best, -r.fun)
    return best, np.array(vals)


def classical_ceiling(n_restarts=40):
    """Control: S over arbitrary joint distributions (softmax-parametrized, coarse
    grid) with threshold readouts — the classical maximum, attained at 2."""
    m = 8
    xg = np.linspace(-3, 3, m)
    best, vals = -np.inf, []
    for _ in range(n_restarts):
        p0 = rng.normal(0, 2, m * m + 8)

        def s_of(p):
            w = np.exp(p[:m * m].reshape(m, m))
            w /= w.sum()
            th = p[m * m:]
            tot = 0.0
            for (i, j, sgn) in [(0, 2, 1), (0, 3, 1), (1, 2, 1), (1, 3, -1)]:
                sa = np.sign(xg - th[i])
                sb = np.sign(xg - th[j])
                tot += sgn * (sa @ w @ sb)
            return tot

        r = minimize(lambda p: -s_of(p), p0, method="Nelder-Mead",
                     options={"maxiter": 6000})
        vals.append(-r.fun)
        best = max(best, -r.fun)
    return best, np.array(vals)


# ---------------------------------------------------------------- Part B

def part_b():
    """Sequential projection (A) vs re-anchor+projection (B) on a 1-D field."""
    x = X
    psi0 = np.exp(-((x + 1.0) ** 2) / (2 * 0.7 ** 2)) \
        + 0.8 * np.exp(-((x - 1.2) ** 2) / (2 * 0.5 ** 2))
    mask_a = (x > 0).astype(float)          # A: projection onto x > 0
    delta, region = 0.8, (np.abs(x) < 1.0)  # B: re-anchor, then project

    def norm2(v):
        return float((v * v).sum())

    def meas_a(psi, yes=True):
        post = psi * (mask_a if yes else 1 - mask_a)
        return norm2(post) / norm2(psi), post

    def meas_b(psi, yes=True):
        # re-anchor: uniform drift of the field toward the anchor (exp002's form) —
        # shifted(x) = psi(x + delta); a piecewise "fold toward 0" variant would be
        # block-diagonal w.r.t. sign(x) and commute with A, hiding the order effect
        shifted = np.interp(x, x - delta, psi, left=0.0, right=0.0)
        post = shifted * (region if yes else ~region)
        return norm2(post) / norm2(shifted), post  # normalize post-drift: outcomes exhaustive

    def joint(first, second):
        out = {}
        for o1 in (True, False):
            p1, s1 = first(psi0, o1)
            for o2 in (True, False):
                p2, _ = second(s1, o2) if norm2(s1) > 0 else (0.0, s1)
                out[(o1, o2)] = p1 * p2
        return out

    ab = joint(meas_a, meas_b)   # keys (A outcome, B outcome)
    ba = joint(meas_b, meas_a)   # keys (B outcome, A outcome)
    # order effect on the 'both yes' cell and QQ statistic
    order_yy = ab[(True, True)] - ba[(True, True)]
    q = (ab[(True, False)] + ab[(False, True)]) \
        - (ba[(False, True)] + ba[(True, False)])
    return ab, ba, order_yy, q


def main():
    print("Part A — CHSH over field + re-anchor settings + thresholds")
    s_field, vals_f = maximize_chsh()
    print(f"  S_max (field formalism): {s_field:.4f}   (Tsirelson 2.8284, classical 2)")
    s_cls, vals_c = classical_ceiling()
    print(f"  S_max (classical control, arbitrary joint p): {s_cls:.4f}")

    print("\nPart B — order effects and QQ")
    ab, ba, order_yy, q = part_b()
    print(f"  p_AB: yy {ab[(True, True)]:.4f}  yn {ab[(True, False)]:.4f}  "
          f"ny {ab[(False, True)]:.4f}  nn {ab[(False, False)]:.4f}")
    print(f"  p_BA: yy {ba[(True, True)]:.4f}  yn {ba[(True, False)]:.4f}  "
          f"ny {ba[(False, True)]:.4f}  nn {ba[(False, False)]:.4f}")
    print(f"  order effect (yy cell): {order_yy:+.4f}")
    print(f"  QQ statistic q (0 for projective quantum measurements): {q:+.4f}")

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    axes[0].hist(vals_f, bins=30, alpha=0.7, label="field formalism")
    axes[0].axvline(2, color="k", ls="--", label="classical bound 2")
    axes[0].axvline(2 * np.sqrt(2), color="r", ls=":", label="Tsirelson 2√2")
    axes[0].set_xlabel("CHSH S at restart optimum")
    axes[0].set_ylabel("count")
    axes[0].legend(fontsize=8)
    axes[0].set_title(f"Part A: S_max = {s_field:.4f}")
    cells = ["yy", "yn", "ny", "nn"]
    abv = [ab[(True, True)], ab[(True, False)], ab[(False, True)], ab[(False, False)]]
    bav = [ba[(True, True)], ba[(False, True)], ba[(True, False)], ba[(False, False)]]
    w = 0.35
    idx = np.arange(4)
    axes[1].bar(idx - w / 2, abv, w, label="A then B")
    axes[1].bar(idx + w / 2, bav, w, label="B then A (aligned cells)")
    axes[1].set_xticks(idx, cells)
    axes[1].set_title(f"Part B: order effects, QQ q = {q:+.4f}")
    axes[1].legend(fontsize=8)
    fig.suptitle("exp017 — contextuality audit: CHSH bound and order-effect algebra")
    fig.tight_layout()
    fig.savefig(FIGDIR / "exp017_contextuality.png", dpi=150)
    print(f"\nsaved {FIGDIR / 'exp017_contextuality.png'}")


if __name__ == "__main__":
    main()
