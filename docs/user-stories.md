# User Stories — PulseCare

**Project:** Smart Healthcare Appointment and Triage System
**Course:** IT314 Software Engineering · Autumn 2026–27
**Group:** 6

User stories are grouped by the sprint that delivered them. Format: *As a [role], I want [feature], so that [benefit]* — followed by acceptance criteria and the linked Functional Requirement.

---

## Sprint 1 — Foundation and Authentication
*Oct 6 – Oct 19, 2026*

**Sprint goal:** Project skeleton + role-based authentication so other sprints have a solid foundation to plug into.

---

### US-1.1 Patient registration
> **As a** patient
> **I want** to create an account with my email and a password
> **so that** I can start booking appointments and viewing my medical history.

**Linked FR:** FR-01
**Priority:** M
**Acceptance:**
- Email must be unique; duplicate registration returns 409 Conflict with a clear message.
- Password must be ≥ 8 characters; shorter passwords are rejected client-side and server-side.
- On success, response includes `accessToken` + `refreshToken` and the user lands on their dashboard.

### US-1.2 Doctor sign-up for approval
> **As a** doctor
> **I want** to register with my specialty and medical registration number
> **so that** the admin can review and approve my profile before I see patients.

**Linked FR:** FR-01, FR-15
**Priority:** M
**Acceptance:**
- Specialty and registration number are required for `role=DOCTOR`.
- Account is created in `PENDING` status; doctor cannot see appointments until admin approves.
- Admin sees the application on the admin dashboard with a one-click Approve / Reject.

### US-1.3 Secure login session
> **As a** registered user
> **I want** my login session to be secure with a short-lived access token and a rotating refresh token
> **so that** a stolen access token has limited blast radius.

**Linked FR:** FR-01 **Linked NFR:** NFR-01
**Priority:** M
**Acceptance:**
- Access token TTL ≤ 15 minutes; refresh token TTL ≤ 7 days.
- Refresh token is rotated on use — the same refresh token cannot be used twice.
- Storing token hashes (not raw values) in the DB.

### US-1.4 Logout from all devices
> **As a** user
> **I want** to log out everywhere at once
> **so that** I can secure my account if I ever suspect it has been compromised.

**Linked FR:** FR-01
**Priority:** M
**Acceptance:**
- `POST /api/auth/logout` revokes every active refresh token for the user.
- Existing access tokens expire naturally within 15 minutes; any API call with them after logout succeeds but refresh fails, forcing re-login.

---

## Sprint 2 — Doctors, Hospitals, Slot System
*Oct 20 – Nov 2, 2026*

**Sprint goal:** Patient can find a doctor and see when they're free. Foundation for booking.

---

### US-2.1 Browse doctors by specialty
> **As a** patient
> **I want** to filter doctors by specialty and hospital
> **so that** I can quickly find relevant care.

**Linked FR:** FR-03
**Priority:** M
**Acceptance:**
- `/api/v1/doctors?specialty=Cardiology&hospitalId=…` returns only matching ACTIVE doctors.
- Search respects partial matches (case-insensitive) on specialty.
- Doctors in PENDING / REJECTED / SUSPENDED status are hidden from patient-facing search.

### US-2.2 Doctor sets weekly schedule template
> **As a** doctor
> **I want** to configure my weekly schedule (days, hours, slot length)
> **so that** slots are generated automatically without me entering each one.

**Linked FR:** FR-04
**Priority:** M
**Acceptance:**
- Schedule template saved to `doctor_schedule_template` table.
- `SlotGeneratorService` produces next-14-days of slots on save.
- Modifying the template regenerates upcoming unbooked slots without touching booked ones.

### US-2.3 Patient sees only available slots
> **As a** patient
> **I want** the slot picker to show only unbooked, future slots
> **so that** I don't try to book a time that's already taken.

**Linked FR:** FR-04
**Priority:** M
**Acceptance:**
- `/api/v1/doctors/{id}/slots` returns `booked=false` slots whose `slot_at > now()`.
- Slots on hold by another patient (via Redis soft-hold) are marked `onHold=true, heldByYou=false` and shown but not selectable.

### US-2.4 Hospital search by city and specialty
> **As a** patient
> **I want** to search hospitals by my city and the type of care I need
> **so that** I can find hospitals within travel distance.

