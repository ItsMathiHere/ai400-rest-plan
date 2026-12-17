"""Rule engine tests — the UAT scenarios in §9.

TODO:
    * normal player              -> no unnecessary flag, Full
    * high load several days     -> review, load/baseline reason shown
    * missing wellness scores    -> missing-data note, not good recovery
    * returning from injury      -> RTP context, never auto-cleared to Full
    * high load, good recovery   -> review, not forced Rest
    * every minute of 3 matches  -> high match exposure highlighted
    * two matches in a week      -> fixture congestion highlighted
    * determinism: same input produces the same result
"""
