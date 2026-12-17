# RestPlan
## Solution Blueprint | MVP

## 1. Executive Summary
RestPlan is a lightweight decision-support tool for a professional sports performance coach. It brings together recent training exposure, match minutes, recovery check-ins and injury/return-to-play context to highlight players who may need a modified session.

The recommended solution is a single web application with a Python rule-based analysis service, a small SQLite database and a React dashboard. Use synthetic squad data supplied as CSV/Excel. Keep the logic deterministic and explainable; do not introduce machine learning, LLMs, wearable integrations or cloud infrastructure for this MVP.

> **The MVP supports the coach’s decision. It does not diagnose injuries or autonomously prescribe training. The coach and medical staff retain final authority.**

## 2. MVP Scope and Success Criteria
### In scope
- Import synthetic player, training, match, wellness, injury and planned-session data.
- Calculate recent workload and compare it with each player’s own historical baseline and club-defined limits.
- Apply transparent review rules using load, recovery, match exposure and return-to-play context.
- Show a concise flag, the reason behind it and a suggested session option: Full, Limited or Rest.
- Allow the coach to record or override the final session decision.

### Out of scope
- Injury diagnosis, injury prediction or medical advice.
- Live wearable/device integrations or automated data collection.
- Production-grade authentication, multi-club tenancy, complex deployment or advanced ML/LLM reasoning.

### Success criteria
- Coach can import the sample squad data and view a squad-level summary.
- Every flag has a clear, traceable reason based on visible data.
- Individual baselines are used; squad averages are not substituted for personal history.
- Missing or insufficient data is shown as unknown/insufficient, never silently treated as zero.
- Coach can change the suggested option and save the final decision.

## 3. Recommended Architecture
Use a simple, modular architecture that can be implemented and demonstrated quickly. Keep the analysis engine independent from the API and UI so its calculations can be tested directly.

```text
Synthetic CSV / Excel data
        ↓
React coach dashboard ↔ FastAPI backend
        ↓
Python analysis service (Pandas + explainable rules)
        ↓
SQLite storage
```

| Layer | Recommended choice | Responsibility |
|---|---|---|
| Frontend | React | Squad overview, player detail, flags, reasons and coach decision controls. |
| Backend API | FastAPI (Python) | CSV import, validation, read APIs and decision updates. |
| Analysis | Pandas + Python rules | Workload calculations, baseline comparison, context checks and explainable recommendations. |
| Storage | SQLite | Imported records, analysis outputs and coach decisions. |
| Input | Synthetic CSV/Excel | Player, training, match, wellness, injury, schedule and club-rule data. |

Suggested project structure: frontend/ for React; backend/app/api/ for FastAPI routes; backend/app/services/ for data processing and rule evaluation; backend/app/models/ for data schemas; backend/data/ for synthetic input files; and tests/ for calculation and UAT tests.

## 4. Data Points and Input Design
For the MVP, use a small set of CSV files or one workbook with separate sheets. Keep a stable player_id across all datasets. Include dates in ISO format (YYYY-MM-DD), units in column names or documentation, and avoid mixing units.

| Dataset | Required fields | Purpose |
|---|---|---|
| Player master | player_id, player_name, position, squad_status | Identifies the player and current squad status. |
| Training sessions | player_id, session_date, duration_min, total_distance_m, high_speed_distance_m | Captures daily training exposure. |
| Matches | player_id, match_date, minutes_played, travel_day (optional) | Captures match exposure and travel context. |
| Wellness | player_id, checkin_date, sleep_score, soreness_score, mood_score | Captures self-reported recovery indicators. |
| Injuries | player_id, injury_type, injury_date, return_to_play_date, status | Highlights current or recent return-to-play context. |
| Plan and club rules | date, planned_session, match_date, weekly_load_limit (or rule value) | Provides upcoming schedule and club-defined constraints. |

### Data quality rules
- Reject or clearly report rows with an unknown player_id or invalid date.
- Detect duplicate player/date records and define a consistent handling rule.
- Preserve missing wellness values as null/unknown; do not replace them with zero.
- Document wearable/device differences if multiple sources are represented in synthetic data.
- Use a separate or adjusted baseline for returning players when sufficient post-return history exists; otherwise show insufficient baseline data and apply a conservative review flag for coach attention.

