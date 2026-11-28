# 02 — Findings

> **RECOVERY NOTE (2026-11-28):** restored verbatim from the "Pick it back up" session
> transcript (session_01Sew5k1ZMx7TSQBxKpy8hQp), which read F1–F7 and M1 in full and wrote
> every later addition (F6 real-data paragraphs, F8, F9, M2). The F8 post-hoc status line
> was added in session 21 and survived in the 21–24 rebuild. Any edits made in sessions
> 21–24 to other entries were not visible to either recovering session.

Claims promoted from experiments. Levels: CONJECTURE → SUPPORTED (toy-model) → SUPPORTED (derived) → SUPPORTED (empirical).

## F1 — Expiry is distinct from measurement. **SUPPORTED (toy-model; expiry channel DERIVED)** — exp001, exp001b, theory/03 + exp006

In the v0 field, commitment mass leaves the field through two separable channels, neither of which is measurement:

1. **Intrinsic decay** (rate λ, uniform over the field), and
2. **Arrival flux / expiry**: outflow at τ=0 as anticipated moments arrive.

Effective decay = λ + expiry flux, additively, with the expiry term independent of λ (<1% variation across a 0→0.32 λ sweep, 5 seeds). No measurement operator exists in the model, yet the field has a lawful, decomposable loss structure.

Conceptual content: standard scoring-rule treatments conflate three events — *a prediction's moment arriving* (expiry, intrinsic to the field geometry), *the world's outcome being coupled back* (measurement), and *a prediction being abandoned* (decay). These are dynamically distinct; H2/H4 gain support.

Caveat: the dynamics are posited (OP2 still open); "SUPPORTED (derived)" requires deriving the loss channels from a minimal predictor architecture.

## F2 — Consensus can arise from prediction–prediction coupling alone. **SUPPORTED (toy-model)** — exp003

In a population of K=24 heterogeneous predictor fields coupled only through each other's predictions (no field ever measured), cross-predictor dispersion collapses (2.23 → 0.02) as coupling strength rises, overwhelming each predictor's persistently biased internal generation. A population-level field phenomenon with no scores anywhere. Single experiment so far — needs an independent replication (different coupling form / K / bias distribution) before full promotion.

**Qualifier (partial null, now twice-tested):** stable *multiple* consensus basins did not form under any tested condition — not with hard overlap-gated coupling (exp003: clusters drift into contact and merge), and not with added competitive suppression (exp003b: fragmentation is transient, cluster counts still fall over time, and strong competition destroys most commitment mass). H3's "consensus basins" is downgraded to "consensus dynamics."

**C1 → promoted to F3.**

## F3 — Pluralism is a property of the observation graph. **SUPPORTED (toy-model)** — exp003, exp003b, exp003c

Stable coexistence of multiple consensus basins is controlled by the topology of who observes whose predictions, not by the interaction functional or by heterogeneous generation:

- Interaction tuning fails: overlap gating (exp003) and competitive suppression (exp003b) only delay collapse.
- Generation anchoring fails: with community-clustered biases on a *complete* observation graph, all seeds collapse to one cluster (exp003c control).
- Graph sparsity succeeds, robustly: with 4 planted communities, basins are stable (identical cluster counts at t=6 and t=9) at every tested cross-community edge density below complete — including p_out=0.5, half of all possible cross-edges. Collapse is a dense-graph phenomenon, not pluralism a knife-edge one.

Combined with F2: dense mutual observation → consensus; sparse mutual observation → stable pluralism; both with no measurement of the world anywhere. The consensus/pluralism boundary as a function of (κ, p_out) is unmapped (exp003d if needed).

## F4 — Signed fields make conflict suppression possible, sign-conditionally. **SUPPORTED (toy-model + checked derivation)** — exp004

With the field in a signed space (commitment = |ψ|), two overlapping predictions suppress each other's commitment **iff** they conflict (opposite sign): visibility ≈ 0.85–0.91 for opposite sign vs exactly 0 for same sign, under identical dynamics. The suppression notch survives transport to the τ=0 arrival profile and is robust to moderate generation noise (unchanged at σ ≤ 0.1; destroyed only when noise swamps the decayed field). Derivation status: midpoint cancellation for symmetric conflicting packets follows from linearity + symmetry (triangle inequality gives sub-additivity generally) — checked in writing in exp004's file; the toy model adds transport and robustness.

