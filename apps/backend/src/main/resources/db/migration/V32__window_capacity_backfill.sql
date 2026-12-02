-- A legacy DoctorSlot is the time anchor for an appointment window, not a
-- single seat.  The window row is the concurrency/capacity authority.
DROP INDEX IF EXISTS ux_appointments_slot_active;

INSERT INTO appointment_windows
    (doctor_id, window_date, window_start, window_end, capacity, booked_count, status, timezone)
SELECT doctor_id,
       window_start::date,
       window_start,
       window_start + interval '1 hour',
       GREATEST(6, booked_cnt),
       booked_cnt,
       CASE WHEN booked_cnt >= GREATEST(6, booked_cnt) THEN 'FULL' ELSE 'OPEN' END,
       'UTC'
FROM (
    SELECT s.doctor_id,
           date_trunc('hour', s.slot_at) AS window_start,
           COUNT(a.id) FILTER (WHERE a.status IN ('BOOKED', 'CONFIRMED')) AS booked_cnt
    FROM doctor_slots s
    LEFT JOIN appointments a ON a.slot_id = s.id
    GROUP BY s.doctor_id, date_trunc('hour', s.slot_at)
) sub
ON CONFLICT (doctor_id, window_start, window_end) DO NOTHING;

UPDATE appointments a
SET appointment_window_id = w.id,
    original_window_start = w.window_start,
    original_window_end = w.window_end,
    check_in_open_at = COALESCE(a.check_in_open_at, w.window_start - interval '15 minutes')
FROM doctor_slots s
JOIN appointment_windows w
  ON w.doctor_id = s.doctor_id
 AND w.window_start = date_trunc('hour', s.slot_at)
WHERE a.slot_id = s.id
  AND a.appointment_window_id IS NULL;

-- Existing rows were previously hidden after the first booking.  Keep them as
-- time anchors; availability is now computed from appointment_windows.
UPDATE doctor_slots SET is_booked = FALSE;