The challenge brief calls out inconsistent wearable values, incomplete wellness check-ins, careless self-reporting and different baselines for returning players. The MVP should make these limitations visible rather than pretending the inputs are perfectly reliable.

## 5. Analysis and Recommendation Logic
Start with deterministic calculations and explicit thresholds. Store the thresholds in one configuration file so they can be reviewed and adjusted without rewriting the analysis code.

### Core calculations
- Recent load: aggregate the last 7 days of training exposure (for example, total distance and high-speed distance).
- Individual baseline: calculate a typical weekly value from an agreed historical window (suggested starting point: the previous 28 days, excluding days that should not represent normal training where the dataset allows).
- Deviation: (current 7-day load − individual baseline) ÷ individual baseline × 100. Guard against a zero or unavailable baseline.
- Match exposure: total minutes played across the recent match window; highlight unusually high exposure and congested match schedules.
- Recovery context: interpret sleep, soreness and mood using the scale definitions provided with the dataset. Do not combine scores until their direction and scale are confirmed.

### Decision rules (initial, configurable examples)
| Condition | Flag / suggested handling | Reason shown to coach |
|---|---|---|
| Load materially above individual baseline or club limit | High-load review; consider Limited | Recent workload is above the player’s usual range / club limit. |
| High load plus poor recovery indicators | Priority review; consider Limited or Rest | Elevated load coincides with weaker recovery check-ins. |
| High match minutes or congested fixtures | Exposure review; consider Limited | Recent match exposure is high or recovery time is compressed. |
| Recent injury / return-to-play window | Medical/performance review; avoid automatic Full | Player is within the recorded return-to-play period. |
| Missing wellness or insufficient baseline | Data-quality / insufficient-data flag | Recovery or historical data is incomplete; recommendation confidence is limited. |
| High load but good recovery | Review, not automatic restriction | Load is elevated, while available recovery indicators are positive. |

Thresholds above are illustrative starting points, not medical or universal sports-science thresholds. Confirm exact cut-offs with the coach/performance staff and club rules before using them. If no approved threshold is available, label the condition for review rather than inventing a precise clinical limit.

### Recommendation output
- status: Normal / Review / Priority Review / Insufficient Data
- suggested_option: Full / Limited / Rest
- reason: one concise sentence grounded in the player’s visible data
- data_quality_notes: missing values, short history or source inconsistency
- coach_decision: final option selected by the coach, stored separately from the suggestion

## 6. Backend and Storage Plan
### Backend responsibilities
- Accept CSV/Excel import and validate required columns, types, dates and player references.
- Normalize input records and persist them in SQLite.
- Run the analysis service and persist the latest per-player outputs.
- Expose APIs for squad summary, player detail, analysis results and coach decisions.
- Return clear import and validation errors so data issues are visible during the demo.

### Suggested API endpoints
| Method and route | Purpose |
|---|---|
| POST /api/import | Upload/import the synthetic dataset and return validation results. |
| GET /api/squad/summary | Return squad counts, flags and summary metrics. |
| GET /api/players | List players with latest status, suggested option and reason. |
| GET /api/players/{player_id} | Return player history, workload trend and context. |
| GET /api/analysis | Return latest analysis results; optionally support date filters. |
| PUT /api/decisions/{player_id} | Save the coach’s final session option and optional note. |

### Suggested SQLite tables
- players
- training_sessions
- matches
- wellness_checkins
- injuries
- planned_sessions_or_rules
- player_analysis
- coach_decisions

Keep the first implementation simple: import, validate, analyse, display and save the coach decision. Avoid building a generic data platform or elaborate schema migration framework for this time-boxed prototype.

## 7. Frontend Experience
### Screen 1 — Squad Overview
- Show the full squad in a sortable table or compact cards.
- Display player name, recent load, deviation from individual baseline, match exposure, recovery-data availability, flag and suggested option.
- Use clear visual states for Normal, Review, Priority Review and Insufficient Data.
- Make the reason visible without requiring the coach to open every player.

### Screen 2 — Player Detail
- Show recent daily load and the player’s baseline for comparison.
- Show match minutes, recent wellness entries and injury/return-to-play context.
- Display the rule(s) that triggered the flag and any data-quality warnings.

### Screen 3 — Session Decision
- Show the suggested Full / Limited / Rest option.
- Allow the coach to select a different final option and add a short note.
- Save the final decision and clearly distinguish it from the system suggestion.

