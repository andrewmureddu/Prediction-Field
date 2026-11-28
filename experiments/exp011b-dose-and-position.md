# exp011b — the F6 decider: dose-gating on a holdout, and commitment as position magnitude

**RQ:** the two remaining escapes for F6's empirical content, one pre-registered test each, with a decision rule
**Status:** RUN + post-hoc audit · **Verdict:** BOTH ESCAPES FAIL — the holdout "hit" was a mechanical artifact (counterparty fills); the position-magnitude test *reversed significantly*. Per the pre-registered decision rule, **F6 is toy-model-only.**

## Design (pre-registered, 9cee27b, before results)

- **P-A (dose-gating), on a genuine holdout:** the Lumenogic double-auction files (yr2–3, ~86k executed human trades on binary IFPs, never previously analyzed). Exposure events as in exp011; dose = exposure trade quantity, pooled quartiles. Primary endpoint: C_retrade = diff(top bin) − diff(bottom bin) < 0; secondary: C_dropout > 0. (Quantity ties collapsed the quartile edges to 3 bins in yr2-heavy strata; contrasts are top-vs-bottom bin as pre-specified in intent.)
- **P-B (commitment = |position|):** on exp011's priced files, a never-examined outcome — relative change of |net position| over 7 d post-exposure, clipped to [−1, 3]; predicted lower after opposing exposure.
- **Decision rule:** either hit → that mechanism is SUPPORTED (empirical, first pass); both fail → F6 marked toy-model-only.

## Raw results — and the audit that overturned Part A

Raw Part A looked like a hit: C_retrade = −0.039, CI [−0.068, −0.011], with a large pooled suppression (−0.056) and elevated dropout at every dose. **But the raw event set had an anomaly** — opposing events outnumbered supporting 39,358 : 17,401, unlike any prior stratum — which flagged a mechanical confound: in a double auction, the trade that follows yours is often the **counterparty filling your order**. It is "opposing" by construction, and once your order fills you mechanically stop trading — larger fills satisfying more demand fakes the dose effect too.

The lum files identify counterparties (order ownership recoverable for 100% of trades). `exp011b_robustness_counterparty.py` excludes fills of u's own orders — 69% of all events — and **everything vanishes**:

| statistic | raw | counterparty fills excluded |
|-----------|-----|------|
| pooled re-trade diff | −0.056 [−0.067, −0.045] | **−0.0004 [−0.015, +0.015]** |
| C_retrade (dose contrast) | −0.039 [−0.068, −0.011] | **−0.015 [−0.058, +0.029]** |
| pooled dropout diff | (elevated at all bins) | **+0.001 [−0.013, +0.014]** |

**P-A: MISS after audit.** This also retro-explains exp009/exp011's "twice-seen crossover": large-dose exposures are enriched for mechanically-consummated interactions.

**P-B: MISS with a significant reversal.** Pooled matched mean relative Δ|position|, opposing − supporting = **+0.042, CI [+0.027, +0.056]** — after an action-opposed trade, traders *grow* their position more (monotone across price-impact bins, +0.06→+0.12 vs ~+0.04 flat for supporting). Not silencing but **contrarian reinforcement** — commitment rises under conflict. Directly anti-F6.

![exp011b](figures/exp011b_dose_position.png)

## Interpretation

Per the pre-registered decision rule: **F6's real-world content is now toy-model-only.** Three pre-registered tests (exp009, exp011, exp011b) across surveys, market-maker markets, and double-auction markets, with the theory's own sign definition, found: precise nulls on participation, a mechanical artifact where an effect appeared, and a significant *reversal* on the commitment-magnitude observable. The population-level reading of F6 remains an untested conjecture, not a defense.

The reversal is a real, clean empirical pattern worth keeping (exploratory): opposed exposure → position growth. Candidate readings: (i) selection — traders with strong priors treat opposition as mispricing (the economic P0 logic, but expressed in size rather than frequency); (ii) a genuinely anti-F6 individual dynamic (conflict *feeds* commitment), which, if pre-registered and replicated, would demand a sign-flip in the field's social coupling term for individual-level applications.

## Caveats

- The audit is post-hoc but purely mechanical (no outcome-dependent choices: it excludes u's own consummated transactions); raw and audited results both reported.
- Bin collapse from quantity ties (3 bins in Part A) — contrast remained top-vs-bottom as intended.
- P-B's clip [−1, 3] pre-registered; reversal is robust across all four bins, so not clip-driven.

## Next

- Update findings/synthesis: F6 → toy-model-only; record the contrarian-reinforcement pattern as an exploratory empirical lead (needs its own pre-registered test on independent data before any status).
- M1 addendum earned: **event-set composition audits** (who generates the exposure events, and can the outcome be mechanically entailed?) join flux audits as mandatory.
