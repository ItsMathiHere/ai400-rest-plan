# RestPlan — backend

FastAPI + pandas + SQLite. See `../docs/RestPlan_Solution_Blueprint.md`.

> RestPlan supports the coach's decision. It does not diagnose injuries or
> autonomously prescribe training. The coach and medical staff retain final authority.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

Interactive docs: http://localhost:8000/docs

## Layout

```
app/
  api/        FastAPI routers — HTTP only, no business logic
  services/   import, validation, metrics, rule engine, analysis orchestration
  models/     pydantic schemas (the contract shared with the frontend)
  core/       settings, thresholds, database
data/         synthetic CSV input (see data/README.md)
tests/        calculation and UAT tests
```

The analysis layer is deliberately independent of the API and UI so its
calculations can be tested directly (blueprint §3).

## API

| Method and route | Purpose |
|---|---|
| `POST /api/import` | Import the synthetic dataset, return validation results |
| `GET /api/squad/summary` | Squad counts, flags and summary metrics |
| `GET /api/players` | List players with latest status, suggestion and reason |
| `GET /api/players/{player_id}` | Player history, workload trend and context |
| `GET /api/analysis` | Latest analysis results (optional date filter) |
| `PUT /api/decisions/{player_id}` | Save the coach's final option and note |

## Thresholds

Every threshold lives in `app/core/config.py`. The values are **provisional**
starting points for the demo, not approved clinical limits — confirm them with
the coach and performance staff before use (§5, §10).

## Tests

```bash
pytest
ruff check .
mypy app
```