**Linked FR:** FR-03
**Priority:** M
**Acceptance:**
- `/api/v1/hospitals?state=Gujarat&city=Ahmedabad&specialty=Cardiology` returns matching rows.
- Hospitals without any ACTIVE doctor in the chosen specialty are visible but marked as "No doctors available through PulseCare."

### US-2.5 Doctor profile with bio and photo
> **As a** doctor
> **I want** to upload a profile photo, bio, and languages spoken
> **so that** patients have context when picking me.

**Linked FR:** FR-02
**Priority:** S
**Acceptance:**
- Photo upload supports JPEG/PNG up to 5 MB; stored in Cloudinary with local disk fallback.
- Bio is up to 500 words.
- Changes reflect on the public doctor-detail page immediately.

---

## Sprint 3 — Triage, Appointments, Prescriptions
*Nov 3 – Nov 16, 2026*

**Sprint goal:** Patient can go from symptom to booked appointment via triage; doctor can issue a prescription. The core clinical loop.

---

### US-3.1 Patient describes symptoms via questionnaire
> **As a** patient
> **I want** to describe my chief complaint and symptoms through a one-question-at-a-time questionnaire
> **so that** I don't feel overwhelmed by a long form.

**Linked FR:** FR-05, FR-06 **Linked NFR:** NFR-09
**Priority:** M
**Acceptance:**
- Questionnaire presents a single question per screen with progress indicator (1 of 6).
- Patient can go back to any previous question without losing answers.
- Submit fails gracefully if required fields are empty.

### US-3.2 Advisory urgency with suggested specialty
> **As a** patient
> **I want** to see an advisory urgency level (EMERGENCY / URGENT / ROUTINE) and the suggested specialty
> **so that** I know how quickly to see a doctor and what kind.

**Linked FR:** FR-05, FR-07 **Linked DR:** DR-15
**Priority:** M
**Acceptance:**
- Urgency and specialty appear within 3 seconds of submission.
- EMERGENCY urgency includes a "Call 108 / 112" prompt.
- Every assessment displays "This is advisory, not a diagnosis — a doctor always reviews before any treatment" (DR-15).

### US-3.3 Book after triage
> **As a** patient
> **I want** booking to require triage first
> **so that** clinical priority is respected when I pick a slot.

**Linked FR:** FR-04, FR-05
**Priority:** M
**Acceptance:**
- Direct access to `/book` without a completed triage requires the patient to fill a shortcut intake first.
- The booking request stores `assessmentId`, carrying urgency forward to the doctor's queue.

### US-3.4 Doctor sees queue sorted by urgency
> **As a** doctor
> **I want** my queue sorted by urgency (EMG → URG → RTN) and slot time
> **so that** I see the sickest patients first.

**Linked FR:** FR-09
**Priority:** M
**Acceptance:**
- EMG rows have a red left border; URG amber; RTN green.
- Sorting is client-side after fetch so switching scopes (active / past / all) is instant.

### US-3.5 Doctor writes and signs prescription
> **As a** doctor
> **I want** to draft a prescription, edit it until I'm satisfied, then sign it to make it final
> **so that** the patient receives a legally valid document only when I'm sure.

**Linked FR:** FR-16 **Linked DR:** DR-03
**Priority:** M
**Acceptance:**
- DRAFT prescriptions are invisible to the patient.
- Signing an empty prescription (no medications) is rejected.
- After SIGNED, no field is editable; only void is available.

### US-3.6 Void and re-issue instead of edit
> **As a** doctor
> **I want** to void a signed prescription with a written reason and issue a corrected one
> **so that** the audit trail reflects what actually happened.

**Linked FR:** FR-16 **Linked DR:** DR-03
**Priority:** M
**Acceptance:**
- Void requires a non-blank reason (up to 500 chars).
- Voiding creates a NEW row with status VOIDED and `void_of` pointing at the original.
- Patient sees both records: the voided and the corrected.

### US-3.7 Patient views and downloads prescription PDF
> **As a** patient
> **I want** to view my signed prescriptions and download them as a PDF
> **so that** I can show them at a pharmacy.

