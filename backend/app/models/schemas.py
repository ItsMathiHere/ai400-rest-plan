"""Pydantic schemas — the single data contract for API and frontend.

Blueprint §8: "Do not let frontend and backend invent separate field names."
`frontend/src/types/index.ts` must mirror this module exactly.

Enums
    Status           Normal | Review | Priority Review | Insufficient Data
    SessionOption    Full | Limited | Rest

Raw records (§4)
    Player, TrainingSession, Match, WellnessCheckin, Injury, PlannedSessionOrRule
    Wellness scores are Optional — missing means unknown, never zero.

Import / validation (§6)
    ValidationIssue, DatasetImportResult, ImportReport

Analysis output (§5)
    TriggeredRule, PlayerAnalysis, SquadSummary, LoadPoint, PlayerDetail

Coach decision (§5)
    CoachDecisionIn, CoachDecision — stored separately from the suggestion.

TODO: declare the models above.
"""
