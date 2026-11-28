# exp016 — Bridge 2: is commitment decay a congestion price in real forecaster portfolios?

**RQ:** Bridge 2 (theory/07): F8's λ is load-dependent and zero below capacity
**Status:** RUN · **Verdict:** NOT SUPPORTED — P1 wrong-signed in GJP (CI excludes the predicted direction), null in PredictionBook; P2 fails as gated. Demotion clause not triggered (PB unpowered). Scoreboard 0/6.
**Data:** PredictionBook (primary — personal-portfolio forecasting) + GJP survey yr1–4 (secondary), via iqisa

## Question

theory/05 derived, and exp008 verified in the toy, that commitment decay λ is the
congestion shadow price of a finite maintenance budget: **exactly 0 for underloaded
predictors, rising with load above capacity.** Bridge 2 commits this to the observable:
*within-forecaster*, the maintenance of existing questions must decline when the
forecaster's concurrent portfolio load rises — and show no systematic load-dependence
at low load. Between-forecaster comparisons are void (selection on forecaster type).

This is the designated live observational test in the bridge contract. Per the stake in
theory/07: if this and Bridge 1 both fail, the program reclassifies as formal/normative.

## Design (fixed before running)

**Unit:** (user u, question q, 30-day window w), for windows where the pair is *old and
live*: u first forecast q at t0_uq strictly before w's start; q's end (earliest of
close/resolve for PB, date_closed for GJP) is after w's end; pair age at w ≤ 24 months.
Windows are a per-user 30-day grid anchored at the user's first-ever forecast.

**Outcome M:** 1 if u re-forecasts q during w (maintenance), else 0. Abandonment is the
sustained absence of M; a separate hazard model is redundant at this granularity.

**Load L:** number of u's *other* live pairs at w's start (t0 < w_start < end), i.e.
excluding the focal question. Regressor x = ln(1+L).

**Estimator:** user fixed effects via within-user demeaning of M and x; pooled OLS slope
b; 95% CI from cluster bootstrap over users (2000 resamples). Users need ≥12 eligible
rows and nonzero within-user load variance.

## Pre-registered predictions

- **P1 (direction, gated):** b < 0 with 95% CI excluding 0 — same-user high-load periods
  show lower per-old-question update rates. Assessed separately on PredictionBook and GJP.
- **P2 (congestion threshold, the distinctive F8 signature, gated on PB only** — GJP tour
  loads may never be sub-capacity**):** split each user's rows at their own median load;
  demeaned slope b_high (above-median rows) is more negative than b_low (below-median
  rows), Δ = b_high − b_low with CI excluding 0, AND b_low's CI includes 0. A uniform
  fixed-budget arithmetic (elasticity −1 everywhere) or generic attention-division predicts
  load-dependence at *all* loads; F8 predicts a flat-then-falling profile.
- **Descriptive (not gated):** elasticity of u's *total* monthly updates to load — full
  budget expansion (elasticity ≥ 1 in counts) would mean no binding budget; saturation
  (< 1, flattening at high load) is what a binding budget looks like from above.

**Refutation condition (binding, from theory/07):** no within-forecaster load-dependence
of maintenance decline — P1's CI excluding the negative direction — in **both**
PredictionBook and GJP refutes the resource theory's observational content and demotes
F8 to formal status. One-dataset failure = weakened, recorded, not yet demoted.

## Audit plan (M2-style, committed in advance)

- **A1 — platform prompts:** PredictionBook surfaces due/judgment prompts near close;
  update clustering at deadlines is mechanical attention, not budget congestion.
  Robustness: drop rows within 30 d of the question's end.
- **A2 — age confound:** portfolios grow with tenure while old questions go stale for
  age reasons alone. Robustness: demean within (user × pair-age bin), bins
  {1, 2, 3, 4–6, 7–12, 13–24} months.
- **A3 — engagement drift:** platform-wide or personal disengagement moves maintenance
  and load together (direction: biases *against* P1, but must be checked). Robustness:
  restrict to user-windows with ≥1 forecast of any kind (reallocation conditional on
  showing up); and drop each user's first and last 10% of tenure windows.
- **A4 — load simultaneity:** same-window resolutions/news move load and updating
  jointly. Robustness: load measured at the previous window's start (lagged).
- **A5 — arithmetic share artifact:** per-item declines are trivial if total daily
  activity is fixed by construction. The descriptive elasticity above is the check that
  the result is about budget saturation, not bookkeeping.

An effect that survives A1–A4 in direction and significance counts; one that dies under
any audit is reported as the audit's artifact, per M2.

## Results

