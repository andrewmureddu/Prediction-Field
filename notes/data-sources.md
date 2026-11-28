# External data sources (secured 2026-07-23, session 11b)

## Network access from remote sessions — corrected finding

Direct HTTPS to data hosts (Metaculus, Manifold, Zenodo, Dataverse, Hugging Face) is blocked,
**but**: WebSearch works, and **public GitHub repos are fully fetchable** via
`raw.githubusercontent.com` and `git clone https://github.com/...` (only `api.github.com`
is session-scoped). Datasets mirrored on GitHub are therefore reachable. The session-11
"external data impossible" journal note was wrong.

## iqisa (niplav/iqisa) — LANDED, primary source

`git clone --depth 1 https://github.com/niplav/iqisa` (635 MB; clone to scratchpad each
session — do NOT commit data into this repo). Contains:

- **GJP** (`data/gjp/`): ~3.9M forecasts. `ifps.csv` (617 questions) has `date_to_close`
  (scheduled) vs `date_closed` (actual) — the F1 wedge. `survey_fcasts.yr{1..4}.csv(.zip)`
  have per-forecast `timestamp`, `value`, `user_id`. Market transaction files too.
- **Metaculus** (`data/metaculus/public.csv.zip`, ~210k forecasts) — untriaged; likely
  longer resolution lags than GJP, check first for F1.
- **PredictionBook** (`data/predictionbook/`, ~64k) — `public.csv.zip` (63,592 forecasts,
  2,226 users, 18,667 questions; columns question_id, user_id, probability, timestamp,
  open/close/resolve_time, outcome) and `questions.csv.zip`. Census (session 21): 5,838
  user-question pairs with ≥2 forecasts; 341 users with ≥20 questions. Old-item
  re-forecast base rate <1%/month — too thin for within-user load tests (exp016).

## Feasibility census for F1 (expiry ≠ measurement), done on GJP yr1

Late resolutions (date_closed > date_to_close): 32/498 dated questions; gaps mostly 1–3
days (5 questions ≥7 d, 1 ≥30 d). Yr1 survey forecasts inside the gap: 3060 total, but only
2 late questions with ≥20 in-gap forecasts. **GJP alone is thin for F1** — check yr2–4 and
the Metaculus dump before designing exp009. F6 (conflict → silencing vs compromise) may
actually be better-powered in GJP: per-user forecast streams + team structure + `viewtime`.

## Alternative source (not yet landed)

- Autocast (`andyzoujm/autocast`): Metaculus-derived questions with crowd time series,
  publish/close timestamps — research-use-only license, hosted with Metaculus permission.
