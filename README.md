# Prediction Field

A research program on the hypothesis that **prediction is a real dynamical state with
lawful behavior between measurements** — modeled as a *prediction field* (signed
amplitude ψ over lead time τ and outcome space x, commitment read as |ψ|), with
derived dynamics (the ideal-predictor advection theorem, the congestion law for
commitment decay) and pre-registered tests against real forecasting data.

> ⚠️ **This repository is a partial reconstruction** after the original was deleted.
> Read [`RECOVERY.md`](RECOVERY.md) for what survived and what didn't.

## Where things stand (as of program session 24)

- **Empirical scoreboard: 0 confirmations in 6 pre-registered real-data tests.**
- `theory/07-bridges.md` — the binding bridge contract: every field quantity's committed
  observable and refutation condition. Read before designing any experiment.
- `theory/08` — three CONJECTURE threads (coherence/QM, thermodynamic fuel, trust/faith).
- `theory/09` — OP6: which coherence axiom would force the quantum upgrade.
- `experiments/INDEX.md` — every experiment and its verdict.
- `notes/journal.md` — session log, newest first.

## Critical path

1. Lab/agent-panel design (Bridges 1 & 4): LLM forecaster panels with controlled
   feedback withholding and imposed load.
2. Out-of-sample year-split of the exp011b reversal (unlocks or bars the social sector).
3. Bridge-1 data hunt (≥50 late-resolution questions).

## Running

```
pip install -r simulations/requirements.txt
python simulations/exp017_contextuality_bound.py      # self-contained
python simulations/exp016_congestion_test.py          # needs iqisa data, see notes/data-sources.md
```
