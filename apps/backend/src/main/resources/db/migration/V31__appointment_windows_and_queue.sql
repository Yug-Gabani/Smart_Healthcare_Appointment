CREATE TABLE IF NOT EXISTS appointment_windows (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    doctor_id UUID NOT NULL,
    window_date DATE NOT NULL,
    window_start TIMESTAMPTZ NOT NULL,
    window_end TIMESTAMPTZ NOT NULL,
    capacity INTEGER NOT NULL DEFAULT 6,
    booked_count INTEGER NOT NULL DEFAULT 0,
    status VARCHAR(24) NOT NULL DEFAULT 'OPEN',
    timezone VARCHAR(64) NOT NULL DEFAULT 'UTC',
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT uk_appointment_window UNIQUE (doctor_id, window_start, window_end),
    CONSTRAINT ck_appointment_window_capacity CHECK (capacity > 0),
    CONSTRAINT ck_appointment_window_booked CHECK (booked_count >= 0 AND booked_count <= capacity)
);

ALTER TABLE appointments ADD COLUMN IF NOT EXISTS appointment_window_id UUID;
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS original_window_start TIMESTAMPTZ;
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS original_window_end TIMESTAMPTZ;
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS checked_in_at TIMESTAMPTZ;
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS check_in_open_at TIMESTAMPTZ;
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS queue_status VARCHAR(32) NOT NULL DEFAULT 'SCHEDULED';
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS clinical_priority VARCHAR(32) NOT NULL DEFAULT 'ROUTINE';
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS patient_reported_severity INTEGER;
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS early_invitation_status VARCHAR(32) NOT NULL DEFAULT 'NONE';
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS eligible_for_waiting_room BOOLEAN NOT NULL DEFAULT FALSE;
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS claimed_at TIMESTAMPTZ;
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS claimed_by_user_id UUID;
ALTER TABLE appointments ADD COLUMN IF NOT EXISTS join_deadline TIMESTAMPTZ;

CREATE INDEX IF NOT EXISTS idx_appointments_queue ON appointments(doctor_id, queue_status, checked_in_at);
CREATE INDEX IF NOT EXISTS idx_appointments_window ON appointments(appointment_window_id);

CREATE TABLE IF NOT EXISTS early_consultation_invitations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    appointment_id UUID NOT NULL REFERENCES appointments(id) ON DELETE CASCADE,
    doctor_id UUID NOT NULL,
    patient_id UUID NOT NULL,
    status VARCHAR(24) NOT NULL DEFAULT 'PENDING',
    sent_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMPTZ NOT NULL,
    responded_at TIMESTAMPTZ,
    created_by_user_id UUID NOT NULL,
    response_reason TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_early_invites_pending ON early_consultation_invitations(status, expires_at);
CREATE UNIQUE INDEX IF NOT EXISTS uk_early_invite_pending ON early_consultation_invitations(appointment_id) WHERE status = 'PENDING';

CREATE TABLE IF NOT EXISTS queue_audit_events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    appointment_id UUID NOT NULL REFERENCES appointments(id) ON DELETE CASCADE,
    doctor_id UUID NOT NULL,
    actor_user_id UUID,
    event_type VARCHAR(64) NOT NULL,
    previous_status VARCHAR(64),
    new_status VARCHAR(64),
    reason TEXT,
    metadata_json TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_queue_audit_appointment ON queue_audit_events(appointment_id, created_at DESC);