**Linked FR:** FR-16
**Priority:** M
**Acceptance:**
- `/prescriptions` shows every SIGNED prescription of the patient.
- Each has a "Download PDF" button; PDF includes doctor name, hospital, signature timestamp, medications with dose/frequency/duration/meal timing.
- Draft prescriptions are hidden from the patient.

---

## Sprint 4 — Video Consultation + Pharmacy
*Nov 17 – Nov 23, 2026*

**Sprint goal:** Telehealth video calls work end-to-end; prescriptions flow to pharmacies for fulfillment.

---

### US-4.1 Patient joins video consultation
> **As a** patient
> **I want** to join a secure video consultation at the booked time
> **so that** I don't have to travel for routine care.

**Linked FR:** FR-10 **Linked DR:** DR-09
**Priority:** S
**Acceptance:**
- Join button active 15 min before slot time until 45 min after.
- Patient must acknowledge the recording consent + safety disclaimer before the camera turns on.
- Session marked IN_PROGRESS when both parties connected.

### US-4.2 Live transcription during call
> **As a** doctor
> **I want** my patient's speech transcribed in real time
> **so that** I don't have to type while listening.

**Linked FR:** FR-11
**Priority:** S
**Acceptance:**
- Deepgram transcription appears in the sidebar with a 1-2 second lag.
- Transcript is editable by the doctor before being saved to the consultation summary.

### US-4.3 AI-generated consultation summary
> **As a** doctor
> **I want** a one-click structured summary at the end of the call
> **so that** I don't have to write visit notes from scratch.

**Linked FR:** FR-11 **Linked DR:** DR-15
**Priority:** S
**Acceptance:**
- Summary has five sections: communication_summary, observations, doctor_advice, prescribed_actions, follow_up.
- If ai-service is unreachable, a template fallback summary is produced.
- Summary is marked with `ai_powered=true` so the audit trail distinguishes LLM output from clinician-authored notes.

### US-4.4 Consent and safety disclaimer before recording
> **As a** patient
> **I want** the recording consent and safety disclaimer shown before my video call
> **so that** I know what will be captured and how it will be used.

**Linked FR:** FR-10 **Linked DR:** DR-09
**Priority:** M
**Acceptance:**
- Consent card lists: "This call will be transcribed. The transcript is used to generate a summary your doctor reviews before adding to your record."
- Patient must click "I agree" to continue.
- Consent timestamp is saved in `consultation_sessions`.

### US-4.5 Patient orders medications from prescription
> **As a** patient
> **I want** a "Order through PulseCare pharmacy" button on each signed prescription
> **so that** I don't have to physically visit a pharmacy.

**Linked FR:** FR-12
**Priority:** S
**Acceptance:**
- Button creates a `pharmacy_order` in status NEW linked to the prescription.
- Button changes to "Order placed · Received" and is disabled after one click per prescription.
- Patient sees the current order status on `/orders`.

### US-4.6 Pharmacist manages orders on a dashboard
> **As a** pharmacist
> **I want** a dashboard of incoming orders with status transitions
> **so that** I can dispatch medications efficiently.

**Linked FR:** FR-12
**Priority:** S
**Acceptance:**
- Dashboard groups orders by status: NEW, DISPENSED, PICKED_UP, CANCELLED.
- One-click status transitions; cancellation requires a reason.
- Patient is notified at each transition (email).

---

## Sprint 5 — Payment Gateway, Admin, Cancel/Refund
*Nov 24 – Nov 30, 2026*

**Sprint goal:** Payments work end-to-end; admin manages the platform; cancellations have a tiered refund policy.

---

### US-5.1 Pay via Razorpay before confirming booking
> **As a** patient
> **I want** to pay for my appointment via Razorpay before it's confirmed
> **so that** my slot is held for me.

**Linked FR:** FR-13 **Linked NFR:** NFR-04
**Priority:** M
**Acceptance:**
- Razorpay checkout widget opens with the correct order ID and amount.
- Signature verification succeeds on return; failed verification marks the order FAILED and releases the slot.
- Duplicate webhooks for the same `payment_id` do not double-confirm.

### US-5.2 Email and WhatsApp payment receipt
> **As a** patient
> **I want** a PDF receipt by email and WhatsApp after successful payment
> **so that** I have a record for my records.

