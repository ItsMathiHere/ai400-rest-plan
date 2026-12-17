"""SQLite connection handling and schema bootstrap.

Blueprint §6 asks for simple storage, so this stays plain `sqlite3` — no ORM and
no migration framework for a time-boxed prototype.

Tables to create (§6):
    players, training_sessions, matches, wellness_checkins, injuries,
    planned_sessions_or_rules, player_analysis, coach_decisions

TODO: implement get_connection(), a transactional session() context manager,
init_db() for idempotent schema creation, and a get_db() FastAPI dependency.
"""
