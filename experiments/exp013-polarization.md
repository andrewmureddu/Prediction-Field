# exp013 — polarization: the population signature of the repulsive coupling

**RQ:** what macroscopic regime does the empirically selected coupling (χ ≈ −0.005, exp012) produce in exp005's two-camp geometry?
**Status:** RUN · **Verdict:** SUPPORTED (P1–P3) — repulsion yields polarization: cross-camp exposure *feeds* both camps' commitment and separation; attraction reproduces F6 collapse; P4 (echo-chamber erosion) REFUTED, coupling-form-dependent

## Method

`simulations/exp013_polarization.py`. K=40 agents, two camps (action targets ±1.5), scalar prepared action ψ (F9), anchoring toward own target plus one graph-drawn observation per step with coupling `χ(k·sign(ψ_v) − ψ_u)`; within-camp complete graph, cross-camp density p_out ∈ {0, 0.15, 0.5, 1.0}; χ ∈ {−0.005 (empirical), 0, +0.005 (F6-type)} × 5 seeds. Predictions P1–P4 in the script header before running.

## Results (ratios to same-χ p_out=0)

| p_out | χ=−0.005 commit | χ=0 | χ=+0.005 commit |
|-------|------|-----|------|
| 0.00 | 1.000 | 1.000 | 1.000 |
| 0.15 | 1.017 | 1.000 | 0.985 |
| 0.50 | 1.047 | 1.000 | 0.959 |
| 1.00 | **1.072** | 1.000 | **0.937** |

- **P1 confirmed:** under repulsion, commitment and camp separation grow monotonically with cross-camp exposure (+7.2% at full contact) — **polarization**, a third macroscopic regime distinct from consensus (F2) and silencing (F6).
- **P2 confirmed:** the same model with attraction reproduces F6-direction collapse (−6.3%), so the agent-level model is consistent with the exp005 field result.
- **P3 confirmed:** χ=0 exactly flat.
- **P4 REFUTED:** at p_out=0 the repulsive population sits *above* the χ=0 level (1.541 vs 1.487), not below. Diagnosis: the coupling repels from `k·sign(ψ_v)` with k=1 < |targets|, so same-camp repulsion pushes |ψ| *outward* past the anchor rather than eroding it. Echo-chamber erosion is not a generic prediction of repulsion — it depends on whether repulsion is magnitude-blind (this form) or magnitude-tracking (`χ(ψ_v − ψ_u)`). Left open; the p_out *slope* (P1) is the robust fingerprint.
- Note: separation ratio ≡ commitment ratio here because camps stay symmetric (sep = 2·mean|ψ|); the metrics are degenerate in this geometry and would separate only with asymmetric camps.

![exp013](figures/exp013_polarization.png)

## Interpretation

The program's population picture now has three regimes keyed to the social coupling's sign: **attraction → consensus among the compatible (F2) and destruction between the incompatible (F6, toy); repulsion → polarization (this experiment); zero → inert.** The empirical calibration (exp012) puts real individual traders on the repulsive side, predicting for camp-level data: **cross-camp exposure should correlate with *rising* camp commitment and separation** — opposite to F6's original silencing prediction, and distinct from Bayesian pooling (which predicts convergence, falling separation). This is the fingerprint a pre-registered GJP camp-level test should target.

## Caveats

- Toy-model + calibrated-χ chain: two links (exp012's calibration, this geometry) each model-relative; the only real-data anchor remains exp011b's exploratory +0.042.
- Effect sizes (~5–7%) are small at the calibrated χ; a camp-level data test needs power analysis first.
- P4's refutation warns that coupling *form* (what exactly is repelled from) changes side-predictions; only the exposure-slope is form-robust across the variants considered.

## Next

1. Pre-registered camp-level GJP test of the polarization fingerprint (commitment/separation vs cross-camp exposure), with an M2-style audit plan written in advance.
2. Out-of-sample confirmation of the individual reversal (GJP year-split).
3. Magnitude-tracking repulsion variant if the camp test motivates it.