**Linked FR:** FR-21, FR-22 **Linked DR:** DR-17
**Priority:** M
**Acceptance:**
- Receipt arrives within 2 minutes of payment.
- Receipt includes payment ID, amount, appointment details, and PulseCare contact.
- WhatsApp delivery can be disabled via `WHATSAPP_ENABLED=false`.

### US-5.3 Cancel with tiered refund
> **As a** patient
> **I want** cancellation to refund 100 % if I cancel ≥ 24 h before, 50 % if 12–24 h before, 0 % if < 12 h
> **so that** the refund policy is fair to both sides.

**Linked FR:** FR-14
**Priority:** M
**Acceptance:**
- Cancel modal shows the refund tier before the user confirms.
- `RefundService` computes the tier server-side; client cannot game it.
- Refund amount persisted on the cancelled appointment record.

### US-5.4 Admin sees system KPIs
> **As an** admin
> **I want** a dashboard showing today's appointments, revenue, active doctors, and pending approvals
> **so that** I can oversee platform health at a glance.

**Linked FR:** FR-15
**Priority:** M
**Acceptance:**
- KPI tiles update on page load.
- Drill-down links to the underlying tables (e.g. clicking "Pending doctors: 5" opens the approval queue).

### US-5.5 Admin approves or rejects doctor sign-ups
> **As an** admin
> **I want** to approve or reject doctor registrations
> **so that** only verified doctors can see patients.

**Linked FR:** FR-15
**Priority:** M
**Acceptance:**
- Reject requires a reason sent to the doctor by email.
- Approved doctor's status transitions PENDING → ACTIVE and they can log in to see queue.

### US-5.6 Promo codes at checkout
> **As a** patient
> **I want** to apply a promo code (e.g. PULSE50 for 50 %, HEALTH1 for ₹1)
> **so that** I get a discount if I have a code.

**Linked FR:** FR-13
**Priority:** S
**Acceptance:**
- Coupon validation runs server-side; client sees only the discounted amount.
- Invalid or expired coupons show an inline error.

---

## Sprint 6 — AI Triage, Session Continuity, Patient Flows
*Dec 1 – Dec 3, 2026*

**Sprint goal:** Upgrade pre-visit triage from rule-based to LLM-powered. Fix the flows that break for patients mid-session.

---

### US-6.1 Gemini-written triage rationale
> **As a** patient
> **I want** the triage to produce a plain-language rationale and specific next actions written by an AI
> **so that** the advice feels tailored to my case rather than a generic template.

**Linked FR:** FR-05, FR-07 **Linked DR:** DR-15
**Priority:** M
**Acceptance:**
- When ai-service is reachable with a valid Gemini key, response includes `aiPowered=true`, confidence ∈ [0, 1], red flags, and recommended actions specific to the patient's complaint.
- When ai-service is unavailable, the response falls back to the rule engine with `aiPowered=false` and no user-visible error.

### US-6.2 Safety floor on AI output
> **As a** patient
> **I want** a safety guarantee that reported chest pain is never classified as ROUTINE, regardless of what the AI says
> **so that** I can trust the system never underestimates a red-flag symptom.

**Linked FR:** FR-07 **Linked DR:** DR-15
**Priority:** M
**Acceptance:**
- Any report of chest pain, shortness of breath, pain ≥ 8, or red-flag keywords in symptoms is classified at minimum as EMERGENCY.
- Rationale is prefixed with `[Safety upgrade from X to EMERGENCY — red flag detected in intake]`.
- Unit test asserts the behavior independently of the LLM.

### ~~US-6.3 Forgot-password email link~~ — DEFERRED
> **As a** patient
> **I want** to reset my password via an email link if I forget it
> **so that** I don't lose access to my medical history.

**Status:** Removed before submission. The backend endpoints, services, and
frontend pages were implemented and verified locally, but SMTP delivery via
Gmail could not be stabilised across the free-tier Render deployment in time
for the demo. Rather than ship a broken feature, we removed it cleanly and
documented it as a known gap. Password recovery falls back to admin intervention
for the demo release.

See `docs/known-gaps.md` for the restoration plan and the small amount of
work (re-add endpoints, wire SMTP credentials) needed to put it back.

### US-6.4 Reschedule appointment to a new slot
> **As a** patient
> **I want** to move an appointment to a different time on the same doctor without cancelling
> **so that** I don't go through the booking + payment flow again.

