"""Input validation. Problems are reported, never silently repaired (§4).

Checks to implement:
    * required columns present per dataset
    * dates parse as ISO (YYYY-MM-DD); invalid values reported, not coerced
    * player_id resolves against the player master
    * duplicate player/date records handled by one consistent, documented rule
    * missing wellness scores preserved as unknown and reported

TODO: implement validate(dataset, df, known_ids) -> (clean_rows, issues).
"""
