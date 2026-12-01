-- V30__add_consultation_communication_summary.sql
-- Separates holistic communication narrative from structured clinical observations
-- so clinician-entered vitals/notes remain intact and appointments.notes audit logs
-- are never overwritten upon consultation completion.

ALTER TABLE consultation_sessions
    ADD COLUMN IF NOT EXISTS summary_communication TEXT;