**Linked FR:** FR-17
**Priority:** S
**Acceptance:**
- Reschedule button appears on BOOKED / CONFIRMED appointments whose slot has not started.
- Old slot is freed atomically, new slot locked atomically.
- Status resets to BOOKED (doctor must re-confirm at the new time).
- `reschedule_count` increments; up to 3 reschedules allowed before cancellation is required.

### US-6.5 Doctor recommends follow-up
> **As a** doctor
> **I want** to recommend a follow-up visit from inside the prescription editor
> **so that** the patient knows to come back without me having to tell them separately.

**Linked FR:** FR-18
**Priority:** S
**Acceptance:**
- Prescription editor has a "Recommend a follow-up" section with number-of-days input (1-365) and optional notes.
- Saved on the prescription record and visible to the patient after signing.

### US-6.6 Patient books follow-up in one click
> **As a** patient
> **I want** a "Book follow-up" button on my prescription when my doctor recommended one
> **so that** I don't have to redo the triage questionnaire for the same complaint.

**Linked FR:** FR-18
**Priority:** S
**Acceptance:**
- Button opens a slot picker filtered to the same doctor.
- New appointment is linked to the original via `parent_appointment_id`.
- Urgency carries over; chief complaint is prefixed with "Follow-up — ".

### US-6.7 Patient care history timeline
> **As a** patient
> **I want** a single timeline showing every past consultation, prescription, and triage
> **so that** I can see my full history without clicking into each one individually.

**Linked FR:** FR-19
**Priority:** S
**Acceptance:**
- `/history` shows consolidated timeline with status chips, prescription counts, follow-up badges.
- KPI tiles at the top: total visits, completed, upcoming, unique doctors.

### US-6.8 Silent token refresh mid-flow
> **As a** patient
> **I want** access-token expiry to be handled silently in the background
> **so that** I'm not bounced to login mid-booking.

**Linked NFR:** NFR-05
**Priority:** M
**Acceptance:**
- Expired access token during an API call triggers `/auth/refresh` automatically; original request is replayed with the new token.
- Concurrent requests share one in-flight refresh promise (deduplication).
- Failed refresh wipes the session and sends the user to login.

### US-6.9 Pick up half-finished booking after relogin
> **As a** patient
> **I want** to return to my half-filled booking exactly where I left off
> **so that** session timeout during form-filling doesn't lose my work.

**Linked NFR:** NFR-05
**Priority:** S
**Acceptance:**
- Form state autosaved to localStorage per-user on every change.
- On return within 24 hours, state is restored silently (no "resume?" prompt).
- On successful booking, the draft is cleared.
- Payment details, OTP, and CVV are never persisted.

---

## Summary by sprint

| Sprint | Stories | Priority breakdown |
|---|---|---|
| 1. Foundation & Auth | 4 | 4 M · 0 S |
| 2. Doctors, Hospitals, Slots | 5 | 4 M · 1 S |
| 3. Triage, Appointments, Rx | 7 | 7 M |
| 4. Video + Pharmacy | 6 | 1 M · 5 S |
| 5. Payment, Admin, Refund | 6 | 5 M · 1 S |
| 6. AI Triage, Session UX | 9 | 4 M · 5 S |
| **Total** | **37** | **25 M · 12 S** |

All M (Must) stories delivered; S stories 10/12 delivered (2 deferred to post-course: FR-22 production-grade WhatsApp Meta API, FR-10 full E2E encryption).

---

## Backlog (deferred to post-course)

- **Self-service password reset by email (US-6.3)** — fully implemented locally
  but removed before submission because Gmail SMTP delivery wasn't reliable
  through the free-tier Render deployment. Can be re-added in a day once the
  ops side is sorted (SMTP credentials + APP_BASE_URL env var on Render).
- UI mobile-responsive pass across all 35 components
- Real-time push notifications instead of polling
- Multi-language UI (Hindi, Gujarati)
- SMS OTP as a second-factor on login
- Email-verification-on-signup (anti-spam measure)
- Prescription digital signature with the doctor's actual digital signing certificate
- Doctor availability block / leave calendar
- Admin review moderation (flag/hide inappropriate reviews)
