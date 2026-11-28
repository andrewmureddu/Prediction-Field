# exp017 — is the prediction field contextual? CHSH bound and order-effect algebra of the current formalism

**RQ:** theory/08 Thread 1 (coherence conjecture): the strong claim "QM is the study of
prediction-coherence" requires the formalism to produce contextual structure. Does it?
**Status:** RUN · **Verdict:** P1 & P2 VERIFIED, P3 answered — S_max = 2.0000 (no CHSH violation), order effects present but QQ ≠ 0. The current formalism is neither classical-contextual nor quantum: theory/08's strong coherence claim is REFUTED for the formalism as it stands.

## Question

The field is real-valued over a classical outcome space, with measurement operators
(exp002) that act on the single x-basis and a Born-style readout ΔEU = |ψ|² (F9).
Spekkens' boundary says epistemic models of this shape reproduce much of QM but cannot
violate Bell/CHSH or exhibit Kochen–Specker contextuality. theory/08 stakes Thread 1's
strong form on this: if the formalism obeys the classical bound, the strong claim is
refuted *for the current formalism* and survives only as a question about what coherence
axiom would force the quantum upgrade.

## Method

`simulations/exp017_contextuality_bound.py`, seeded, deterministic.

**Part A — CHSH, best shot.** Bipartite field ψ(x_A, x_B) on a grid, built from signed
Gaussian products (including singlet-like anti-correlated superpositions). Settings act
as local re-anchor shifts (exp002's transformative operator) followed by a threshold
readout s(x) = sign(x − c), with outcome probabilities from the F9 rule p ∝ ψ². S is
maximized numerically over field parameters (K signed packets) and thresholds per
setting, with many random restarts. A control maximizes S over *arbitrary* joint
distributions p with threshold readouts (the classical ceiling).

**Part B — order-effect algebra.** Sequential measurements on a 1-D field: A = projection
onto a region (exp002 projection + renormalization), B = re-anchoring followed by
projection (a transformative measurement). Compute the full joint outcome tables for
order AB vs BA and the Wang–Busemeyer QQ statistic
q = [p_AB(y,n) + p_AB(n,y)] − [p_BA(y,n) + p_BA(n,y)], which is exactly 0 for *any*
quantum system measured with projective (Lüders) measurements.

## Predictions (stated before running)

- **P1:** S_max = 2 within numerical tolerance — no CHSH violation (Fine's theorem; the
  formalism is a local-hidden-variable model by construction).
- **P2:** order effects are nonzero for projection ↔ re-anchor sequences.
- **P3 (diagnostic, no direction pre-committed):** the QQ statistic. q = 0 would mean the
  formalism's disturbance algebra is quantum-compatible; q ≠ 0 would mean its order
  effects are of a *non-quantum* type.

**Consequence, fixed in advance (theory/08):** P1 confirmed ⇒ the strong coherence claim
is REFUTED for the current formalism.

## Results

**Part A — P1 VERIFIED: S_max = 2.0000, exactly the classical bound.** 200 random-restart
optimizations over signed bipartite fields (including singlet-like anti-correlated
superpositions) and all four thresholds; the classical control (arbitrary joint
distributions) also attains 2.0000. Supporting reasons:

- **Gauge collapse of transformative settings:** a local re-anchor shift by d followed by
  a threshold at c is *identical* to thresholding the unshifted field at c + d
  (translation covariance). The exp002 operators never change the measurement basis —
  they only relabel it. With a single basis, every setting pair reads the same joint
  density p = ψ², and Fine's theorem forces S ≤ 2. The formalism's sign structure (F4
  interference, F9 |ψ|²) is powerless here because probabilities are always taken of one
  fixed field, never of a superposition *of measurement contexts*.
- The optimizer saturates the bound, confirming the ceiling is reached.

**Part B — P2 VERIFIED, P3 answered: order effects exist and are non-quantum.**
Projection (A: x > 0) and re-anchor-then-project (B: drift δ = 0.8, then |x| < 1) do not
commute: p_AB(y,y) = 0.334 vs p_BA(y,y) = 0.258 (order effect +0.076). But the QQ
statistic comes out **q = −0.078 ≠ 0**. (Bug caught before interpretation, M1 tradition:
the first B implementation folded mass toward the anchor piecewise and never moved mass
across x = 0 — block-diagonal in sign(x), accidentally commuting with A and hiding the
order effect. The uniform-drift form is exp002's actual operator. Also fixed: post-drift
normalization so B's outcomes are exhaustive.)

| order | yy | yn | ny | nn |
|---|---|---|---|---|
| A then B | 0.3335 | 0.0129 | 0.0234 | 0.6302 |
| B then A | 0.2576 | 0.1011 | 0.0128 | 0.6285 |

![exp017](figures/exp017_contextuality.png)

## Interpretation

The current formalism sits strictly *between* classical and quantum, and on the wrong
side of both signatures:

1. **Sub-quantum correlations:** no contextuality, no CHSH violation — a local-hidden-
   variable model, exactly on the Spekkens boundary.
2. **Non-quantum disturbance:** its measurement sequences produce order effects of a type
   quantum projective measurement forbids (QQ ≠ 0). If real forecasters satisfy the QQ
   equality (as human survey respondents robustly do), the formalism's *measurement
   side* is empirically wrong in a way QM is not.

**Consequence for theory/08 Thread 1, fixed in advance and now triggered:** the strong
claim is **REFUTED for the current formalism.** Promoted **OP6**: *what coherence axiom
on prediction systems, if any, forces the quantum upgrade* (see theory/09). Any data
contact on the QQ front requires a new bridge committed in theory/07 first.

## Caveats

- Part A explores K = 3 signed packets and threshold readouts; Fine's theorem covers any
  dichotomic functions of x, but the gauge argument covers only translation-type
  transformative operators — a hypothetical operator not covariant with the outcome space
  (none exists in exp002) would need fresh analysis.
- Part B's QQ value is for one configuration; QQ = 0 requires vanishing for *all*
  configurations, so a single robust counterexample decides the algebraic question.
- In-model result: this says what the formalism *is*, not what forecasters do.