For the first demo, these can be three sections or tabs in a single React page. Prioritize readability and an end-to-end workflow over complex charts or styling.

## 8. Delivery Plan for the 2–3 Day Window
Organize work by parallel workstreams and integration milestones rather than a fixed two-week schedule. The critical path is a usable dataset → validated calculations → API → dashboard → UAT.

| Workstream | Main tasks | Deliverable |
|---|---|---|
| Data and analysis | Agree CSV schema; prepare synthetic data; validate and clean; implement 7-day load, individual baseline and context rules; test calculations. | Reusable analysis module and sample dataset. |
| Backend | Set up FastAPI; import/validation endpoint; SQLite persistence; squad/player/analysis APIs; coach decision endpoint. | Working API connected to stored data and analysis. |
| Frontend | Build squad overview; player detail; flag/reason display; coach decision control; connect API. | Coach-facing dashboard. |
| Integration and QA | Connect import-to-dashboard flow; verify edge cases; fix data/API/UI issues; prepare demo scenario. | End-to-end MVP and UAT evidence. |

### Suggested execution sequence
1. Lock the data contract and sample dataset first. Do not let frontend and backend invent separate field names.
2. Build and test the analysis function using a small hand-checkable dataset.
3. Expose the analysis through FastAPI and persist imported data/results in SQLite.
4. Build the squad overview against the agreed API response; add player detail and decision save if time allows.
5. Run the UAT scenarios below and prepare one clear demo path.

If the time window becomes tight, keep import, individual-baseline comparison, explainable flags and the squad overview as the must-have path. Player charts and additional polish are secondary.

## 9. User Acceptance Testing
| Scenario | Expected behaviour |
|---|---|
| Normal player | No unnecessary flag; show normal status and Full as the default suggestion if no other rule is triggered. |
| High load several days in a row | Flag the player for review and show the load/baseline reason. |
| Missing wellness scores | Show missing-data note; do not treat missing values as zero or infer good recovery. |
| Returning from hamstring strain | Show return-to-play context and route for coach/medical review; do not diagnose or automatically clear the player. |
| High load but good recovery | Show elevated load for review while retaining the positive recovery context; do not automatically force Rest. |
| Played every minute in last three matches | Highlight high match exposure and compressed recovery opportunity. |
| Week with two matches | Highlight fixture congestion and relevant match exposure in the upcoming plan. |

### Technical checks
- Invalid player IDs, malformed dates and duplicate records are handled consistently.
- Manually verify a sample of load and baseline calculations.
- Individual baseline is used for each player; squad average is not the fallback.
- Missing or insufficient history is explicitly labelled.
- Coach override is saved and remains distinct from the system suggestion.
- Same input data produces the same analysis result (deterministic rules).

## 10. Risks, Assumptions and Guardrails
| Area | Risk / assumption | MVP handling |
|---|---|---|
| Thresholds | No approved thresholds may be supplied in time. | Keep values configurable; label provisional rules; seek coach sign-off. |
| Baseline | Some players may not have enough historical records. | Return Insufficient Data; do not manufacture a baseline. |
| Wellness | Self-reported values may be missing or unreliable. | Show completeness and data-quality notes; avoid over-weighting one score. |
| Wearable data | Devices may report different values. | Use one agreed synthetic source for the demo or preserve source metadata. |
| Medical context | Injury information is sensitive and not a diagnosis. | Use only supplied synthetic records; show review context; leave decisions to staff. |

Use synthetic data only for the challenge. Do not present the tool as a medical system, injury predictor or replacement for performance/medical staff.

## 11. Recommended MVP Priorities
| Priority | Capability |
|---|---|
| P0 — Must have | Synthetic data import; validation; individual baseline; recent workload calculations; transparent rule engine; squad overview with flag/reason/option. |
| P1 — If time permits | Player detail trend; coach override and persistence; richer data-quality indicators; polished demo/UAT evidence. |
| Defer | Live wearable integration; machine learning; LLM-generated recommendations; complex authentication; multi-club support; production deployment automation. |

Solution-owner recommendation: demonstrate one complete, trustworthy workflow rather than many partially implemented features. A coach should be able to load the squad, identify a player requiring review, understand why, and record the final session decision.
