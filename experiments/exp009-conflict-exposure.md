# exp009 — first real-data test: does conflict exposure silence forecasters? (F6 signature, wishlist 1)

**RQ:** wishlist item 1 — after exposure to an incompatibly-positioned forecast, do forecasters withdraw (signed field) or engage toward compromise (Bayesian pooling)?
**Status:** RUN · **Verdict:** NOT SUPPORTED — the pre-registered silencing prediction fails; the engagement pattern is Bayesian-consistent. First external contact of the program, and it's a null.

## Data

Good Judgment Project survey forecasts, years 1–4, via the iqisa collection (see `notes/data-sources.md`; data not committed). Team condition only (teammates saw each other's forecasts), binary questions: **983,010 forecasts, 380 questions, 5,172 users → 158,818 exposure events** (58,372 opposing, 100,446 supporting) with ≥7 days of question life remaining.

## Method (pre-registered in the script header before any outcome was computed)

`simulations/exp009_conflict_exposure.py` (design committed at 600afba prior to results). Exposure event = first teammate forecast on question q after user u's standing forecast. Opposing = other side of 0.5; supporting = same side, matched on distance |p_v − p_u| in bins {0.1–0.2, …, 0.4–0.6} (same-side events cannot exceed 0.5, so the 0.6–1.0 bin has no control — pooling uses only bins with both classes). Outcomes: revision within 7 d; permanent dropout from the question (≥14 d life). Inference: per-bin differences pooled by min-n weights, 95% CI by cluster bootstrap over questions (2,000 draws, seed 0).

Pre-registered: **P1 (signed field)** — opposing exposure lowers revision and raises dropout at matched distance. **P0 (Bayesian)** — revision at least as likely after opposing, moving toward compromise. Declared confound: news drives both teammate activity and own revision, biasing *toward* revision after opposing exposure (i.e., against detecting suppression).

## Results

| bin | n_opp | n_sup | revise opp | revise sup | drop opp | drop sup |
|-----|-------|-------|-----------|-----------|----------|----------|
| 0.1–0.2 | 4,013 | 57,786 | 0.369 | 0.334 | 0.273 | 0.298 |
| 0.2–0.3 | 6,118 | 27,048 | 0.357 | 0.326 | 0.306 | 0.319 |
| 0.3–0.4 | 8,587 | 12,526 | 0.321 | 0.327 | 0.334 | 0.341 |
| 0.4–0.6 | 20,055 | 3,086 | 0.306 | 0.341 | 0.347 | 0.375 |
| 0.6–1.0 | 19,599 | 0 | 0.302 | — | 0.367 | — |

- **P1 primary (revision): FAILS.** Pooled opposing−supporting = **+0.008**, 95% CI [−0.008, +0.024] — null, centered weakly on the Bayesian side.
- **P1 secondary (dropout): FAILS, significantly in the wrong direction.** Pooled = **−0.015**, CI [−0.029, −0.001] — forecasters were *less* likely to abandon a question after opposing exposure.
- **S1 (movement toward exposer): +0.017**, CI [−0.004, +0.037] — no reduction in willingness to move toward the opposer.

![exp009](figures/exp009_conflict_exposure.png)

**Unregistered exploratory observation** (not a finding; hypothesis for follow-up only): *within* opposing exposures, revision falls monotonically with conflict magnitude (0.369 → 0.302 across distance bins) while supporting exposures stay flat (~0.33) — a dose–response with the F6 flavor that produces a crossover at |Δp| ≈ 0.35. Distance is confounded with own-forecast extremity here (large opposing distance ⇒ entrenched user), so this needs a design that separates the two before it means anything.

## Interpretation — recorded as a first-class null

In GJP's collaborative team setting, exposure to an incompatibly-positioned teammate does **not** silence forecasters: engagement is maintained (revision) or mildly protected (dropout), consistent with Bayesian pooling and inconsistent with the naive real-world reading of F6. The toy-model finding F6 (opposite-sign coupling cancels commitment in the field dynamics) is untouched as a statement about the formalism — what failed is the **bridge hypothesis** that team-visible disagreement instantiates opposite-sign coupling. Candidate reconciliations, all currently unearned: (a) teammates share derivation context, so disagreement is same-sign-compatible in the model's terms (sign ≠ direction of p — it's derivation valence); (b) team norms/incentives mask withdrawal; (c) F6 has no behavioral shadow at all. (a) is the theoretically motivated one — it implies the right test population is *cross-team or adversarial* exposure, which GJP teams cannot provide.

## Caveats

- Exposure is assumed (teammate forecasts were visible), not logged; comment text unobserved.
- The declared news confound inflates opposing-side revision; it cannot explain the dropout result, which is protective in the same direction.
- Distance-matching is only possible below |Δp| ≈ 0.5 by construction; the largest conflicts have no same-side control.
- One platform, one (collaborative, incentivized) social context.

## Next

- The bridge hypothesis, not the field dynamics, is what needs work: define sign operationally (derivation valence, not p-direction) before the next data test — this is OP4 made urgent by data.
- Exploratory dose–response: test with own-extremity controlled (stratify by p_u).
- Prediction-market transaction files (GJP pm_transactions) offer a non-collaborative context for the same design.