Discriminating fingerprint vs any non-negative density model (even with nonlinear suppression bolted on): suppression conditional on *relational valence* — compatible overlap adds, conflicting overlap cancels. Predicts commitment withdrawal (hesitation) under conflicting anticipations, distinguishable from Bayesian mixing (broad but positive commitment). Where sign comes from in a real predictor is open (extends OP2).

## F5 — Ideal-predictor advection theorem; v0 terms are non-ideality parameters. **SUPPORTED (derived + verified)** — theory/03, exp006

For a Bayesian predictor with measurement withheld, the prediction field is frozen in target-time coordinates: `∂φ/∂t = ∂φ/∂τ` exactly (verified numerically to 0.7% relative residual). Aging and expiry are therefore *derived*, not posited. Every other v0 term measures departure from ideality: D = informational leakage (derived for estimate-noise: `D(τ) = (γ/2)e^{−2θτ}`, verified to 2.3%), λ = commitment withdrawal, G = anticipation renewal. **Correction to v0:** the posited increasing D(τ) is REFUTED for mean-reverting worlds — leakage is *contracted* by mean reversion at long horizons. λ and m(τ)<1 are non-derivable from inference (resource theory needed, OP3); sign origin is open (OP4).

## F6 — Observing conflicting predictions is a commitment sink. **SUPPORTED (toy-model)** — exp005

In signed populations, attraction toward a conflicting (opposite-sign) field pulls commitment toward zero rather than toward compromise. Two opposite-sign communities anticipating the same outcomes: commitment mass ratio (coupled/uncoupled) falls monotonically with cross-community observation density — 1.000 at p_out=0 down to 0.465 at full observation — while the same-sign control is exactly mass-neutral (1.000) at every density. Consequences: (a) a fourth commitment-loss channel (after decay, expiry, measurement) — social, sign-conditional, graph-gated; (b) dense observation yields consensus only among the compatible, mutual commitment destruction between incompatible camps; sparse graphs preserve not just pluralism (F3) but the ability to commit under conflict. Discriminating signature vs Bayesian pooling: cross-camp exposure should *silence* forecasts, not move them to confident compromise. Single experiment; needs replication (partial-overlap geometry, other κ) before full promotion.

**Real-data status (exp009, GJP teams): the naive behavioral bridge is REFUTED.** Treating any visible opposite-direction forecast as opposite-sign coupling predicts silencing that the data does not show — in 158,818 distance-matched exposure events, revision is unchanged (+0.008, CI [−0.008, +0.024]) and dropout is *lower* after opposing exposure (−0.015, CI [−0.029, −0.001]). F6 stands as a toy-model result; its real-world signature now requires an operational definition of sign (derivation valence ≠ direction of p — OP4), and the test population must plausibly lack shared derivation context (cross-team/adversarial, not teammates).

**Second real-data null (exp011, GJP markets, F9-mandated sign):** with sign = trade direction (action opposition), non-collaborative context, 71,248 exposure events — pooled re-trade +0.005 CI [−0.005, +0.015], dropout −0.002 CI [−0.010, +0.007]. F6's individual-level behavioral signature is now precisely null in both tested settings; remaining live options are dose-gating (a twice-seen unregistered magnitude crossover — exp011b), commitment = position magnitude rather than participation, or F6 being population-level only. Until one survives a pre-registered test, F6's real-world content should be treated as **UNSUPPORTED (empirical)** while remaining SUPPORTED (toy-model).

**Final status (exp011b): TOY-MODEL-ONLY, by pre-registered decision rule.** Both escapes failed: the dose-gating "hit" on the lum holdout was fully explained by a mechanical counterparty-fill confound (69% of events; effect −0.056 → −0.0004 after exclusion — which also retro-explains the exp009/exp011 crossovers), and the commitment-as-|position| test *reversed significantly* (+0.042, CI [+0.027, +0.056]): traders grow positions after action-opposed exposure — **contrarian reinforcement**, an anti-F6 individual-level pattern (exploratory; needs its own pre-registered test on independent data). Population-level cancellation remains an untested conjecture. Methodological yield → M2.

