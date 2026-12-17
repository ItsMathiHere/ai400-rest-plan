/**
 * The API data contract.
 *
 * This file MUST mirror `backend/app/models/schemas.py` exactly — blueprint §8:
 * "Do not let frontend and backend invent separate field names."
 *
 * TODO: declare
 *   Status, SessionOption
 *   Player, TrainingSession, Match, WellnessCheckin, Injury
 *   ValidationIssue, DatasetImportResult, ImportReport
 *   TriggeredRule, PlayerAnalysis, SquadSummary, LoadPoint, PlayerDetail
 *   CoachDecisionIn, CoachDecision
 *
 * Wellness scores are nullable — null means not submitted, never zero.
 */
