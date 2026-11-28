# 02 — Findings

> **RECOVERY NOTE (2026-11-28): PARTIAL FILE.** Only the F8 entry survived verbatim.
> One-line stubs for the other findings are reconstructed from journal/index text and are
> **summaries, not the original entries**. See `RECOVERY.md`.

## Stubs (reconstructed from journal + index, not original text)

- **F1 — Expiry ≠ measurement.** SUPPORTED (toy-model; derived via F5). Effective decay = intrinsic λ + arrival flux at τ=0 (exp001b).
- **M1 — Flux audits are mandatory.** Conservation accounting is the unit test of field simulations (exp001b caught a backwards advection term).
- **F2 — Consensus without measurement.** SUPPORTED (toy-model). Coupling via each other's predictions collapses dispersion monotonically in κ (exp003).
- **F3 — Pluralism is a property of the observation graph.** SUPPORTED (toy-model). Stable basins for all p_out < 1; complete-graph control collapses (exp003c; promoted from C1).
- **F4 — Sign-conditional conflict suppression.** SUPPORTED (toy-model). Signed field ψ, commitment |ψ|; opposite-sign packets cancel, same-sign never do (exp004).
- **F5 — Ideal-predictor advection theorem.** DERIVED + VERIFIED. With measurement withheld, ∂φ/∂t = ∂φ/∂τ exactly; derived D(τ) = (γ/2)e^{−2θτ} refutes the v0 posit (theory/03, exp006).
- **F6 — Conflict exposure destroys commitment.** toy-model-only (exp005); three real-data nulls + a reversal (exp009, 011, 011b).
- **F7 — Density tradeoff.** toy-model-only (exp007): correction free among compatible, taxed across the sign barrier.
- **F9 — Sign = prepared action; ΔEU = |ψ|².** DERIVED + VERIFIED (OP4 derivation, location unknown; exp010, ≤0.2% MC error).
- **M2 — Event-composition audits.** Mandatory audit class for real-data event studies (caught the exp011b counterparty-fill artifact).

## F8 — Commitment decay is a congestion price, not an intrinsic constant. **SUPPORTED (derived + verified, toy)** — theory/05, exp008

From the minimal resource model (injection at rate g, F5 advection, hard standing-commitment budget B, no posited decay), λ is derived as the congestion shadow price: exactly 0 below capacity (g·τ_max ≤ B), the root of `g(1−e^{−λτ_max})/λ = B` above it (verified 1–3% over a 16-point sweep; λ = 0 exact in every underloaded cell), depending on load only through g·τ_max/B, with overload limit g/B. The steady profile `m(τ) = g e^{−λ(τ_max−τ)}` shows partial commitment and decay to be one phenomenon — and under value-blind attenuation the erosion falls hardest on anticipations closest to paying off; proximity-weighted attention reverses this, making the m(τ) profile shape a readout of the attention policy (both profile forms verified ≤1.3%). Closes OP3 at the minimal level; v0's uniform λ is now the signature of a value-blind policy rather than a posit. Corollary (P4): a binding budget converts the F6 conflict sink into exact reallocation (mass pinned at B vs 74% destruction unbudgeted) — so real-world net silencing after conflict exposure requires either an underloaded predictor or conflict that consumes capacity itself; portfolio-level activity accounting discriminates.

**Post-hoc status (exp016, session 21):** Bridge 2 test NOT SUPPORTED (wrong-signed in GJP, unpowered null in PredictionBook); not demoted, but no untested observational bridge remains — see theory/07.
