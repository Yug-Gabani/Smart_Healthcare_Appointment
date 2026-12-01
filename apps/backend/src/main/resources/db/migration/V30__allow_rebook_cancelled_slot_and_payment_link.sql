-- V30: let a cancelled slot be rebooked, and link each appointment back to the
-- payment order that paid for it.
--
-- Two fixes, bundled because they touch the same table and the same workflow:
--
-- 1. ux_appointments_slot UNIQUE (slot_id) from V5 makes a slot un-rebookable
--    once an appointment on it has been cancelled: the row still references
--    slot_id, so INSERT of a second appointment on that slot_id violates the
--    constraint even though the slot itself is marked free. Replace it with a
--    partial unique index that only applies to live statuses (BOOKED,
--    CONFIRMED), so cancelled/completed/no-show/expired rows no longer hold
--    the slot_id hostage.
--
-- 2. appointments did not carry the payment_orders row that paid for them,
--    so the booking endpoint could not verify that payment had actually
--    happened before confirming a slot. Add payment_order_id (nullable to
--    keep legacy rows loadable) and index it for the gate lookup.

ALTER TABLE appointments DROP CONSTRAINT IF EXISTS ux_appointments_slot;

CREATE UNIQUE INDEX IF NOT EXISTS ux_appointments_slot_active
    ON appointments (slot_id)
    WHERE status IN ('BOOKED', 'CONFIRMED');

ALTER TABLE appointments
    ADD COLUMN IF NOT EXISTS payment_order_id UUID
        REFERENCES payment_orders(id) ON DELETE SET NULL;

CREATE INDEX IF NOT EXISTS idx_appointments_payment_order
    ON appointments (payment_order_id);
