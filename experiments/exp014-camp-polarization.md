# exp014 — camp-level GJP test of the polarization fingerprint

**RQ:** does cross-camp exposure feed camp commitment (polarization, exp013's prediction from the repulsion-calibrated coupling)?
**Status:** RUN · **Verdict:** NOT SUPPORTED — pre-registered D_camp = −0.0039, CI [−0.0073, +0.0001]; the polarization fingerprint is absent at weekly camp level, with a lean toward the convergence/attraction direction that stops just short of significance

## Design (pre-registered 69699c8 + mechanical fix c202536, before results)

GJP market-maker files (Inkling yr3 + four non-team yr4; order-book lum files excluded by the M2 audit plan — an MM counterparty is never another user). 122,400 binary-market trades → **273,179 (user, market, week) units** (159 markets, 1,324 users). Exposure for user u in week t = share of *other users'* trade volume executed by opposite-camp traders (camp = position sign before their trade); outcome = relative Δ|position| over week t+1, clipped [−1, 3]. Statistic: top-vs-bottom exposure-share tertile difference within (activity × baseline-size) strata, pooled, market-cluster bootstrap. P1 (polarization): D_camp > 0. P0 (Bayes and F6 alike): D_camp < 0.

## Audit results (run before interpretation, per the embedded plan)

- **A1 composition:** exposure tertiles well-spread (top-3-market share 0.11/0.12 — no concentration flag). share_opp spans the full range (10th pct 0.00, 90th pct 1.00).
- **A2 mechanical:** exact — every non-trading unit has r = 0 (250,294 of 273,179); non-trader rates by exposure tertile 0.928 / 0.887 / 0.933 (mid-tertile more active — a mild activity–exposure correlation, noted; it does not order low vs high, so it cannot manufacture a monotone D).
- **A3:** no baseline-imbalance flags.

## Result

**D_camp = −0.0039, 95% CI [−0.0073, +0.0001].** P1 fails. P0's negative prediction is not confirmed at 95% either (upper bound grazes zero), but the sign is opposite to polarization. Note the zero-inflation: 92% of units don't trade in the outcome week, so conditional on trading the implied effect is ~−0.05 in the Bayesian/attraction direction — descriptive only, not pre-registered.

![exp014](figures/exp014_camp_polarization.png)

## Interpretation — the social-coupling chain breaks here

The exp011b → exp012 → exp013 chain predicted a positive camp-level slope; the data says no, precisely. Where this leaves the program's social sector, honestly:

- **Attraction (F6): toy-model-only** (exp009/exp011/exp011b).
- **Repulsion/polarization: fails its first pre-registered test at camp level** (this experiment). The individual event-level reversal (+0.042, exploratory) did not propagate to weekly camp aggregates — consistent with it being a short-horizon event-level phenomenon, a selection artifact not yet identified, or scale-dependent dynamics the current field formalism does not capture.
- The only pre-registered real-data facts about social coupling so far are *absences*: no silencing, no polarization, at the tested scales and platforms.

The disciplined conclusion: **the prediction field's social sector (I[ψ] coupling of either sign) currently has no supported real-world content.** The non-social sector (F5's advection/expiry, F8's congestion λ, F9's preparation-sign construction) is untouched by this — its wishlist tests (D(τ), expiry, m(τ)-profile shape) remain open and are now clearly the higher-value empirical targets.

## Caveats

- Weekly bucketing and volume-share exposure are one operationalization; event-level and camp-level analyses answer different questions (exp011b's reversal remains an unexplained exploratory fact at its own scale).
- Zero-inflation reduces effective power; the CI is still tight enough to exclude the exp013-calibrated effect size (+0.04-scale) at this aggregation.
- One platform family (GJP MM markets).

## Next

- Redirect empirical effort to the non-social wishlist: D(τ) horizon-profile (F5) and m(τ) attention-policy shape (F8) on the iqisa Metaculus/PredictionBook data.
- The event-level reversal stays open as a puzzle; any further social-sector modeling should wait for an out-of-sample confirmation of that fact (GJP year-split), not more theory.
