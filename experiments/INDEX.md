# Experiment index

| # | Slug | Question (RQ) | Status | Verdict |
|---|------|---------------|--------|---------|
| 001 | field-drift | Do field observables evolve lawfully with measurement withheld? (RQ2, RQ5) | DONE | SUPPORTED (weak; corrected by 001b) |
| 001b | decay-decomposition | Is effective decay = λ + arrival flux? Replication + flux audit. (RQ2) | DONE | SUPPORTED; fixed exp001 sign error → F1, M1 |
| 002 | measurement-operators | Do projection / damping / re-anchoring leave distinguishable field signatures? (RQ3) | DONE | SUPPORTED — separable in (Δmass, Δμ) |
| 003 | population-coherence | Do coupled predictors form consensus basins absent shared measurements? (RQ4) | DONE | MIXED — consensus without measurement yes; stable multi-basins no |
| 003b | overlap-repulsion | Does competitive suppression stabilize multiple basins? (RQ4, I[φ]) | DONE | NOT SUPPORTED — transient fragmentation only, at severe mass cost |
| 003c | network-locality | Is stable pluralism a property of the observation graph rather than the interaction? (RQ4) | DONE | SUPPORTED — stable basins for all p_out < 1; complete-graph control collapses |
| 004 | signed-field | Does a signed field produce interference that a density field cannot? (OP1) | DONE | SUPPORTED — sign-conditional conflict suppression, transportable, noise-robust |
| 005 | signed-population | Do conflict (F4) and observation-graph consensus (F2/F3) interact? | DONE | SUPPORTED — conflict exposure destroys commitment (ratio 1.00→0.47 with p_out); same-sign control exactly mass-neutral |
| 007 | density-tradeoff | Does observation density buy error-correction once measurement enters, at what commitment cost? (OP5) | DONE | SUPPORTED — correction free among compatible, attenuated+taxed across sign barrier; tax onset precedes benefit |
| 008 | resource-budget | Can λ and m(τ) be derived from a finite anticipation budget? (OP3) | DONE | SUPPORTED — λ = congestion shadow price (0 below capacity); profile shape reads out attention policy; binding budget turns F6 sink into reallocation |
| 009 | conflict-exposure | Does opposing-forecast exposure silence real forecasters? (F6 signature, wishlist 1; GJP data) | DONE | NOT SUPPORTED — pre-registered silencing prediction fails; engagement maintained/protected (Bayesian-consistent); bridge hypothesis (visible disagreement = opposite sign) refuted in collaborative teams |
| 010 | sign-origin | Numeric check of OP4 derivation: sign from the preparation channel | DONE | VERIFIED — interference law, ΔEU=|ψ|², and F4's notch all ≤0.2% MC error → F9 |
| 011 | market-conflict | F6 retest with real (action-direction) sign on GJP markets | DONE | NOT SUPPORTED — precise pooled null (71k events, CIs exclude >1.5pp); twice-seen unregistered magnitude crossover → exp011b |
| 011b | dose-and-position | F6 decider: dose-gating (lum holdout) + position-magnitude commitment | DONE | BOTH FAIL — holdout hit was counterparty-fill artifact (audited away); position test reversed (+0.042 sig.) → F6 toy-model-only |
| 012 | contrarian-field | Which social coupling does the exp011b reversal select? | DONE | MIXED — economics alone gives D=0 (P1 refuted in-model); data selects repulsive χ≈−0.005; F6-type attraction bounded at ~0 |
| 013 | polarization | Population signature of the repulsive coupling (exp012's χ<0) | DONE | SUPPORTED — polarization regime: cross-camp exposure grows commitment/separation (+7% at full contact); attraction reproduces F6 collapse; echo-chamber corollary refuted (form-dependent) |
| 014 | camp-polarization | Camp-level GJP test: does cross-camp exposure feed commitment? (exp013 fingerprint) | DONE | NOT SUPPORTED — D_camp = −0.004 CI [−0.007, +0.000]; polarization absent; social sector now has no supported real-world content at any tested scale |
| 015 | D-tau-signature | F5's derived D(τ): does revision variance track mean reversion? (wishlist 3) | DONE | NOT SUPPORTED — ρ null (GJP) / wrong-signed (Metaculus); effect absent by ~2 orders; dominant real pattern (early-life settling) predicted by neither hypothesis |
| 016 | congestion-test | Bridge 2: is λ load-dependent within-forecaster? (F8, theory/07) | DONE | NOT SUPPORTED — P1 wrong-signed in GJP (CI excludes prediction), unpowered null in PB; GJP shows an unpredicted inverted-U load profile; F8 not demoted (PB unpowered) but has no remaining untested observational bridge |
| 017 | contextuality-bound | Can the formalism violate CHSH / match quantum order structure? (theory/08 T1) | DONE | ANSWERED — S_max = 2.0000 (LHV, no contextuality); order effects present but QQ ≠ 0 (non-quantum disturbance); strong coherence claim REFUTED for current formalism → OP6 |
| 006 | derived-dynamics | Numeric check of OP2 derivation (advection theorem, derived D(τ)) | DONE | VERIFIED — ideal residual 0.7%; D_emp matches (γ/2)e^{−2θτ} to 2.3%; v0 D(τ) posit refuted |

Conventions: each experiment gets `expNNN-<slug>.md` here and, if needed, `simulations/expNNN_<slug>.py`. Statuses: PLANNED → RUN → (SUPPORTED | REFUTED | INCONCLUSIVE) recorded in the file.

**Recovery note (2026-11-28):** the original repository was lost. Rows above are restored from the index text. Experiment files recovered from session transcripts: 007 (partial), 008–015 (with scripts for 008–015 except 007), 016 and 017. Write-ups and scripts for 001–006 remain lost. See `RECOVERY.md`.
