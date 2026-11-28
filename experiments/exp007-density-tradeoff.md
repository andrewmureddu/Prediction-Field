# exp007 — the density tradeoff: error-correction vs the conflict tax (OP5)

> **RECOVERY NOTE (2026-11-28):** restored verbatim from the "Pick it back up" session
> transcript, which showed this file from its top through the `## Next` heading; the
> body of the Next section (if any) was not visible and is lost. The script
> `simulations/exp007_density_tradeoff.py` and its figure were not recoverable.

**RQ:** OP5 (does observation density have an upside once measurement enters?)
**Status:** RUN · **Verdict:** SUPPORTED — genuine tradeoff; correction crosses the sign barrier, attenuated and taxed

## Question

The synthesis's coherence check found that F2/F3/F6 make sparsity look uniformly protective only because no population experiment had included measurement. Add it: does dense observation buy error-correction, at what commitment cost, and can correction propagate *across a sign barrier* (from a witnessed camp to an incompatibly-derived one)?

## Method

`simulations/exp007_density_tradeoff.py`. Truth x*=0. Community 0 (sign +, biases ≈ −2) contains 4 witnesses, re-anchored toward truth every 25 steps — re-anchoring chosen because it is mass-neutral (exp002), so **all** population mass loss is attributable to the F6 conflict tax, not the measurement operator. Community 1 (sign −, biases ≈ +2) has no witnesses; truth can reach it only through cross-community observation. p_out ∈ {0, 0.15, 0.5, 1.0} × 3 seeds, κ=0.3. Metrics on non-witness predictors: content error |center − x*| and commitment mass (ratio to the same condition's p_out=0). Same-sign control isolates the conflict effect.

## Results

| condition | p_out | err c0 | err c1 (unwitnessed) | mass c0 | mass c1 |
|-----------|-------|--------|--------|---------|---------|
| conflict | 0.00 | 1.856 | 1.947 | 1.000 | 1.000 |
| conflict | 0.15 | 1.888 | 1.973 | 0.912 | 0.912 |
| conflict | 0.50 | 1.634 | 1.719 | 0.827 | 0.820 |
| conflict | 1.00 | 1.209 | 1.305 | 0.779 | 0.773 |
| same-sign | 0.00 | 1.856 | 1.947 | 1.000 | 1.000 |
| same-sign | 1.00 | 0.865 | 0.944 | 1.000 | 1.000 |

1. **Density has an upside (OP5 answered):** in the control, error falls ~52% at full density with commitment mass *exactly* conserved — social error-correction among the compatible is free. Sparsity is NOT uniformly protective once measurement enters the model; F3/F6's "sparsity protects" needed this counterweight.
2. **Correction crosses the sign barrier — attenuated and taxed:** the unwitnessed, incompatibly-derived camp still improves (1.95 → 1.31, ~33%) via cross-camp observation, but conflict costs it twice: less correction than the same-sign case (33% vs 52%) *and* a 23% commitment tax. Being corrected by an incompatible source pulls your content toward truth while destroying your commitment.
3. **Low density under conflict is the worst regime:** at p_out=0.15, conflict error is flat-to-slightly-worse than baseline (1.973 vs 1.947 — within seed noise, but certainly no gain) while the tax has already begun (mass 0.912). The tax turns on before the benefit does — a non-obvious prediction: *weak* exposure to incompatible camps is all cost.

## Interpretation

Promoted as **F7**. The population picture is now two-sided: observation density is the channel for both error-correction (free among the compatible) and commitment destruction (between the incompatible), and under conflict the tax onset precedes the correction benefit. Real-world shadow: sparse contact between incompatible camps is worse than either isolation or full engagement — the "occasional hostile exposure" regime silences without correcting.

## Caveats

- Result 3 (tax-before-benefit) rests on one intermediate point with seed noise; needs a finer p_out sweep before promotion beyond a remark.
- Re-anchoring witnesses is the friendliest measurement operator; projection would add its own mass cost and could change the tradeoff's shape.
- One κ, one bias geometry, biases symmetric about truth.

## Next

*[RECOVERY GAP — section body not visible in the recovering transcript]*