*(nothing below this line existed at pre-registration, commit 91a28c9 in the lost
history; one post-registration change: the cluster bootstrap was reimplemented on
per-user sufficient statistics for speed — mathematically identical estimator, no design
change)*

| dataset | rows | users | mean M | P1 slope b | 95% CI |
|---|---|---|---|---|---|
| PredictionBook | 539,160 | 976 | 0.0095 | **+0.0027** | [−0.0068, +0.0173] |
| GJP | 1,163,688 | 6,725 | 0.216 | **+0.0063** | [+0.0016, +0.0111] |

- **P1 FAILS in both datasets.** GJP is *wrong-signed with the CI excluding the predicted
  direction*: within-forecaster, higher load goes with **more** old-item maintenance on the
  primary spec. PredictionBook is a null with the wrong-signed point estimate — but its CI
  ([−0.0068, +0.0173] against a base rate of 0.0095) cannot exclude even large negative
  effects: **unpowered, not an exclusion.**
- **P2 FAILS as gated** (PB): b_low = +0.0005 (CI includes 0 ✓) but Δ(high−low) =
  +0.0053, CI [−0.0059, +0.0199] — no flat-then-falling profile.
- **Unpredicted shape (GJP, descriptive):** the load–maintenance profile is an
  **inverted U** — rising through the ~60th within-user load percentile, falling steeply
  above it (split slopes +0.027 / −0.021, Δ CI [−0.073, −0.024]). The falling limb is
  congestion-shaped, but the rising limb is load-*dependence in the direction the theory
  forbids at low load* (F8 says λ = 0, i.e. flat, below capacity — not rising).
- **Audits (GJP):** the positive P1 does not survive them — A1 (drop near-deadline rows)
  −0.011 [−0.016, −0.005], A2 (user×age FE) −0.006 [−0.012, −0.000], A3 (active windows
  only) −0.084 [−0.091, −0.077], A3b (tenure-trimmed) −0.012 [−0.018, −0.006]; A4 (lagged
  load) +0.004 [−0.001, +0.008]. Per the pre-registered rule these establish that the
  *positive* primary effect is an artifact (engagement/deadline/age co-movement). They do
  **not** convert into a confirmation of the negative prediction: audits were committed as
  robustness checks on the primary spec, not as alternative confirmatory specs, and the
  large A3 effect sits exactly on the A5 arithmetic concern — conditional on showing up,
  per-item attention must fall with item count almost by bookkeeping. The A5 readout
  (within-user elasticity of *total* updates to load: +0.045 PB, +0.335 GJP, both ≪ 1)
  says total maintenance barely expands with load — consistent with a bounded budget, but
  equally with engagement noise; not gated, not claimed.
- PredictionBook audits: all CIs straddle 0 except A3b (+0.008 [+0.002, +0.019],
  wrong-signed) — no coherent structure at any load (see figure).

![exp016](figures/exp016_congestion.png)

## Verdict against the bridge contract

**NOT SUPPORTED.** The pre-registered congestion prediction failed in both datasets; in
GJP the primary CI excludes the predicted direction outright. However, theory/07's
**demotion clause requires the direction to be excluded in both datasets, and
PredictionBook — the personal-portfolio platform the bridge was designed around — turned
out unpowered** (old-item re-forecast base rate under 1%/month; load barely varies within
user against that floor). Ruling: **Bridge 2's one live observational path has been used
and produced no support; F8 is not formally demoted, but it no longer has an untested
observational bridge.** The stake in theory/07 now rests entirely on Bridge 1 (expiry)
once powered data or the lab design exists. No new observational bridge for F8 may be
invented post hoc; the lab/agent-panel design (Bridge 4's home) is the only remaining
place the congestion law can pay rent.

Two descriptive facts recorded to prevent retro-claiming (per the theory/07 convention):
(i) the GJP inverted-U load profile; (ii) sub-unit total-maintenance elasticity. Neither
was predicted; the theory's accommodation of (i) would require a low-load *rising* limb
that F8 forbids rather than merely omits.

## Caveats

- 30-day windows are coarse against GJP question lifetimes; a finer grid trades power in
  PB against noise in M. Not varied post hoc.
- Load counts live *pairs* (questions the user ever forecast, unresolved); forecasters may
  mentally drop questions long before resolution — an unobservable divergence between
  platform load and felt load that would attenuate any true effect in both directions.
- GJP loads are tournament-driven (question batches released centrally), so within-user
  load variation is partly exogenous scheduling — good for identification, but it means
  GJP forecasters may rarely sit *below* capacity, which is where λ = 0 lives.