## F7 — The density tradeoff: correction is free among the compatible, attenuated and taxed across a sign barrier. **SUPPORTED (toy-model)** — exp007

With measurement in the population (mass-neutral re-anchoring of a few witnesses toward truth), observation density buys error-correction: −52% content error at full density among same-sign predictors, with commitment mass exactly conserved. Across a sign barrier the correction still propagates (−33% for an unwitnessed, incompatibly-derived camp) but pays the F6 tax (−23% mass). Resolves OP5: sparsity is not uniformly protective; density is the channel for both correction and destruction, split by compatibility. Provisional (single noisy intermediate point): under conflict the tax onset *precedes* the correction benefit — weak hostile exposure is all cost. Needs a finer density sweep before that clause is promoted.

## M1 — Methodological: flux audits are mandatory. — exp001b

A sign error in exp001's advection produced field snapshots that looked entirely plausible while moving mass in the wrong direction along τ. Only conservation/flux accounting exposed it. Every simulation must verify its mass budget term-by-term against the intended continuum equation.

## F8 — Commitment decay is a congestion price, not an intrinsic constant. **SUPPORTED (derived + verified, toy)** — theory/05, exp008

From the minimal resource model (injection at rate g, F5 advection, hard standing-commitment budget B, no posited decay), λ is derived as the congestion shadow price: exactly 0 below capacity (g·τ_max ≤ B), the root of `g(1−e^{−λτ_max})/λ = B` above it (verified 1–3% over a 16-point sweep; λ = 0 exact in every underloaded cell), depending on load only through g·τ_max/B, with overload limit g/B. The steady profile `m(τ) = g e^{−λ(τ_max−τ)}` shows partial commitment and decay to be one phenomenon — and under value-blind attenuation the erosion falls hardest on anticipations closest to paying off; proximity-weighted attention reverses this, making the m(τ) profile shape a readout of the attention policy (both profile forms verified ≤1.3%). Closes OP3 at the minimal level; v0's uniform λ is now the signature of a value-blind policy rather than a posit. Corollary (P4): a binding budget converts the F6 conflict sink into exact reallocation (mass pinned at B vs 74% destruction unbudgeted) — so real-world net silencing after conflict exposure requires either an underloaded predictor or conflict that consumes capacity itself; portfolio-level activity accounting discriminates.

**Post-hoc status (exp016, session 21):** Bridge 2 test NOT SUPPORTED (wrong-signed in GJP, unpowered null in PredictionBook); not demoted, but no untested observational bridge remains — see theory/07.

## F9 — Sign is the direction of prepared action; |ψ|² is the value of commitment. **SUPPORTED (derived + verified, toy)** — theory/06, exp010

Sign cannot come from inference (theory/03) — it comes from the pragmatic layer. With latent explanations z, per-explanation actions a(z,x), and quadratic execution loss, the optimal preparation is the action-valued amplitude ψ(x) = Σ w̃_z a(z,x): superposition linearity is the conditional-mean identity, readiness |ψ| cancels exactly when explanations imply opposing actions (verified to ≤0.2% MC error, including exact cancellation at opposed/equal-weight), the probability layer is blind to all of it, and ΔEU of holding the preparation equals |ψ|² (Born-like corollary, verified). F4's notch reproduces from the micro-model sign-conditionally, with partial interference at oblique action angles as a new prediction (the field is naturally vector/phase-valued; the exp004 signed field is the collinear case). Operational sign for real data: opposed implied actions — cleanest observable is trade direction (long/short) in market data; probability disagreement within a shared frame is NOT sign (this is what exp009 refuted). Limits: quadratic loss makes the mean optimal (construction, not necessity); a(z,x) assumed given.

## M2 — Methodological: event-set composition audits are mandatory for observational exposure designs. — exp011b

The lum holdout produced a pre-registered "hit" (dose-gated silencing) that was 100% mechanical: 69% of exposure events were counterparties filling the user's own order — opposing by construction, with re-trading mechanically suppressed because the user's intended transaction was complete. The tell was compositional (opposing events outnumbering supporting 2.3:1, unlike every other stratum), not statistical. Companion to M1 (flux audits): before interpreting any exposure→behavior effect, audit who generates the exposure events and whether the outcome is mechanically entailed by the event's existence. Plausible effect sizes with clean CIs survive pre-registration and still lie.
