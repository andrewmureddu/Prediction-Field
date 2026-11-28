# 03 — OP2: deriving the field dynamics from a minimal predictor

**Status: derivation checked in writing; numerically verified in exp006.**

## Setup

World: Ornstein–Uhlenbeck process `dx = −θ x dt + σ dW` (θ > 0 mean-reverting; θ = 0 random walk). Predictor: Kalman filter with measurements up to t = 0, **withheld afterwards**. Open-loop filter state: estimate `x̂_t` with `dx̂/dt = −θ x̂`, uncertainty `dP/dt = −2θP + σ²`.

The predictor's field is its family of predictive densities:

```
φ(t, τ, x) = p(x_{t+τ} | F_t) = N(x; μ(t,τ), Σ(t,τ))
μ(t,τ) = e^{−θτ} x̂_t
Σ(t,τ) = e^{−2θτ} P_t + (σ²/2θ)(1 − e^{−2θτ})
```

## Theorem (ideal-predictor advection)

Substituting `x̂_t = e^{−θt} x̂_0` and the solution for `P_t` gives

```
μ(t,τ) = e^{−θ(t+τ)} x̂_0,        Σ(t,τ) = e^{−2θ(t+τ)} P_0 + (σ²/2θ)(1 − e^{−2θ(t+τ)})
```

— both functions of the **target time s = t + τ only**. Hence, with measurement withheld, the ideal predictor's field is *frozen in target-time coordinates*, and in (t, τ) coordinates its entire evolution is

```
∂φ/∂t = ∂φ/∂τ            (pure aging advection; exact)
```

This is intuitive once seen: no new information arrives, so the belief about any fixed future moment cannot change; all that changes is how far away that moment is. (Belief *variance at fixed lead time* still grows with t — but that growth is entirely the advection of the τ-profile, not a separate process.)

Consequences:

1. **The aging term of v0 is derived, including its sign** — and the sign error that exp001b caught is precisely the direction this derivation fixes: `∂φ/∂t = +∂φ/∂τ`.
2. **Expiry is derived**: at s = t the anticipated moment arrives and the prediction exits the future field at τ = 0 — a coordinate-geometric necessity, requiring no measurement. F1's expiry channel upgrades from posited to derived.
3. **Every other v0 term is a non-ideality parameter.** For an ideal Bayesian predictor, D = λ = G = 0 between measurements. So the v0 equation is re-interpreted: **D measures informational leakage (forgetting/computation noise), λ measures commitment withdrawal (attention, resources), G measures model-driven anticipation renewal.** The field equation is not a law of inference; it is a phenomenology of *imperfect* predictors, with the ideal case as its exactly-solvable skeleton.

## Non-ideal predictors: deriving D(τ) — and refuting a v0 posit

Give the predictor state-forgetting: its estimate accumulates internal noise at rate γ (variance γ per unit time on x̂). Noise injected at time u must be propagated through the world dynamics to the target time s, contributing `γ e^{−2θ(s−u)} du`; integrating over u ∈ [0, t]:

```
Σ_γ(t,τ) = Σ_ideal(s) + (γ/2θ) e^{−2θτ} (1 − e^{−2θt})
```

Writing A for the added term: `∂A/∂t − ∂A/∂τ = γ e^{−2θτ}` exactly (the naive un-propagated ansatz `γ t e^{−2θτ}` does *not* give a clean law — caught during the exp006 numeric check). Since `∂N/∂Σ = ½ ∂²N/∂x²`, the field obeys

```
∂φ/∂t = ∂φ/∂τ + D(τ) ∂²φ/∂x²,        D(τ) = (γ/2) e^{−2θτ}
```

**v0 posited D(τ) increasing with τ. The derivation says the opposite for mean-reverting worlds:** internal noise injected into the estimate is *contracted* by the world's mean reversion over long horizons, so effective confidence diffusion **decreases** with τ (constant for a random walk, θ = 0; grows only for unstable worlds, θ < 0). The v0 posit is REFUTED for the mean-reverting class — exp001/exp001b's qualitative conclusions are unaffected (they concern mass, not the D profile), but any future experiment leaning on the D(τ) shape must use the derived form.

## What is NOT derivable from inference alone

- **λ (commitment decay) and m(τ) < 1 (partial commitment).** A Bayesian predictive density always normalizes to 1 and never decays. These require a resource/attention theory on top of inference — kept as postulates, now explicitly labeled as such in the formalism.
- **Sign (F4).** The filter's densities are non-negative; nothing here produces a signed field. Where sign could come from (oscillatory internal modes? interfering derivation pathways in a structured model?) is open — logged as OP4.

## Status changes

- Aging + expiry: POSITED → DERIVED.
- D(τ) profile: v0 increasing-in-τ posit REFUTED (mean-reverting class); derived form `(γ/2)e^{−2θτ}`.
- λ, m(τ): explicitly non-derivable postulates (resource theory needed) — OP3 stays open.
- Sign origin: new OP4.
