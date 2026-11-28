# 05 — OP3: a resource theory of commitment

**Status: derivation checked in writing; numerically verified in exp008. This is the minimal resource theory — one budget, one injection stream — offered as the null model any richer attention theory must beat.**

## Why inference cannot supply λ

theory/03 established that for a Bayesian predictor the field between measurements is pure advection: densities normalize, nothing decays. λ (commitment decay) and m(τ) < 1 (partial commitment) must come from *maintenance being costly*. The minimal formalization: anticipations are injected at the horizon τ_max at mass rate g, advect toward arrival (F5), expire at τ=0 — and the predictor can sustain a total standing commitment of at most **B**. When the stock would exceed B, commitment is attenuated to fit. No intrinsic decay rate appears anywhere in the model.

## The congestion law (P1, P2)

With uniform (proportional) attenuation, every live anticipation decays at the same instantaneous rate, so in steady state the profile is exponential in age: `m(τ) = g e^{−λ(τ_max − τ)}`. The standing stock must equal the budget when it binds:

```
∫₀^{τ_max} g e^{−λ(τ_max−τ)} dτ = g (1 − e^{−λ τ_max}) / λ = B
```

This transcendental equation **defines λ**. Consequences:

1. **λ is a congestion shadow price, not an intrinsic constant.** Below capacity (g·τ_max ≤ B) it is exactly 0: an unloaded predictor lets every anticipation ride to arrival at full commitment. Above capacity it rises continuously from 0, with overload limit λ → g/B.
2. **λ depends on the load only through g/B** (equivalently the dimensionless load L = g·τ_max/B): λ = F(L)/τ_max. Doubling generation pressure and budget together leaves decay unchanged.
3. **Partial commitment (m < g) is the same phenomenon seen in profile**: the steady profile is maximal at injection and *erodes toward arrival* — an anticipation is attenuated for its whole residence, so the ones closest to paying off carry the least commitment. Under value-blind attenuation, congestion eats precisely the predictions about to become actionable.
4. v0's "uniform λ" posit is now *derived from a policy*: uniform λ is exactly what proportional (value-blind) attenuation produces.

Verified (exp008): λ fitted from the simulated steady profile matches the root of the equation to 1–3% across a 16-point (g, B) sweep (residual error is first-order discretization bias, growing with λ as expected), the underload region gives λ = 0 exactly, and equal-load cells give identical λ.

## Value-weighted attention (P3)

A value-blind predictor is not rational. If attenuation protects valuable horizons — instantaneous rate `Λ/w(τ)` with proximity value `w(τ) = e^{−ρτ}` — the steady profile follows from integrating the rate along the worldline:

```
m(τ) = g · exp( −(Λ/ρ)(e^{ρ τ_max} − e^{ρτ}) )
```

— erosion is front-loaded at far horizons and near-arrival commitment is preserved, curing the value-blind pathology of eroding exactly the anticipations about to pay off. Verified to median 0.3% (max 1.3%) in exp008. Moral: **the shape of m(τ) is a readout of the predictor's attention policy** — exponential-in-age erosion ⇔ value-blind attenuation; front-loaded far-horizon erosion with preserved near-arrival commitment ⇔ proximity-weighted attention. This is a measurable fingerprint for real predictors (forecast-confidence-by-horizon profiles).

## Conflict under a budget (P4): a sharp discriminator

The budget changes what the F6 conflict sink *means*. If the budget is binding, commitment cancelled by conflict frees resource that reflows to surviving anticipations — total mass stays pinned at B (verified: exact in exp008 part C, vs 74% destruction for the same cancellation dynamics unbudgeted). Therefore:

> **Net silencing after conflict exposure (F6's real-world signature) and a binding commitment budget are mutually exclusive.** A system that goes net-quiet after cross-camp exposure is either (a) operating below its anticipation capacity, or (b) losing capacity itself to conflict (reconciliation cost) — a distinct, stronger claim than cancellation.

This sharpens wishlist item 1: if forecasting-panel data shows abstention after conflict exposure *without* compensating activity elsewhere in the forecaster's portfolio, simple cancellation-plus-budget is refuted and a capacity-consuming conflict cost is required. Portfolio-level activity accounting is the discriminating measurement.

## What this does and does not settle

- OP3's core question — where λ and m(τ) come from — has a minimal answer: **congestion under a maintenance budget**, with the attention policy determining the profile shape. Status: SUPPORTED (derived + verified, toy).
- Not settled: what B *is* physically (memory? precision? affect?), whether real predictors are load-bound (the theory predicts λ ≈ 0 for underloaded ones — itself testable), and whether conflict consumes capacity (P4's open branch). The budget here is a hard constraint; a soft-cost (Lagrangian) version would let load modulate B and is the natural next refinement if data demands it.
