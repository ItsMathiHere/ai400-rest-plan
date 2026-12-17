"""The explainable rule engine (§5).

Deterministic by design: the same inputs always produce the same output. No
machine learning, no LLM calls. Every rule carries the reason text shown to the
coach so a flag can always be traced back to visible data.

Rules to implement (§5 decision table):
    LOAD_ELEVATED / LOAD_HIGH      load materially above the individual baseline
    CLUB_LIMIT_EXCEEDED            above the club-defined weekly limit
    POOR_RECOVERY                  weaker sleep / soreness / mood check-ins
    RECOVERY_POSITIVE              positive context, so load is reviewed not
                                   automatically restricted
    WELLNESS_INCOMPLETE            too few check-ins to judge recovery
    MATCH_MINUTES_HIGH             high recent match exposure
    CONSECUTIVE_FULL_MATCHES       full minutes in consecutive matches
    FIXTURE_CONGESTION             several matches inside the recovery window
    RETURN_TO_PLAY                 inside the recorded RTP period — never
                                   auto-cleared to Full
    NO_RECENT_TRAINING /
    INSUFFICIENT_BASELINE          data gaps -> Insufficient Data

TODO: implement each rule as a small function returning TriggeredRule | None,
plus evaluate() to resolve status, suggested_option and reason conservatively —
anything unclear becomes a coach review, not an automatic restriction.
"""
