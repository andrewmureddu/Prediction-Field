# 06 — OP4: the origin of sign — derivation valence lives in the preparation channel

**Status: derivation checked in writing; numerically verified in exp010. Made urgent by exp009: without an operational sign, F4/F6/F7 have no testable real-world content.**

## Why sign cannot come from inference, and where else it could live

theory/03: a Bayesian predictor's densities are non-negative and normalize — no sign, no cancellation. But theory/05 (F8) already dethroned probability as the field's substance: commitment is *maintained preparation*, a resource allocated against anticipated futures. Preparation is not a scalar mass; preparing for an outcome means readying **actions conditioned on it**, and actions live in a vector space where opposition is possible. The conjecture, now made exact: **sign is the direction of prepared action; "incompatible derivations" are explanations of the evidence that demand opposing preparations for the same outcome.**

## Setup

Evidence `e`; latent explanation ("story") `z` with posterior `w_z = p(z|e)`; outcome `x` with per-story predictive density `p(x|z)`. If `x` occurs under story `z`, the correct action is `a(z,x) ∈ R^d`. The predictor pre-commits a preparation `u(x)` for each outcome, executed if `x` arrives; execution loss is quadratic: `L = ||u − a(z,x)||²`.

## Theorem (preparation superposition)

Minimizing expected loss `E_z[||u(x) − a(z,x)||² | x]` gives, by the standard quadratic-loss argument,

```
u*(x) = Σ_z w̃_z(x) a(z,x),        w̃_z(x) ∝ w_z p(x|z)
```

— the optimal preparation is the **posterior-weighted vector sum of per-story actions**. Define the pragmatic field as this action-valued amplitude, `ψ(x) = Σ_z w̃_z(x) a(z,x)`, and readiness (effective commitment) as `|ψ(x)|`. Then:

1. **Linearity of superposition is derived**, not posited: it is the linearity of the conditional mean under quadratic loss.
2. **Cancellation is derived and sign-conditional**: two stories with `a₁ = −a₂` and equal weight give `ψ = 0` — zero readiness at full probability mass — while `a₁ = a₂` gives full addition. The inference layer (`Σ_z w̃_z p(x|z)`) is blind to the difference: interference is invisible in probabilities and total in preparations. This is exactly F4's fingerprint, now located.
3. **Sign generalizes to phase**: for oblique action directions at angle θ, `|ψ| = |w₁â₁ + w₂â₂|` interpolates the two-beam interference law — the field is naturally vector/complex-valued, with the exp004 signed field as the collinear (d=1) special case.

## The Born-like corollary: |ψ|² is the value of commitment

For `u* = E[a]`, the expected execution loss decomposes as `E||u* − a||² = E||a||² − ||u*||²`. So the utility gained by being prepared, over holding no preparation, is

```
Δ EU(x) = ||ψ(x)||²
```

— **readiness squared is exactly the decision-theoretic value of the commitment**. Conflicted anticipation is worthless not metaphorically but in expected utility: with `ψ = 0` the best pre-commitment is as good as none. (Noted with care: this is a quadratic-loss identity, not quantum mechanics; but it says the natural "intensity" of the prediction field is |ψ|², which the program had treated as convention.)

## What this rewrites

- **OP1's answer is upgraded from stipulation to construction.** The field is action-valued; commitment |ψ| is readiness; the density layer rides on top and never cancels.
- **F6's mechanism, re-read:** observing a peer's prediction couples you to their *preparation*. If their story implies opposing action, attraction toward their ψ pulls yours through zero — commitment destruction (F6) is dragging a vector through the origin, and it happens only across genuine preparation-conflict.
- **The exp009 null is what this predicts.** GJP teammates disagreeing about p share frames, sources, and — critically — the same hedging repertoire; their disagreements rarely oppose preparations. Opposite side of 0.5 ≠ opposite sign. The bridge exp009 refuted is the one this derivation says was wrong.

## Operational definition of sign (for real data)

Two forecasts are **opposite-sign** iff their implied actions on the same outcome oppose — operationally, when the data records a position or recommendation, not just a probability:

1. **Prediction markets: trade direction.** Long vs short the same contract is literal action opposition — the cleanest real-world sign observable. GJP's `pm_transactions` files record buy/sell: the exp009 design rerun with trade-direction sign on market data (non-collaborative context) is the mandated retest → exp011.
2. **Recommendation valence** in forecasts with policy content (act/hold/divest), where corpora provide it.
3. **Not sign:** probability disagreement within a shared frame — the exp009 bridge, now retired.

## Status

- Sign origin: STIPULATED → **DERIVED (construction, quadratic loss)**: sign/phase = direction of optimally prepared action; superposition and cancellation follow from the conditional-mean identity; |ψ|² = preparation value. Verified in exp010.
- Honest limits: quadratic loss makes the mean optimal — other losses give other pooling (the construction shows sign *can* arise this minimal way, not that it must); a(z,x) is assumed given by the story; whether real forecasters' commitment tracks readiness rather than probability is exactly what exp011 must test.
