-- Add soft-deactivation flag on doctor_slots so schedule regeneration and slot deletion
-- can hide slots that are still referenced by historical/cancelled appointments
-- (appointments.slot_id is ON DELETE RESTRICT) without crashing on FK violations
-- or leaving deactivated days visible to patients.

ALTER TABLE doctor_slots
    ADD COLUMN IF NOT EXISTS is_active BOOLEAN NOT NULL DEFAULT TRUE;

CREATE INDEX IF NOT EXISTS ix_doctor_slots_active
    ON doctor_slots (doctor_id, is_active, slot_at);
