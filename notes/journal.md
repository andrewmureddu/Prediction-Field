# Research journal

Newest entry first. Every session appends one.

> **RECOVERY NOTE (2026-11-28):** the original repository was deleted. This journal was
> rebuilt in two passes: sessions 24–18 and 7–2 + bootstrap from the session-21–24
> conversation; the rest of session 17, sessions 16–9 (including 11b) and all of session 8
> from the "Pick it back up" session (session_01Sew5k1ZMx7TSQBxKpy8hQp), which wrote them.
> The journal is now complete. Commit hashes cited below refer to the lost history. See
> `RECOVERY.md`.

---

## 2026-07-24 (session 24) — theory/09: OP6 answered to the literature's limit

**Done:** wrote `theory/09-op6-reconstruction.md` — CONJECTURE + synthesis, no data
contact. OP6 ("what coherence axiom forces the quantum upgrade?") is answered as far as
the quantum-reconstruction theorems answer it, translated into prediction terms:

- **Axiom C (continuous reversibility of maximal predictions)** — Hardy's single-word
  difference between classical and quantum. Ingredients: continuity of evidence,
  reversibility of ideal updating (= F5's reversibility half, already derived in
  theory/03 without recognizing its role), maximality preservation. Accepting all three
  excludes the classical simplex.
- **Axiom T (local tomography)** — joint predictions fully elicitable from parts +
  correlations; an elicitability/Dutch-book norm. Forces complex over real — directly
  relevant since our field is real-valued and real QM is the known near-miss.
- **Axiom P (purification)** — noted as the formal statement of the "part of a larger
  whole" premise; carries the CDP reconstruction; recorded as correspondence, not
  support.
- **Convergence:** C + T ⇒ projective measurement ⇒ QQ = 0 — the same at-measurement
  signature exp017 showed the current formalism violates and humans satisfy.

**The residue, stated as OP6's open core:** reconstructions make the choice binary but
don't tell prediction theory which side it's on — a discretely-hopping predictor is
classical, not incoherent. Open: does any fact about anticipation *forbid* the simplex?
Designated first attempt: the F8/budget route (continuous resource reallocation forcing
continuous state interpolation) — flagged as a fourth conjecture, not begun.

**Next:** empirical critical path unchanged (lab design; exp011b year-split; Bridge-1
hunt). The C-from-budget derivation is the queued derivation-tier task.

---

## 2026-07-24 (session 23) — exp017: the formalism is neither classical-contextual nor quantum

**Done:** exp017 — the in-model contextuality audit designated by theory/08 Thread 1.
CHSH maximization over signed bipartite fields + exp002 operators + F9 readout (200
restarts), plus sequential-measurement order-effect algebra with the Wang–Busemeyer QQ
statistic.

**Found:**
- **S_max = 2.0000 exactly** (classical control also 2.0000). Structural reason found in
  implementation: exp002's transformative (re-anchor) settings are gauge-equivalent to
  threshold relabelings — the operators never change the measurement basis, so all
  settings read one joint density and Fine's theorem forces LHV. The sign structure
  can't help because probabilities are never taken over superposed *contexts*.
- **Order effects exist (+0.076, projection ↔ re-anchor) but violate the QQ equality
  (q = −0.078 ≠ 0)** — the parameter-free constraint every quantum projective system
  satisfies and ~70 human survey datasets support. So the formalism is *sub-quantum in
  correlations and non-quantum in disturbance* — worse for the strong claim than
  predicted.
