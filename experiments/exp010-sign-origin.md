# exp010 — numeric check of the OP4 derivation: sign from the preparation channel

**RQ:** OP4 (where does sign come from, and what does it mean operationally?)
**Status:** RUN · **Verdict:** VERIFIED — preparation superposition, the Born-like corollary, and F4's notch all reproduce from the micro-model to ≤0.2% MC error

## Question

theory/06 derives sign from the pragmatic layer: with latent stories z, per-story actions a(z,x), and quadratic execution loss, the optimal preparation is the action-valued amplitude `ψ(x) = Σ w̃_z a(z,x)`, readiness is |ψ|, and cancellation occurs iff stories imply opposing actions. Does an actual Monte-Carlo-optimized predictor reproduce the derived laws (rather than the algebra confirming itself)?

## Method

`simulations/exp010_sign_origin.py`. Three checks against Monte Carlo (200k samples, Nelder–Mead-minimized preparation, action noise σ=0.3 so MC is not the identity):

1. **Interference law:** two stories with *identical predictive densities* (probability layer blind by construction), action directions at angle θ, weight w — MC-optimal preparation magnitude vs derived `|w·â₁ + (1−w)·â₂|`.
2. **Born-like corollary:** realized utility gain of executing the optimal preparation vs holding none, compared to |ψ|².
3. **Field-level F4:** (x)-field from two Gaussian-packet pathways with action angle θ ∈ {0, π/2, π}; midpoint suppression of readiness vs the probability layer.

## Results

- **Check 1:** MC preparation matches the two-beam law at every (θ, w) to ≤0.002 — including exact cancellation (|ψ| = 0.002 ≈ 0) at θ=π, w=0.5, and the derived |2w−1| = 0.4 at θ=π, w=0.7 — while the probability layer stays flat at 1.
- **Check 2:** ΔEU = |ψ|² to ≤0.002 at all 10 points. Readiness-squared *is* the decision-theoretic value of the commitment; conflicted anticipation is worthless in expected utility, not metaphorically.
- **Check 3:** midpoint suppression 0.000 (aligned) / 0.293 (oblique) / 0.965 (opposed) — F4's sign-conditional notch derived from the micro-model, with **partial interference at oblique action angles as a new prediction** beyond exp004's binary sign (the field is naturally vector/phase-valued; exp004 is the collinear special case).

![exp010](figures/exp010_sign_origin.png)

## Interpretation

Promoted as **F9** (with theory/06): sign = direction of optimally prepared action; superposition linearity is the conditional-mean identity under quadratic loss; |ψ|² is preparation value. OP1's signed field is upgraded from stipulation to construction, and the exp009 null is what this construction predicts (teammates' probability disagreements within a shared frame rarely oppose preparations — opposite side of 0.5 ≠ opposite sign).

## Caveats

- Quadratic loss is what makes the mean optimal; other losses give other pooling rules. The construction shows sign *can* arise this way minimally — not that it must.
- a(z,x) is taken as given by the story; deriving action opposition from generative-model structure is untouched.
- Whether real forecasters' commitment tracks readiness rather than probability is an empirical question — the operational sign definition (trade direction: long vs short) makes it testable on GJP's market files.

## Next

exp011 — rerun exp009's exposure design on GJP `pm_transactions` with **trade direction as sign**: non-collaborative context, action-valued sign observable. The mandated retest of F6's real-world signature under the corrected bridge.
