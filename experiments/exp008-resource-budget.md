# exp008 — resource theory of commitment: is decay a congestion price? (OP3)

**RQ:** OP3 (derive λ and m(τ) from a finite anticipation budget)
**Status:** RUN · **Verdict:** SUPPORTED — λ is the congestion shadow price of a maintenance budget; predictions P1–P4 verified

## Question

theory/03 proved λ and m(τ) < 1 cannot come from inference. Can they be derived from the minimal resource model — injection at rate g, advection (F5), and a hard budget B on standing commitment, with **no intrinsic decay anywhere in the model**?

## Method

`simulations/exp008_resource_budget.py`. Predictions derived in writing first (theory/05), then checked:

- **A (congestion law):** uniform proportional attenuation, 4×4 (g, B) sweep spanning load L = g·τ_max/B from 0.13 to 8. Fit λ_eff from the log-slope of the steady profile; compare to the derived root of `g(1−e^{−λτ_max})/λ = B`.
- **B (attention policy):** attenuation rate Λ/w(τ), w = e^{−ρτ} (protect near horizons); compare steady profile to the derived form `g·exp(−(Λ/ρ)(e^{ρτ_max} − e^{ρτ}))`.
- **C (conflict × budget):** F6-style mutual cancellation between opposite-sign camps, budget off vs binding; total-mass trajectories.

M1 flux audit asserted every run: injected = expired + attenuated + standing (holds to 1e−9 relative).

## Results

| load g·τ_max/B | λ predicted | λ fitted | rel. err |
|------|--------|--------|------|
| ≤ 1.0 (5 cells) | 0.0000 | 0.0000 | exact |
| 2.0 (×3 cells) | 0.2656 | 0.2627 | 1.1% |
| 4.0 (×2 cells) | 0.6534 | 0.6421 | 1.7% |
| 8.0 | 1.3329 | 1.2902 | 3.2% |

1. **P1 verified:** λ = 0 exactly in every underloaded cell; above capacity the fitted λ matches the derived root to 1–3% (residual grows with λ — first-order discretization bias, same signature as exp001b's). Cells with equal load give identical λ regardless of (g, B) separately, confirming λ = F(load)/τ_max.
2. **P2 verified:** the steady commitment profile is `g·e^{−λ(τ_max−τ)}` — maximal at injection, *eroding toward arrival*: value-blind congestion eats precisely the anticipations about to pay off. Partial commitment and decay are one congestion effect.
3. **P3 verified:** value-weighted attenuation matches its derived profile to median 0.3% (max 1.3%): erosion front-loaded at far horizons, near-arrival commitment preserved. Profile shape = attention-policy readout.
4. **P4 verified:** the identical cancellation dynamics that destroy 74% of mass unbudgeted leave total mass pinned at exactly B when the budget binds — conflict becomes *reallocation*, not silencing.

![exp008](figures/exp008_resource_budget.png) *(figure lost in the repository deletion; script not recovered)*

## Interpretation

OP3 has its minimal answer: **decay is not a property of predictions but of predictor load.** λ is a congestion price (0 below capacity), m(τ) is the same congestion seen as a profile, and the profile's shape reads out the attention policy. Promoted as **F8**. P4 yields the program's sharpest portfolio-level discriminator for wishlist item 1: net silencing after conflict is incompatible with a binding budget unless conflict consumes capacity itself.

## Caveats

- Hard budget, single injection stream at one horizon, deterministic; a soft-cost version and heterogeneous horizons untested.
- Part A/B agreement is between a simulation and the analytic solution *of the same posited policy* — the empirical content is which policy (uniform vs weighted vs none) real predictors exhibit, via their m(τ) profile shape.
- Part C's cancellation is a caricature of exp005's field interaction (scalar min-cancellation per cell); the budget conclusion is structural (mass ledger), so this should generalize, but a signed-field replication would be cleaner.

## Next

- Wishlist item 1 gains the portfolio-accounting discriminator; item ordering unchanged.
- OP3 refinements only if data demands: soft budget, conflict-as-capacity-cost (P4 branch b).