- One M1-tradition bug caught pre-interpretation: the first re-anchor implementation
  folded mass piecewise toward the anchor, never crossing x=0 — block-diagonal in
  sign(x), accidentally commuting with the projection and hiding the order effect. The
  uniform-drift form (exp002's actual operator) fixed it; B-outcome normalization also
  corrected (probabilities now sum to 1).

**Ruling:** theory/08 Thread 1's strong claim ("QM is the study of prediction-coherence")
is **REFUTED for the current formalism**, as pre-stated. Promoted **OP6**: what coherence
axiom forces the quantum upgrade (phase / non-commuting bases)? The QQ finding gives OP6
an unexpected empirical handle: QQ compliance is an at-measurement, parameter-free test
with existing human data — the right side of the bridge diagnosis — but any data contact
requires a theory/07 bridge first.

**Next (priority order):** unchanged from session 21 — (1) lab/agent-panel design
(Bridges 1 & 4), (2) exp011b year-split, (3) Bridge-1 data hunt. OP6 is theory work,
available for a derivation-tier session; a QQ bridge proposal would precede any test.

---

## 2026-07-24 (session 22) — theory/08: three conjectures (coherence, fuel, glue)

**Done:** wrote `theory/08-conjectures-coherence-fuel-glue.md` — a CONJECTURE-only note,
no data contact, no new bridges, capturing three speculative threads from discussion:

1. **Coherence (QM correspondence):** the premise "QM is the study of prediction
   self-coherence" identified with QBism's core claim; exp010's ΔEU=|ψ|² noted as a
   checkpoint, not evidence. Load-bearing obstruction: the current real-valued field is
   a noncontextual local model (Spekkens boundary) — designated exp017 (in-model CHSH/KS
   bound) with the expected result stated in advance: classical bound holds, refuting
   the strong claim for the current formalism.
2. **Fuel (thermodynamic budget):** F8's B conjectured to be free-energy-bounded
   (Still–Sivak–Crooks–Bell anchor); prediction as a disequilibrium phenomenon with
   boundary condition ψ→0 at equilibrium; falsifiable in the Bridge-4 lab design by
   metering physical budget vs item count. Cosmological persistence questions ruled
   permanently out of bounds (unpriceable).
3. **Glue (trust/faith — social sector, barred):** budget + costly measurement force
   most commitment to be held unverified → trust as mandatory default, measurement the
   expensive exception; faith classified as the τ-less sector (the only permanent
   commitments F5 permits). Two rent-test predictions recorded to prevent retro-claiming:
   congestion → more trust; faith load → degraded finite-horizon maintenance.

**Program note:** this is deliberately speculative work after the 0/6 reckoning; the
note's stated job is to make the ideas killable, not to enjoy them. The empirical
critical path is unchanged: lab/agent-panel design (Bridges 1 & 4), exp011b year-split,
Bridge-1 data hunt. exp017 is cheap and in-model; it can run whenever a session wants a
derivation-tier task.

---

## 2026-07-23 (session 21) — exp016: Bridge 2 fails. Scoreboard 0/6.

**Done:** exp016 — the designated Bridge-2 test: within-forecaster load-dependence of
old-item maintenance, PredictionBook (primary, 539k user-question-months, 976 users) +
GJP (1.16M rows, 6,725 users). Pre-registered with the M2-style audit plan A1–A5
(91a28c9) before any outcome was computed. One post-registration change: bootstrap
reimplemented on per-user sufficient statistics (identical estimator, speed only).

**Found (NOT SUPPORTED):**
- **P1 fails in both datasets.** GJP: b = +0.0063 CI [+0.0016, +0.0111] — wrong-signed,
  CI excludes the predicted direction. PB: +0.0027 CI [−0.0068, +0.0173] — null, and
  against a <1%/month base rate the CI can't exclude even large negative effects:
  **unpowered, not an exclusion.** P2 (flat-then-falling) fails as gated.
- **Unpredicted: GJP's load profile is an inverted U** — maintenance *rises* with load to
  the ~60th within-user percentile, falls steeply above. The falling limb looks like
  congestion; the rising limb is load-dependence in a direction F8 forbids (λ=0 means
  flat below capacity, not rising). Audits kill the positive primary effect
  (engagement/deadline/age artifacts) but can't be converted into confirmation — the big
  negative conditional-on-active slope sits exactly on the pre-declared A5 arithmetic
  concern. Total-maintenance elasticity ≪ 1 in both datasets (recorded, not claimed).

**Ruling per the contract:** Bridge 2's demotion clause requires directional exclusion in
BOTH datasets; PB's lack of power means F8 is **not demoted** — but the bridge is spent.
Recorded in theory/07: no re-test on these platforms counts, no replacement observational
bridge may be added, and the stake now loads entirely on Bridge 1 (expiry) plus the
Bridge-4 lab design. Synthesis scoreboard updated to 0/6.

**Next (priority order):**
1. **Draft the lab/agent-panel design** (Bridges 1 & 4 home): LLM-forecaster panels with
   controlled feedback withholding and imposed portfolio load — the only remaining venue
   where expiry, D(τ), and the congestion law can all be tested under their scope
   conditions. This is now the program's critical path.
2. Out-of-sample year-split of the exp011b reversal (unlocks or permanently bars the
   social sector).
3. Bridge-1 data hunt (a source with ≥50 late-resolution questions) — passive; check
   candidates as they appear, don't force it.

---

## 2026-07-23 (session 20) — theory/07: the bridge contract

**Done:** wrote `theory/07-bridges.md`, the binding contract demanded by the 0/5 scoreboard:
every surviving field quantity now has a committed observable and a refutation condition,
stated before any further data contact; amendments only ahead of the tests they affect.

**Key rulings:**
- **Diagnosis codified:** the theory describes prediction *between* measurements; panels
  only show behavior *at* measurement. The five bridge failures all instantiate this.
- **Bridge 1 (expiry):** committed observable = maintenance drop at unresolved target-date
  passage; currently unpowered everywhere (GJP: 5 questions; Metaculus: structurally
  impossible) — awaiting new data or the lab design. Void if tested thin.
- **Bridge 2 (congestion, F8):** within-forecaster load-dependence of maintenance decline —
  **testable NOW on PredictionBook/GJP; designated exp016.** The one live observational path.
- **Bridge 3 (m(τ) profile):** demoted to classification — can neither confirm nor refute;
  claims no rent.
- **Bridge 4:** D(τ), |ψ|², and all measurement-withheld quantities are lab-only (agent
  panels with controlled feedback withholding); marked "formally supported, observationally
  unpriced."
- **Social sector barred** from data until the exp011b reversal survives an out-of-sample
  year-split. The two unpredicted facts are ruled: contrarian reinforcement — unexplained,
  no accommodation posits allowed pre-confirmation; early-life settling — accommodated but
  evidentially worthless (recorded to prevent retro-claiming).
- **The stake:** if Bridges 1 and 2 both fail pre-registered tests, the program reclassifies
  as formal/normative theory, in those words. No post-hoc bridges may rescue it.

Synthesis updated to point at 07 as required reading before designing experiments.

**Next (priority order):**
1. **exp016 — Bridge 2:** within-forecaster congestion test on PredictionBook + GJP, with
   M2 audit plan in the pre-registration.
2. Out-of-sample year-split of the exp011b reversal (unlocks or permanently bars the
   social sector).
3. Draft the lab/agent-panel design for Bridges 1 & 4 (feedback-withholding protocol).

---

## 2026-07-23 (session 19) — exp015: D(τ) signature absent. Scoreboard 0/5.

**Done:** exp015 — first test of the derivation-backed (non-social) sector: per-question
revision-variance τ-slope β vs crowd mean-reversion θ̂ (semi-independent: individual
revisions vs early-window crowd medians). Pre-registered (97b915a). GJP primary
(265 questions, median 422 revisions each), Metaculus secondary (36).

**Found (NOT SUPPORTED, decisively):** ρ(β, θ̂) = +0.02 CI [−0.10, +0.15] (GJP);
+0.35 CI [+0.02, +0.62] (Metaculus — wrong sign); observed β within ±0.05/day vs the
derived −2θ scale of −0.2..−1.0/day: the predicted effect is absent by ~two orders before
sign even enters. P0 (news-clock) ALSO failed its premise: only ~1/3 of questions have
variance falling toward resolution — the dominant pattern is **early-life settling**
(revision volatility highest when a question is young), predicted by neither hypothesis.

**Synthesis updated with an empirical scoreboard: 0 confirmations / 5 pre-registered
tests** across both sectors. The write-up holds both readings: bridge failure (D(τ) is a
measurement-withheld quantity; panels are never feedback-free) vs the theory's class
structure not describing real forecasters — with the burden now explicitly on the theory.
Bridge assumptions are named the program's central problem in the synthesis.

**Next (priority order):**
1. **Bridge-first consolidation:** write theory/07 stating, for each surviving field
   quantity, its committed observable and what result would refute it — BEFORE any further
   data contact. (The program's discipline now demands theory pay rent in advance.)
2. The two unpredicted descriptive facts (contrarian reinforcement; early-life settling)
   as targets: can the existing formalism accommodate either without new posits? If not,
   say so in findings.
3. Controlled-feedback-withholding test of D(τ)/expiry (lab/agent setting, e.g. LLM
   forecaster panels with feedback control) — the only clean home for the F5 sector's
   empirical content identified so far.

---

## 2026-07-23 (session 18) — exp014: no polarization either. The social sector is empirically empty.

**Done:** exp014 — the camp-level GJP test of exp013's polarization fingerprint,
pre-registered with the M2 audit plan embedded (69699c8; mechanical datetime fix c202536).
273,179 (user, market, week) units from the MM files (lum excluded by audit design).

**Found (NOT SUPPORTED):** D_camp = −0.0039, CI [−0.0073, +0.0001]. Polarization predicts
positive; the estimate is (marginally) negative. Audits clean: no market concentration,
mechanical check exact (all non-traders r=0), mild mid-tertile activity imbalance that
cannot produce a monotone artifact. The CI excludes exp013's calibrated effect scale.

**Program reckoning:** the social-coupling chain (exp011b reversal → exp012 repulsion
calibration → exp013 polarization prediction) broke at its first pre-registered contact.
Standing assessment, now in the synthesis: **the field's social sector has no supported
real-world content at any tested scale** — attraction toy-model-only (3 tests), repulsion
rejected at camp level (1 test), and the individual event-level reversal is an unexplained
exploratory fact that must be confirmed out-of-sample before any further social
theorizing. The non-social sector (F5/F8/F9 derivations) is untouched by this and holds
the remaining open wishlist items.

**Next (priority order):**
1. **F5's D(τ) signature** (wishlist 3) on iqisa Metaculus/PredictionBook data: long-lag
   revision variance shrinking with horizon in mean-reverting domains. Non-social,
   derivation-backed, untested.
2. **F8's m(τ) profile shape** (attention-policy readout) — forecast confidence-by-horizon.
3. Out-of-sample year-split confirmation of the exp011b reversal (before ANY new social
   modeling).

---

## 2026-07-23 (session 17) — exp013: repulsion's population signature is polarization

**Done:** exp013 — exp005's two-camp geometry rebuilt at agent level (F9 prepared actions,
anchoring + one observation/step), sweeping χ ∈ {−0.005 empirical, 0, +0.005 F6-type} ×
p_out × 5 seeds. Predictions P1–P4 in the script header before running.

**Found:** P1–P3 confirmed, P4 refuted.
- Repulsion → **polarization**: commitment and separation grow monotonically with cross-camp
  exposure (+7.2% at p_out=1). Attraction → F6-direction collapse (−6.3%) in the same model
  (consistency with exp005). χ=0 exactly flat.
- **P4 (echo chambers erode commitment under repulsion) REFUTED**: magnitude-blind repulsion
  from k·sign(ψ) inflates |ψ| past the anchor within camps too. Side-predictions depend on
  coupling form; the exposure *slope* is the form-robust fingerprint.
- Metric degeneracy noted: separation ≡ 2·mean|ψ| in symmetric camps.

**Theory state:** three population regimes keyed to the social coupling's sign — attraction:
consensus/destruction (F2/F6, toy); repulsion: polarization (empirically favored via
exp011b→exp012); zero: inert. The camp-level data fingerprint is rising commitment AND
separation with cross-camp exposure — distinct from both Bayesian convergence and F6
silencing.

**Next (priority order):**
1. **Pre-registered camp-level GJP test** of the polarization fingerprint, with the M2 audit
   plan (event/exposure composition) written into the pre-registration. Needs a power check
   first (~5–7% effects at calibrated χ).
2. Out-of-sample confirmation of the individual reversal (GJP year-split).
3. Magnitude-tracking repulsion variant if data motivates.

*[Recovery note (2026-11-28): the entries from here down to session 8 were restored
verbatim from the "Pick it back up" session transcript, session_01Sew5k1ZMx7TSQBxKpy8hQp.]*

---

## 2026-07-23 (session 16) — exp012: the data wants repulsion, not attraction

**Done:** exp012 — minimal F9 agent market (belief/confidence heterogeneity, price impact,
Bayesian social nudge, field coupling χ toward observed action), measured exactly like
exp011b, to ask which χ the empirical +0.042 reversal selects.

**Found (MIXED, informative):**
- **P1 refuted in-model:** pure economics (χ=0) gives D ≈ 0 at every impact scale and
  window — the market re-equilibrates, individual trades leave no persistent signal.
  The "confident traders buy the dip" selection story does NOT explain the reversal in an
  equilibrating market.
- **P2 verified + extension:** D(χ) monotone, zero exactly at χ=0; even χ=+0.002 of F6-type
  attraction is detectable and wrong-signed. Empirical +0.042 selects **χ ≈ −0.0054 —
  repulsive**: observers push their prepared action AWAY from observed opposing commitments.
  Individual-level F6 attraction bounded at ~0.
- Two integrity catches this session: the sweep's negative-χ arm was silently disabled by a
  `chi > 0` guard (tell: bit-identical rows; fixed before interpretation), and the P1
  refutation was diagnosed (equilibration) rather than parameter-tuned away — the amendment
  is recorded in the script header.

**Program reorientation:** the individual social term in the field's I[ψ] is now
hypothesized REPULSIVE (differentiation in action space — exp003b's mechanism, resurfacing
at the individual level where it was never tested). Population implication: polarization
(mutual reinforcement of opposed camps), not consensus or silencing — a third macroscopic
signature, distinct from both F2 and F6, and testable in GJP camp aggregates.

**Next (priority order):**
1. **exp013 — population signature of repulsive coupling:** toy sweep χ<0 in the exp005
   two-camp geometry; predict exposure-dependent camp separation/commitment growth
   (polarization), then pre-register the corresponding GJP camp-level test.
2. Pre-registered out-of-sample confirmation of the reversal itself (split GJP by year).
3. F5's D(τ) wishlist test (still untouched).

---

## 2026-07-23 (session 15) — exp011b: F6 goes toy-model-only; the data says the opposite

**Done:** exp011b, pre-registered with an explicit decision rule (9cee27b): (P-A) dose-gating
tested on a genuine holdout — the never-analyzed Lumenogic double-auction files (~86k human
trades) — and (P-B) commitment measured as |net position| change, a never-examined outcome.

**The audit that mattered (→ M2):** P-A initially HIT (C_retrade −0.039, pooled −0.056).
Compositional anomaly (opposing:supporting 2.3:1) flagged a mechanical confound: in a double
auction the next "opposing trade" is often the counterparty FILLING YOUR ORDER, after which
you mechanically stop trading; bigger fills fake the dose effect. Counterparties are 100%
identifiable in these files; excluding fills of u's own orders (69% of events!) erased
everything: pooled −0.0004 CI [−0.015, +0.015]. The hit was an artifact; it also
retro-explains the exp009/exp011 crossovers. New methodological finding **M2: event-set
composition audits are mandatory** — pre-registration does not protect against mechanically
entailed outcomes.

**P-B reversed, significantly:** relative Δ|position| after opposed vs aligned exposure =
**+0.042 CI [+0.027, +0.056]**, monotone across price-impact bins. Traders don't shrink
commitment under conflict — they **double down**. Contrarian reinforcement, anti-F6.

**Verdict (per decision rule): F6 is TOY-MODEL-ONLY.** Three pre-registered tests across
three platforms, using the theory's own sign definition: two precise nulls, one artifact,
one significant reversal. Findings and synthesis updated. The honest state: the signed-field
formalism is internally beautiful (F4/F9 derivations stand) but its flagship social
prediction has no individual-level empirical support, and the one clean empirical pattern
found points the other way.

**Next (priority order):**
1. **Theorize the reversal honestly:** can the F9 preparation field produce contrarian
   reinforcement from selection (strong-prior traders read opposition as mispricing), or
   does the social coupling term need a sign flip at individual level? Small model first
   (exp012), then a pre-registered test on independent data (PredictionBook? Metaculus dump).
2. F5's D(τ) signature (wishlist 3) — independent of the F6 saga, still untouched, and the
   iqisa Metaculus dump may power it.
3. Population-level F6 (net-field cancellation in aggregates) — only with a design that
   survives an M2-style audit plan written in advance.

---

## 2026-07-23 (session 14) — exp011: second null. F6's behavioral shadow is in real trouble.

**Done:** exp011 — the mandated F6 retest with F9's operational sign (trade direction) on GJP
prediction markets. Design pre-registered and pushed (7248d7a) before results. Primary
stratum: 122k binary-market trades → 71,248 exposure events, 164 markets, 1,329 users.

**Found (NOT SUPPORTED, precise):** pooled re-trade opp−sup = +0.005, CI [−0.005, +0.015];
dropout −0.002, CI [−0.010, +0.007]. No silencing after genuinely action-opposed exposure,
in a non-collaborative context, against an economic incentive gradient that pointed the
other way. Team-market stratum also null. With this the naive-bridge defense is spent:
the theory's own sign definition was used and the effect is absent at the 1.5-pp level.

**Twice-seen exploratory pattern (unregistered, flagged both times):** the engagement
difference reverses with exposure magnitude — opposing engages MORE at small exposures,
flips to the F6 direction at the largest (Q4: −2.3 pp re-trade, +2.8 pp dropout). Same
crossover shape as exp009's distance bins. Two datasets, two contexts, same dose-dependent
flip. This is now the only F6-shaped signal in real data.

**Status change:** F6 real-world content marked UNSUPPORTED (empirical) in findings while
remaining SUPPORTED (toy-model). Program discipline: two pre-registered nulls outweigh a
clean toy mechanism; the synthesis reflects it.

**Next (priority order):**
1. **exp011b — one pre-registered test, three hypotheses:** (a) opposing×magnitude
   interaction (dose-gating), (b) position-size change as the commitment observable
   (|ψ| = magnitude, not participation), (c) if both fail, F6 is population-level only —
   mark it so. This decides F6's empirical fate; run it next.
2. OP4 depth: derive a(z,x) opposition from generative structure.
3. F5's D(τ) wishlist test (untouched, and independent of the F6 saga).

---

## 2026-07-23 (session 13) — OP4 answered: sign is the direction of prepared action (F9)

**Done:** theory/06-sign-origin.md (derivation, checked in writing) + exp010 (Monte-Carlo
check). The move: theory/03 proved sign can't come from inference; F8 already said commitment
is maintained *preparation*, not probability — and preparation is action-valued, so opposition
is possible. Under quadratic execution loss the optimal preparation is u*(x) = E[a(z,x)|x]:
an action-valued amplitude ψ that superposes linearly (conditional-mean identity).

**Found (F9, SUPPORTED derived+verified):**
- MC-optimized preparation reproduces the two-beam interference law |w·â₁+(1−w)·â₂| at every
  (θ, w) to ≤0.002, including exact cancellation at opposed/equal-weight, while the
  probability layer stays flat at 1 (blind by construction).
- **Born-like corollary:** ΔEU of holding the preparation = |ψ|² exactly (verified ≤0.002).
  The field's natural intensity is derived, not conventional; conflicted anticipation is
  worthless in expected utility.
- F4's midpoint notch reproduces from the micro-model: suppression 0.00/0.29/0.96 at
  θ=0/π/2/π — sign-conditionality derived, and *partial interference at oblique action
  angles* is a new prediction (field is naturally vector/phase-valued; exp004 = collinear case).
- **Operational sign for real data:** opposed implied actions. Cleanest observable: trade
  direction (long vs short). Probability disagreement within a shared frame is NOT sign —
  the construction retroactively predicts exp009's null.

**Program state:** every v0 ingredient now has a derivation or construction — advection/expiry
(F5), D(τ) (F5), λ/m(τ) (F8), sign (F9). G remains an unproblematic postulate. The formalism's
remaining debts are empirical, not conceptual.

**Next (priority order):**
1. **exp011 — the mandated retest:** exp009's exposure design on GJP pm_transactions with
   trade direction as sign (non-collaborative context, action-valued sign observable).
   Pre-register: opposing-trade exposure → reduced re-trading/participation (F6) vs
   Bayesian engagement. This is now the program's decisive external test.
2. Derive a(z,x) opposition from generative-model structure (OP4's remaining depth).
3. exp009b dose–response with own-extremity stratification (cheap).

---

## 2026-07-23 (session 12) — exp009: first real-data test, and it's a NULL

**Done:** exp009 — the F6 silencing signature (wishlist item 1) tested on GJP team-condition
data: 983k binary-question forecasts → 158,818 distance-matched exposure events (opposing vs
supporting teammate forecasts). Design pre-registered in the script header and committed
(600afba) *before* results were computed. F1 was checked first and is unpowered everywhere:
GJP has only 5 late-resolution questions with in-gap forecasts; Metaculus closes questions
to forecasting before resolution, so no in-gap activity exists at all.

**Found (NOT SUPPORTED — recorded as a first-class null):**
- Revision within 7 d: opposing−supporting = +0.008, CI [−0.008, +0.024]. No silencing.
- Dropout: −0.015, CI [−0.029, −0.001] — significant, and in the *Bayesian* direction:
  conflict exposure mildly protected engagement.
- Movement toward the opposer: not reduced (+0.017, CI includes 0).
- Unregistered exploratory: within opposing exposures, revision falls monotonically with
  conflict magnitude (0.369 → 0.302) while supporting stays flat — F6-flavored dose–response,
  but confounded with own-forecast extremity; follow-up only.

**Interpretation discipline:** what failed is the *bridge hypothesis* (any visible
opposite-direction forecast = opposite-sign coupling), not the field dynamics. Teammates
share derivation context; in the model's own terms their disagreements may be same-sign.
But that defense is only honest if sign gets an operational definition — **OP4 is now
data-urgent**: without it, F4/F6/F7 have no testable real-world content. Synthesis and
findings updated accordingly.

**Next (priority order):**
1. **OP4 — operationalize sign** (derivation valence). Then retest exp009's design on a
   population without shared derivation context (cross-team GJP? adversarial platforms;
   GJP pm_transactions offer a non-collaborative context).
2. Exploratory dose–response with own-extremity stratification (cheap exp009b).
3. F5's D(τ) signature (wishlist 3) — untouched and testable in principle on iqisa data.

---

## 2026-07-23 (session 11b) — the network blocker was wrong: external data SECURED

**Correction to session 11's blocker note** (user prompted a recheck): direct HTTPS is
indeed blocked to data hosts, but WebSearch works and **public GitHub repos clone freely**
(only api.github.com is session-gated). Found and landed `niplav/iqisa` (635 MB): GJP
~3.9M forecasts, Metaculus ~210k, PredictionBook ~64k — with exactly the fields wishlist
items 1–2 need (`date_to_close` vs `date_closed`; per-forecast timestamps/users). Details
and re-clone instructions in `notes/data-sources.md` (data stays out of the repo).

**Feasibility census (GJP yr1):** the F1 late-resolution window exists but is thin — 32
late questions, gaps mostly 1–3 days, only 2 yr1 questions with ≥20 in-gap forecasts.
Before designing exp009: census yr2–4 + the Metaculus dump (likely longer lags), and
assess F6 power (per-user streams + teams + viewtime look promising).

**Next:** exp009 — pre-register the F1 (or F6, whichever the census powers) analysis in
the script header, then run against iqisa. The external-validity debt is finally payable.

---

## 2026-07-23 (session 11) — OP3 answered: decay is a congestion price (F8)

**Blocker first (important for future sessions):** the top-priority thread — external data, wishlist 1/2 — is **impossible from this execution environment**: the network policy blocks Metaculus, Manifold, Hugging Face, Zenodo, and Dataverse (only GitHub/PyPI/npm pass, and GitHub access is scoped to this repo). The data hunt needs a session run from an environment with open network, or the user fetching a dataset into the repo. Fell back to the next-ranked thread, OP3.

**Done:** theory/05-resource-theory.md (derivation, checked in writing before running) + exp008 (numeric check). Minimal resource model: injection at rate g at the horizon, F5 advection, hard standing-commitment budget B — no decay posited anywhere.

**Found (F8, SUPPORTED derived+verified):**
- λ derives as a **congestion shadow price**: exactly 0 below capacity, root of `g(1−e^{−λτ_max})/λ = B` above (fits 1–3%, 16-cell sweep; equal-load cells give identical λ; overload limit g/B). v0's uniform λ is now the signature of value-blind proportional attenuation, not a posit.
- Steady profile `m(τ) = g e^{−λ(τ_max−τ)}`: partial commitment = decay seen in profile. Interpretation slip caught from the figure before write-up: the profile *erodes toward arrival* (value-blind congestion eats the anticipations about to pay off), not "ramps up" as first drafted. Proximity-weighted attenuation (rate Λ/w, w=e^{−ρτ}) reverses this and matches its derived profile to ≤1.3% — **m(τ) shape is an attention-policy readout**, a measurable fingerprint (confidence-by-horizon profiles).
- **P4 discriminator:** a binding budget converts the F6 conflict sink into *exact reallocation* (mass pinned at B; same cancellation dynamics destroy 74% unbudgeted). So net silencing after conflict exposure ⟂ binding budget — real abstention data must show either underload or capacity-consuming conflict. This sharpens wishlist item 1: portfolio-level activity accounting is the discriminating measurement.

**Program state:** the derivation program is essentially complete at the minimal level — aging/expiry (F5), D(τ) (F5), now λ and m(τ) (F8). Remaining postulates: G (unproblematic) and sign (OP4). M1 flux audit asserted in exp008 (holds to 1e−9).

**Next (priority order):**
1. **External data (wishlist 1 or 2) — needs open network or a user-supplied dataset in the repo.** F8 adds the portfolio-accounting discriminator and the m(τ)-shape fingerprint to the wishlist's testable signatures.
2. OP4 — origin of sign; last stipulated ingredient.
3. exp007b / soft-budget OP3 refinement only if something downstream needs them.

---

## 2026-07-23 (session 10) — exp007: the density tradeoff (OP5 answered, F7)

**Done:** exp007 — first population experiment with measurement. Truth x*=0; witnessed community (4 members re-anchored to truth every 25 steps — mass-neutral operator, so all mass loss is the F6 tax) vs an unwitnessed, opposite-sign, oppositely-biased community reachable only via cross-camp observation. p_out sweep × 3 seeds, same-sign control.

**Found (F7, SUPPORTED):**
- Same-sign: density is pure benefit — error −52% at full density, mass *exactly* 1.000. Social error-correction among the compatible is free.
- Conflict: correction crosses the sign barrier (unwitnessed camp error −33%) but is both attenuated (33% vs 52%) and taxed (mass −23%). Being corrected by an incompatible source improves your content while destroying your commitment.
- Provisional: at p_out=0.15 the tax has started (−9% mass) with zero accuracy gain — tax onset precedes benefit; "occasional hostile exposure" may be the worst regime. One noisy point; flagged, not promoted.

**OP5 closed in the synthesis.** The population story is now two-sided and coherent: observation density is the single channel carrying consensus (F2), correction (F7), and destruction (F6), with compatibility (sign) deciding which you get, and topology (F3) deciding whether pluralism survives.

**Next (priority order):**
1. **External data (wishlist 1 or 2)** — unchanged as the milestone that matters. F7 adds a third testable pattern: correction-with-disengagement after cross-camp exposure (forecast moves toward accuracy while participation drops).
2. exp007b — fine p_out sweep to settle tax-before-benefit (only if it becomes load-bearing).
3. OP3 / OP4 as before.

---

## 2026-07-23 (session 9) — consolidation: theory/04-synthesis.md

**Done:** wrote the synthesis — the theory as it stands after F1–F6: derived skeleton (F5) with a term-by-term status table, the four commitment-loss channels, the observation-graph organization of population phenomena, coherence check across findings, open problems, ranked empirical wishlist. Updated CLAUDE.md and README so future sessions read the synthesis first.

**Yield of the coherence check:**
- F1/F5/F6 loss channels compose consistently; F4 robustness vs F6 collapse are compatible (coupling ≠ noise).
- One genuine gap found and logged as **OP5**: the model currently assigns *no benefit to observation density* because no population experiment has included measurement. F2/F3/F6 make sparsity look uniformly protective; the coherence-vs-commitment tradeoff under actual error-correction is unmodeled. This is the most important thing the consolidation surfaced.
- Honest program summary written into the synthesis: a coherent, partially derived formalism with six internally consistent toy-model findings and **zero external contact**.

**Next (priority order):**
1. **Empirical wishlist item 1 or 2** — find real forecasting/prediction-market data with (a) exposure-to-disagreement events (F6: silencing vs compromise) or (b) unresolved-target-date passage (F1: expiry drop without resolution). This is the milestone that matters now.
2. **OP5 — density's upside:** population experiment with measurement included; does error-correction compensate the conflict tax?
3. OP3 / OP4 (resource theory; sign origin) — foundational, no crisp attack yet.

---

## 2026-07-23 (session 8) — exp005: conflict exposure destroys commitment (F6)

**Done:** exp005 — two opposite-sign communities of 12 anticipating the same outcome region, attraction along observation graphs, p_out sweep × 3 seeds, with κ=0 baseline and same-sign control. Predictions pre-registered in the script header before running.

**Found (F6, SUPPORTED, unusually clean):** commitment mass ratio falls monotonically with cross-community observation density (1.000 → 0.877 → 0.663 → 0.465), while the same-sign control is *exactly* 1.000 at every density — the conflict effect is fully sign-conditional, and graph sparsity fully shields it. New loss channel (the fourth), sharpens F3 (dense observation = consensus among the compatible, mutual destruction between the incompatible), and yields the program's best real-world discriminator so far: signed fields predict cross-camp exposure *silences* forecasts where Bayesian pooling predicts confident compromise.

**Program state:** all founding arcs closed — RQ2/RQ5 (F1), RQ3 (exp002), RQ4 (F2, F3, F6), OP1 (F4), OP2 (F5 + refuted D(τ) posit). Open: OP3 (resource theory — now must also cover the conflict sink), OP4 (sign origin), and the external-validity debt (no real-world data touched yet).

**Next (pick one):**
1. **Consolidation:** write `theory/04-synthesis.md` — the theory as it stands, findings F1–F6 in one coherent statement, with the empirical-test wishlist. The repo has six findings across eight sessions and no unifying document; before more simulation, state clearly what is claimed.
2. OP3 — resource theory of commitment (λ, m(τ), conflict sink from a finite anticipation budget).
3. External validity: hunt for a public forecasting dataset with feedback lags to test F1 or F6.

Recommendation: consolidation first — it's cheap, it will expose any incoherence among F1–F6 while the details are fresh, and both OP3 and the data hunt will be better aimed afterwards.

---

## 2026-07-23 (session 7) — OP2: dynamics derived, D(τ) posit refuted

**Done:** theory/03-ideal-predictor.md (derivation) + exp006 (numeric check). Minimal predictor = Kalman filter over an OU world, measurement withheld after t=0.

**Found:**
- **Ideal-predictor advection theorem (F5):** with no new information, the field is frozen in target-time coordinates — `∂φ/∂t = ∂φ/∂τ` *exactly* (numeric residual 0.7%). Aging and expiry are DERIVED; the sign exp001b fixed empirically is the sign the derivation demands. F1's expiry channel upgraded.
- **Reinterpretation of v0:** D, λ, G are non-ideality parameters (leakage, commitment withdrawal, renewal). The field equation is a phenomenology of imperfect predictors with an exactly-solvable ideal skeleton. This is the right framing for the whole program going forward.
- **A v0 posit refuted:** derived `D(τ) = (γ/2)e^{−2θτ}` *decreases* with horizon in mean-reverting worlds (verified to 2.3%) — v0 posited the opposite. Class-relative: constant for random walks, increasing only for unstable worlds.
- **Limits of derivation:** λ and m(τ)<1 cannot come from inference (densities normalize; nothing decays) — they need a resource/attention theory (OP3). Sign (F4) also not derivable here — new OP4.
- **Third audit catch (M1 pattern):** first exp006 run missed the derived curve by 55% because the script's forgetting noise wasn't propagated through the world dynamics; the propagated form satisfies the clean law exactly. Fixed in both script and theory note before interpreting.

**Program state:** the posited-dynamics debt is substantially paid — two of four v0 terms derived, one posit refuted and corrected, the remaining two explicitly labeled as postulates awaiting a resource theory.

**Next (pick one):**
1. **exp005 — signed populations** (F4 × F2/F3 interaction), now on firmer dynamical ground.
2. **OP3 — resource theory of commitment:** derive λ and m(τ) from a predictor with a finite anticipation budget. Completes the derivation program; probably harder.

Recommendation: exp005. OP3 needs a modeling idea that hasn't crystallized; exp005 is well-posed now and its result (does dense observation of conflicting predictions collapse commitment rather than produce consensus?) would constrain what the resource theory must explain.

---

## 2026-07-23 (session 6) — exp004 signed field: OP1 answered

**Done:** exp004 — real signed field ψ, commitment = |ψ|, same linear intrinsic dynamics. Conditions A / B / A+B / A−B; visibility metric at the packets' midpoint; noise sweep with 5 seeds. Two metric bugs caught before interpretation: a "decoherence time" defined as first V<0.5 crossing (fires at t=0, before packets even overlap) and rectified-noise bias pushing V→0.5 at large σ (fixed by subtracting a noise-only run's |ψ| floor).

**Found (F4, SUPPORTED):** sign-conditional conflict suppression — V ≈ 0.85–0.91 opposite-sign vs exactly 0 same-sign; the notch survives to the τ=0 arrival profile; robust at σ ≤ 0.1, killed only by SNR collapse at σ=0.3 late-time. Kept honest in the writeup: deterministic cancellation is a *derivation made visible* (linearity + symmetry; triangle inequality); the empirical content is transport, robustness, and the sign-conditionality fingerprint that no density model (even with nonlinear suppression) reproduces — density models can't make suppression conditional on relational valence. Behavioral shadow: conflict → commitment withdrawal (hesitation), vs Bayesian mixing's broad-but-positive commitment.

**Program state:** all four founding RQ threads now have first-pass answers — RQ2/RQ5 (F1: expiry ≠ measurement), RQ3 (operators separable), RQ4 (F2+F3: consensus/pluralism = observation-graph density), OP1 (F4: signed fields, sign-conditional conflict). Everything rests on posited toy dynamics — that's now the program's main vulnerability.

**Next (pick one):**
1. **OP2 derivation** — build a minimal concrete predictor (e.g., a small recurrent/Bayesian filter emitting anticipations) and *derive* D(τ), λ(τ), expiry, and ideally the origin of sign, instead of positing them. Upgrades F1/F4 toward "SUPPORTED (derived)" and de-risks the whole stack. Recommended: the posited-dynamics debt is now the binding constraint.
2. exp005 — signed population: does dense observation of *conflicting* predictions produce commitment collapse instead of consensus? (F2×F4 interaction; flashy but adds a fourth finding on the same debt.)

---

## 2026-07-23 (session 5) — exp003c network locality: C1 supported, RQ4 arc closed

**Done:** exp003c — 4 planted communities of 6, attraction only along observation-graph edges, κ=0.3, p_out sweep {0, 0.05, 0.15, 0.5, 1.0} × 3 seeds. Community-clustered biases seed the basins. The p_out=1.0 complete-graph run was added mid-session as a confound control after the first sweep showed pluralism surviving even p_out=0.5 — the design had changed both graph *and* bias structure vs exp003, so the graph needed to be isolated as the cause.

**Found:** **C1 SUPPORTED → promoted to F3.** Control was decisive: complete graph + clustered biases collapses every seed, so bias anchoring alone doesn't rescue pluralism; graph density does. Every p_out < 1 gives stable basins (first time in the whole 003 series that cluster counts held between checkpoints), including p_out=0.5. Sharpened C1: pluralism isn't a near-disconnection knife-edge; collapse is the special (dense-graph) case. Findings now state the RQ4 arc's combined result: dense observation → consensus (F2), sparse observation → stable pluralism (F3), no world-measurement anywhere.

**RQ4 arc (003 → 003b → 003c) closed.** Loose end: the (κ, p_out) phase boundary is unmapped — only worth exp003d if something downstream needs the boundary's shape.

**Next (pick one):**
1. **exp004 — signed field (OP1).** Does a signed/complex field produce interference phenomena a density field cannot? High risk, highest conceptual payoff; would be the first test that touches the field's *representation* rather than its couplings.
2. **OP2 — derivation.** F1's "SUPPORTED (derived)" upgrade: derive D(τ), λ(τ), expiry from a minimal predictor architecture. Lower risk, consolidates existing findings.

Recommendation: exp004. The program has three toy-model findings resting on the same posited dynamics; testing a representational alternative probes whether the formalism's *shape* is right, which matters more now than consolidating rate constants.

---

## 2026-07-23 (session 4) — exp003b overlap repulsion

**Done:** exp003b — added competitive suppression `I_rep = -ρ φ_i p̄_{-i}(x)` to the hard-gated κ=0.3 regime, ρ ∈ {0,1,4,16} × 3 seeds, 900 steps with a mid-run stability checkpoint.

**Caught mid-run:** first implementation (raw-field product) was numerically dead — quadratic in the decaying field amplitude, identical output at every ρ including identical mass, which was the tell. Switched to normalized-density suppression (better motivated anyway: it depends on *where* others predict, not how much they commit). Lesson consistent with M1: check that a new term actually moves the mass budget before interpreting its sweep.

**Found:** NOT SUPPORTED. Repulsion engages cleanly (dispersion monotone in ρ; transient fragmentation, up to [3,4,4] clusters at t=6 for ρ=16) but basins are unstable — cluster counts fall by t=9 at every ρ — and strong competition costs ~5/6 of commitment mass. Second consecutive failure of the basin conjecture, this time against its own proposed rescue.

**Theory yield:** promoted **C1** to findings: stable pluralism may be a property of the *observation graph* (who can see whose predictions), not of any shared-space interaction functional. Sharp, falsifiable: exp003c should get stable basins from a disconnected/sparse observation graph and lose them as edges are added.

**Next:** exp003c (network locality / C1 test) is now clearly the top thread — it would either establish the one mechanism left standing or force a real rethink of H3. exp004 (signed field) stays queued behind it.

---

## 2026-07-23 (session 3) — exp003 population coherence

**Done:** exp003 — K=24 predictor fields, heterogeneous generation biases, coupled only via each other's predictions, zero measurements. Swept κ × {uniform, gated, gated-hard} × 3 seeds. When soft gating failed to produce basins, tested the diffusion-percolation explanation directly with a hard overlap threshold before writing it up.

**Found (mixed — recorded as such):**
- **Consensus without measurement: yes.** Dispersion collapses monotonically with κ (2.23 → 0.02) in all modes, despite each predictor's internal model continuously regenerating anticipation at its own bias. Promoted as **F2** (SUPPORTED, toy-model, needs one independent replication).
- **Stable multi-basins: no.** Gating delays consensus and preserves clusters at weak coupling, but every κ ≥ 0.3 run ends in one cluster; disjoint clusters drift into contact and merge. Attractive-only interaction can't sustain pluralism. H3's "consensus basins" weakened to "consensus dynamics" in findings.

**Next (pick ONE):**
1. **exp003b** — add overlap-repulsion to `I[φ]` (predictors differentiate away from crowded anticipations) and see if stable pluralism appears. This directly probes the missing structure in `I[φ]` and would restore or definitively kill the basin conjecture.
2. exp004 — signed field / interference (OP1). Higher risk, bigger payoff.

Recommendation for next session: exp003b first — it's a small delta on existing code and the basin question is now sharply posed.

---

## 2026-07-23 (session 2) — exp001b replication + exp002 measurement operators

**Done:**
- **exp001b** (λ sweep × 5 seeds, flux audit). The audit immediately **falsified exp001's mechanism**: advection had a sign error and mass was exiting at τ_max, not τ=0. Fixed the physics in both scripts, reran everything, updated exp001's writeup with a correction note.
- With corrected dynamics: fitted − λ = 0.322–0.324 constant across λ ∈ [0, 0.32] — the decay decomposition (effective = intrinsic λ + arrival flux) is cleanly additive; flux-based prediction matches fits to ~10% (constant offset, consistent with Euler/upwind bias).
- Promoted **F1 (expiry ≠ measurement)** to `theory/02-findings.md` as SUPPORTED (toy-model), plus **M1**: flux audits are mandatory — plausible-looking snapshots hid a backwards advection term.
- **exp002** (measurement operator signatures). The three candidate couplings are cleanly separable in (Δmass, Δμ_near): projection = mass loss + shift; damping = mass loss only; re-anchor = shift only. RQ3 is empirically decidable in principle. Projection is the unique operator that is both informative and costly.

**Next (priority order):**
1. **exp003** — population of coupled fields; consensus basins without shared measurements (RQ4).
2. exp002b (only if needed) — sweep operator strengths to check the signature classifier is robust; test measurement *sequences*.
3. OP2 — derive D(τ), λ(τ), and ideally the expiry term from a minimal predictor architecture; F1 needs "SUPPORTED (derived)".
4. Higher-order integrator if the ~10% flux-prediction bias starts mattering.

**Lesson recorded:** eyeballing field snapshots is not verification. exp001's backwards advection looked completely plausible. Conservation accounting is the unit test of field simulations.

---

## 2026-07-23 — Bootstrap session

**Done:**
- Set up the repository: hypothesis statement (`theory/00-hypothesis.md`), formalism v0 (`theory/01-formalism.md`), experiment index, session conventions (`CLAUDE.md`), references survey stub.
- Built and ran **exp001** (field drift, measurement withheld). Verdict: SUPPORTED (weakly). The field evolves lawfully with no measurement operator in the model.

**Found:**
- Effective commitment decay (≈0.248) ≫ posited intrinsic decay (λ=0.08). The gap is *arrival flux* at τ=0: predictions expire when their moment arrives, independent of measurement. This suggests **expiry ≠ measurement** as a structural distinction — possibly the first real theoretical yield of the program. Needs replication (exp001b sweep) before promotion to `theory/`.

**Next (in priority order):**
1. exp001b — λ sweep + multi-seed replication; derive the arrival-flux term analytically and check the fit.
2. exp002 — implement the three candidate measurement operators (projection / damping / re-anchoring) and characterize their distinct field signatures vs plain expiry (RQ3).
3. exp003 — population of coupled fields; look for consensus basins without shared measurements (RQ4).
4. Think about OP1 (signed/complex field for genuine interference) — don't build until exp004 has a crisp discriminating question.

**Open worry to keep honest about:** in a posited model, lawfulness is cheap. The program's real tests are (a) analytic derivations that constrain the dynamics (OP2), and (b) eventually, signatures in real predictor systems (trained models, forecasting panels) with feedback withheld.
