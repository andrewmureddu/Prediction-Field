# exp011 — F6 retest with real sign: action-opposed trades in GJP prediction markets

**RQ:** wishlist 1, corrected bridge — with sign operationalized per F9 (action direction: long vs short), does exposure to an action-opposed trade silence traders?
**Status:** RUN · **Verdict:** NOT SUPPORTED — pooled effects null with tight CIs; second consecutive real-data null for F6's behavioral signature, now under the theoretically mandated sign definition

## Data & design

GJP `pm_transactions`, Inkling year 3 + year 4 (shared schema), via iqisa. Single-stock (binary) markets so trade sign is well-defined (Buy = long = +1, Sell = −1). Primary stratum: five non-team files, **122,400 trades → 71,248 exposure events** (34,460 opposing / 36,788 supporting; 164 markets, 1,329 users). Secondary: team markets (10,220 events). Exposure event = first trade by another user after u's own trade while u holds a position; opposing = against u's position sign; matched on exposure magnitude |Δprice| quartiles; outcomes = re-trade within 7 d, permanent dropout (≥14 d market life). Pre-registered and committed before results (7248d7a): **P1 (F6)** opposing → less re-trading, more dropout; **P0 (economic)** opposing moves price away from your belief → *more* re-trading. Cluster bootstrap over markets.

## Results (primary stratum)

| bin | n_opp | n_sup | retrade opp | retrade sup | drop opp | drop sup |
|-----|-------|-------|-------------|-------------|----------|----------|
| Q1 | 8,436 | 9,374 | 0.472 | 0.446 | 0.306 | 0.330 |
| Q2 | 8,486 | 9,050 | 0.483 | 0.465 | 0.302 | 0.314 |
| Q3 | 8,708 | 9,378 | 0.520 | 0.519 | 0.271 | 0.271 |
| Q4 | 8,830 | 8,986 | 0.533 | 0.556 | 0.270 | 0.242 |

- **P1 FAILS (pooled):** re-trade opp−sup = **+0.005**, CI [−0.005, +0.015]; dropout = **−0.002**, CI [−0.010, +0.007]. No silencing; with ~71k events the CIs exclude any effect larger than ~1.5 percentage points.
- P0's positive prediction is not significantly confirmed either — the pooled picture is a precise null.
- Secondary (team markets): also null (re-trade −0.005, CI [−0.028, +0.019]; dropout −0.013, CI [−0.036, +0.008]).

![exp011](figures/exp011_market_conflict.png)

**Unregistered exploratory pattern — now seen twice:** the engagement difference *reverses with exposure magnitude*. At small |Δprice|, opposing exposure engages more than supporting (Q1: +2.7 pp re-trade, −2.4 pp dropout); at the largest quartile the F6 direction appears (Q4: −2.3 pp re-trade, **+2.8 pp dropout**). The same crossover shape occurred in exp009's distance bins (0.369 → 0.302 monotone decline for opposing only). Two independent datasets, two contexts, same dose-dependent flip. Still unregistered and confounded (large price impacts correlate with market phase and position losses); it is the obvious candidate for a pre-registered exp011b interaction test, not a claim.

## Interpretation

The naive-bridge excuse is spent: this design uses the sign the theory itself mandates (F9's action direction), a non-collaborative context, and an economic incentive pointing against F6 — and finds a precise null. Honest options, ordered by current plausibility:

1. **Threshold/dose structure:** field cancellation may require strong opposition (large coupling in exp005's terms); weak conflict may even be informative. The twice-seen magnitude crossover is exactly what this would look like. Testable: pre-registered interaction (exp011b).
2. **Wrong observable:** re-trading and dropout measure *participation frequency*, but the model's commitment is |ψ| — magnitude of the maintained position. A trader can keep trading while shrinking exposure. Position-size trajectories after opposing exposure are the closer analog (the files carry quantity; measurable).
3. **F6 has no behavioral shadow at the individual level** — cancellation may be a population/aggregate phenomenon (net field), not an individual-engagement one.

## Caveats

- Market life proxied by last observed trade; position sign from cumulative quantity (partial-exit misclassification); wealth/position-size effects unobserved; counterparty visibility is via price only.
- The pooled null is the pre-registered result; the crossover is exploratory.

## Next

exp011b — single pre-registered test: opposing×magnitude interaction on both outcomes, plus position-size (|net position| change) as the commitment observable. If the crossover survives pre-registration, F6's real-world content is dose-gated; if not, option 3 stands and F6 should be marked toy-model-only.
