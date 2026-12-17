# Synthetic input data

Drop one CSV per dataset in this directory. Synthetic data only — see the
guardrails in the blueprint (§10).

| File | Required columns |
|---|---|
| `players.csv` | `player_id, player_name, position, squad_status` |
| `training_sessions.csv` | `player_id, session_date, duration_min, total_distance_m, high_speed_distance_m` |
| `matches.csv` | `player_id, match_date, minutes_played, travel_day` *(travel_day optional)* |
| `wellness_checkins.csv` | `player_id, checkin_date, sleep_score, soreness_score, mood_score` |
| `injuries.csv` | `player_id, injury_type, injury_date, return_to_play_date, status` |
| `planned_sessions_or_rules.csv` | `date, planned_session, match_date, weekly_load_limit` |

## Conventions

- `player_id` is stable across every dataset.
- All dates are ISO `YYYY-MM-DD`.
- Units are carried in the column name (`_m` metres, `_min` minutes). Do not mix units.
- A blank wellness cell means **not submitted**. Leave it blank — do not write `0`.

## Score scales

Confirm these with the coach before relying on them; the rule thresholds in
`app/core/config.py` read the scores on this scale.

| Score | Range | Direction |
|---|---|---|
| `sleep_score` | 1–5 | higher is better |
| `mood_score` | 1–5 | higher is better |
| `soreness_score` | 1–5 | **higher means more sore** |

## Known limitations to represent

The challenge brief calls these out, and the MVP should make them visible
rather than pretend the inputs are clean (§4):

- inconsistent wearable values between sources
- incomplete wellness check-ins
- careless self-reporting
- different baselines for players returning from injury

TODO: add the synthetic CSVs covering the UAT scenarios in blueprint §9.
