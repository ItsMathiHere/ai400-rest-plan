"""Workload and context calculations (§5).

Pure functions over DataFrames — no database, no FastAPI — so they can be
unit-tested directly against a small hand-checkable dataset (§8).

    recent_load()        total training exposure over the last 7 days
    individual_baseline() the player's own typical weekly value from the previous
                         28 days; returns None when history is insufficient.
                         A squad average must never be substituted (§2).
    load_metrics()       deviation = (recent - baseline) / baseline * 100,
                         guarded against a zero or unavailable baseline
    match_exposure()     recent minutes, full appearances, fixture congestion
    recovery_context()   sleep / soreness / mood reported separately — do not
                         combine until direction and scale are confirmed (§5)
    return_to_play()     current or recent RTP context from injury records

TODO: implement the functions above.
"""
