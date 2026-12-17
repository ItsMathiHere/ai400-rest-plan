# RestPlan

Rule-based rest and load decision support for a professional sports performance
coach. MVP scaffold.

> **RestPlan supports the coach's decision. It does not diagnose injuries or
> autonomously prescribe training. The coach and medical staff retain final
> authority.** Synthetic data only.

Full specification: [`docs/RestPlan_Solution_Blueprint.md`](docs/RestPlan_Solution_Blueprint.md).

## Architecture

```
Synthetic CSV / Excel data
        ↓
React coach dashboard ↔ FastAPI backend
        ↓
Python analysis service (Pandas + explainable rules)
        ↓
SQLite storage
```

| Layer | Choice | Responsibility |
|---|---|---|
| Frontend | React + Vite + TypeScript | Squad overview, player detail, flags, reasons, decision controls |
| Backend API | FastAPI | Import, validation, read APIs, decision updates |
| Analysis | pandas + Python rules | Workload, baseline comparison, context checks, explainable recommendations |
| Storage | SQLite | Imported records, analysis outputs, coach decisions |

The analysis layer is kept independent of the API and UI so its calculations can
be tested directly.

## Repository

```
backend/    FastAPI service, analysis engine, synthetic data, tests
frontend/   React coach dashboard
docs/       Solution blueprint
```

## Getting started

```bash
make install
make backend     # http://localhost:8000/docs
make frontend    # http://localhost:5173
```

Node **>= 18.18** and Python **>= 3.11** are required.

## Status

This is a **scaffold**: the directory structure, the data contract and the
project tooling are in place, and each module carries a docstring describing its
responsibility plus a `TODO` for the implementation.

Build order follows blueprint §8 — lock the data contract and sample dataset
first, then the analysis functions against a hand-checkable dataset, then the
API, then the dashboard.

### Non-negotiables for every implementation step

Carried over from the blueprint's success criteria and guardrails:

- Every flag has a clear, traceable reason based on visible data.
- Each player is compared against **their own** history; a squad average is
  never substituted for a missing individual baseline.
- Missing or insufficient data is shown as unknown / insufficient — never
  silently treated as zero.
- Thresholds live in one configuration file and are labelled provisional until
  the coach and club sign them off.
- Rules are deterministic: the same input always produces the same result.
- The coach's saved decision is stored separately from the system suggestion.
