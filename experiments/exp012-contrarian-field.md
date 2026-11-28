# exp012 — what does the exp011b reversal say about the field's social coupling?

**RQ:** can the F9 preparation field produce contrarian reinforcement without new physics, and what coupling does the empirical +0.042 select?
**Status:** RUN · **Verdict:** MIXED, informative — the economic-selection story is refuted in-model (P1 fails); the data selects a **repulsive** individual-level coupling (χ ≈ −0.005), the sign-opposite of F6's attraction

## Question

exp011b's one clean real-data pattern is anti-F6: traders *grow* |position| after action-opposed exposure (+0.042). Candidate explanations: (i) selection/economics — confident traders read opposition as mispricing; (ii) a genuine individual-level social term. exp012 builds the minimal F9 agent market and asks which coupling value χ the data picks out.

## Method

`simulations/exp012_contrarian_field.py`. N=120 agents: belief b_u, heterogeneous confidence κ_u, position = prepared action ψ_u; price q with impact μ; partial adjustment toward economic target κ_u(b_u−q); observers get a Bayesian belief nudge (damped by own confidence) plus a field coupling `pos_u += χ(k·s_v − pos_u)` toward the observed action direction (χ>0 = F6 attraction, which drags opposed ψ through zero). Measurement mirrors exp011b exactly (opposing/supporting × dose quartiles × relative Δ|pos| over W steps, clipped). Predictions written first: P1 — χ=0 gives D>0 (economics alone reproduces the reversal); P2 — D decreases in χ, bounding χ from the data. Amendment recorded before interpretation: P1 failed, so the sweep was extended to χ<0 (exploratory). One code fix mid-session: the coupling was guarded by `chi > 0`, silently disabling negative χ — caught because the χ<0 rows were bit-identical to χ=0 (M1-style tell), fixed before interpretation.

## Results (5 seeds × 10 χ values)

| χ | D (opp−sup Δ\|pos\|) |
|---|------|
| −0.010 | +0.059 ± 0.005 |
| −0.006 | +0.045 ± 0.006 |
| **−0.004** | **+0.033 ± 0.006** |
| −0.002 | +0.019 ± 0.005 |
| 0.000 | −0.000 ± 0.000 |
| +0.002 | −0.023 ± 0.005 |
| +0.010 | −0.097 ± 0.012 |
| +0.040 | −0.274 ± 0.010 |

1. **P1 REFUTED in-model:** χ=0 gives D ≈ 0 at every price-impact scale (μ ∈ {0.02, 0.1, 0.3}) and window (W ∈ {30, 90}) tested. Reason, diagnosed: the market re-equilibrates — an individual trade's price impact reverts through others' trading before the observer re-trades, so exposure events carry no *persistent* economic signal. Selection/mispricing economics alone does **not** explain the empirical reversal in an equilibrating market.
2. **P2 verified:** D(χ) is monotone decreasing and crosses zero at χ = 0 exactly. Any attractive (F6-type) individual coupling of even χ = +0.002 produces a detectable *negative* D — so the empirical +0.042 bounds the individual F6 attraction at essentially zero.
3. **The data selects repulsion:** interpolating D(χ) = +0.042 gives **χ ≈ −0.0054** — observers move their prepared action *away* from the observed one. Differentiation in action space, echoing exp003b's repulsion hypothesis (there tested in outcome space, where it failed to stabilize basins; here it reappears as the empirically selected individual-level social response).

![exp012](figures/exp012_contrarian_field.png)

## Interpretation

The individual-level social coupling of real traders, seen through this model family, is **repulsive, not attractive**: observing an opposed commitment strengthens your own. This is a model-fit (one model family, one dataset's summary statistic), not a finding about the world — but it is now the program's working hypothesis for the individual social term, replacing F6's attraction at the individual level. F6's population claims (net-field cancellation) are a separate, untested question: note that repulsive individual coupling could still produce population-level *polarization* dynamics (both camps reinforcing against each other) — a different macroscopic signature than either consensus or silencing, and testable.

## Caveats

- The χ estimate is calibration within one toy family; other market microstructures (persistent impact, order-book memory) could revive an economic explanation — P1's refutation is model-relative.
- D_EMP = +0.042 comes from a single exploratory (not pre-registered) outcome in exp011b.
- The linear-in-χ response and exact zero at χ=0 are clean, but the mapping χ↔behavior depends on K_FIELD and observation rates (only the sign and the ≈0 bound are robust claims).

## Next

1. **Pre-register the reversal itself** on independent data (PredictionBook or the iqisa Metaculus dump have no market mechanics — a different observable of the same construct is needed; or split GJP by year and confirm out-of-sample within markets).
2. Population signature of repulsive coupling: does χ<0 predict polarization (growing camp separation with exposure) rather than consensus or silencing? Toy first (exp013), then the GJP camp-level data.
