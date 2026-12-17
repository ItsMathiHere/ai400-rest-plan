"""Validation tests (§9 technical checks).

TODO:
    * invalid player_id rows are rejected and reported
    * malformed dates are reported, not coerced
    * duplicate player/date records follow the documented rule
    * missing wellness values stay unknown and are never read as zero
"""
