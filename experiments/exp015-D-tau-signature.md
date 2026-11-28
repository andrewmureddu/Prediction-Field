# exp015 — the D(τ) signature: does revision variance track mean reversion? (F5, wishlist 3)

**RQ:** first real-data test of the derivation-backed sector — F5's derived `D(τ) = (γ/2)e^{−2θτ}` predicts each question's revision-variance-vs-horizon slope β tracks its own mean-reversion rate: β ≈ −2θ.
**Status:** RUN · **Verdict:** NOT SUPPORTED — β is uncorrelated with θ̂ (GJP, primary) or wrong-signed (Metaculus, secondary), and two orders of magnitude smaller than the derived scale; most questions have revision variance *rising* with horizon

## Design (pre-registered 97b915a, before results)

Per binary question: θ̂ from AR(1) pullback of the *crowd's* daily median log-odds over the first 60% of the question's life; β from *individual* forecasters' consecutive-revision variance rates `(Δlogit)²/Δt` binned by lead time τ (semi-independent measures). P1: Spearman ρ(β, θ̂) < 0, CI excluding 0. P0 (news-clock): β < 0 across the board, uncorrelated with θ̂. Declared confounds: revision variance is news + internal noise while the derivation covers measurement-withheld noise only; partial θ̂ circularity (mitigated by early-window/crowd-vs-individual split); bounded-probability geometry (log-odds, clipped).

## Results

| stratum | n questions | ρ(β, θ̂) | 95% CI | share β<0 | OLS coef (predicted ≈ −2) |
|---------|------|------|------|------|------|
| GJP (primary) | 265 (median 422 revisions/q) | +0.022 | [−0.096, +0.147] | 0.36 | +0.02 |
| Metaculus (secondary) | 36 | +0.345 | [+0.017, +0.618] | 0.22 | +0.06 |

- **P1 fails:** the primary correlation is null with a tight CI; the small secondary stratum is significantly *positive* (wrong direction).
- **P0's premise also fails:** only 36%/22% of questions have falling variance toward long horizons — in most questions revision variance *rises* with horizon (early-life volatility: forecasts churn when a question is young and settle as it matures). Neither the derivation nor the news-clock predicted the dominant pattern.
- **Magnitude:** observed β values sit within ±0.05/day while the derived −2θ̂ scale is −0.2 to −1.0/day for the same questions — the predicted effect is absent by ~two orders even before sign. (Also noted: θ̂ piles up at the 0.5 clip for many GJP questions — daily crowd medians revert fast, so θ̂ saturates; this weakens θ̂ as a proxy but cannot manufacture the null: no negative relation appears anywhere in the unclipped range either.)

![exp015](figures/exp015_D_tau.png)

## Interpretation

The bridge from derived D(τ) to total revision variance fails: real forecast revisions are dominated by processes (news arrival, early-question settling) that swamp any internal-noise diffusion, and no trace of the θ-dependence survives. Two readings, both recorded: (a) **bridge failure** — D(τ) concerns measurement-withheld internal dynamics, and no feedback-free window exists in this data (the honest version of "the theory is untested, not refuted"); (b) **the class-structure prediction simply doesn't describe real forecasters.** After five pre-registered real-data tests (exp009/011/011b/014/015) with zero confirmations, (b) must be given real weight: the program's bridges keep failing in both sectors, and the descriptive facts that DO emerge (contrarian reinforcement at event level; early-life settling of revision volatility) were predicted by neither the field theory nor its stated alternatives.

## Caveats

- θ̂ measures the forecast process, not the world; its saturation at the clip is an estimation weakness.
- Metaculus stratum is small (36 questions passing filters) and its per-user timestamps are coarse.
- The derivation's clean scope (no measurement) has no counterpart in always-informed forecasting panels — a lab/agent setting with controlled feedback withholding would be the right home for this test.

## Next

- Update the synthesis's empirical scoreboard honestly: 0/5 pre-registered confirmations; state what would count as the theory's remaining testable content in observational data.
- The settling pattern (variance rising with horizon ≈ falling with question age) is the new descriptive lead — it is F8-adjacent (attention ramping onto young questions) and could be given a pre-registered test via the m(τ)/attention-policy profile.
