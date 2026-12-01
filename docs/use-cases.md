# Use Cases — PulseCare

**Project:** Smart Healthcare Appointment and Triage System
**Course:** IT314 Software Engineering · Autumn 2026–27
**Group:** 6

Each use case follows the **fully-dressed format** (Cockburn) with: ID, name, actors, stakeholders, preconditions, trigger, main success scenario, extensions / alternate flows, post-conditions, and linked FRs.

---

## Actor catalogue

| Actor | Description |
|---|---|
| **Patient** | End user who books appointments and receives care |
| **Doctor** | Medical practitioner reviewing patients and issuing prescriptions |
| **Admin** | Platform operator overseeing doctor approvals and KPIs |
| **Pharmacist** | Platform operator dispensing prescriptions |
| **Razorpay** | External payment gateway |
| **Gemini (Google AI Studio)** | External LLM service for advisory output |
| **Daily.co + Deepgram** | External telehealth + transcription services |
| **SMTP / WhatsApp / Cloudinary** | External notification and storage services |

---

## Use case catalogue (full list)

| ID | Name | Primary actor | Priority |
|---|---|---|---|
| UC-01 | Patient registers and signs in | Patient | M |
| UC-02 | Patient searches for a doctor | Patient | M |
| UC-03 | Patient completes pre-visit triage | Patient | M |
| UC-04 | Patient books and pays for an appointment | Patient | M |
| UC-05 | Patient and doctor conduct a video consultation | Patient, Doctor | S |
| UC-06 | Doctor issues a prescription | Doctor | M |
| UC-07 | Patient cancels and receives a tiered refund | Patient | M |
| UC-08 | Admin approves a doctor sign-up | Admin | M |

Below, the fully-dressed descriptions.

---

## UC-01 · Patient registers and signs in

| Field | Value |
|---|---|
| **ID** | UC-01 |
| **Primary actor** | Patient |
| **Stakeholders and interests** | Patient — wants an account with minimum friction. PulseCare — wants only genuine patients to register. |
| **Preconditions** | The patient has internet access and is on the landing page. |
| **Trigger** | Patient clicks "Sign up" from the landing page. |
| **Linked FRs / NFRs** | FR-01, NFR-01 |

### Main success scenario
1. Patient clicks **Sign up** on the landing page.
2. System displays the registration form with fields: full name, email, phone (optional), password, role (defaulting to PATIENT).
3. Patient fills the form and submits.
4. System validates inputs: email format, password ≥ 8 characters, phone format if provided.
5. System checks that the email is not already registered.
6. System creates a new `user` record with BCrypt-hashed password, role=PATIENT, enabled=true.
7. System issues an access token (JWT, 15-min TTL) and a refresh token (opaque, 7-day TTL).
8. System saves the refresh-token hash in `refresh_tokens`.
9. System returns the tokens and user summary to the browser.
10. Browser stores tokens in `localStorage` and redirects the patient to the landing page in a signed-in state.

### Extensions
- **4a. Validation fails** — System returns 400 with per-field errors; form re-renders with messages. Flow returns to step 2.
- **5a. Email already registered** — System returns 409 Conflict. Patient is shown "An account with that email already exists. Try signing in instead." Flow ends.
- **9a. Network failure during token issue** — Client shows "Something went wrong — please try again." Flow ends without creating a session, but the user record IS created (step 6), so the patient can sign in normally next.

### Post-conditions
On success: a new signed-in session exists for the patient. The user row and refresh-token row are committed in the DB.

---

## UC-02 · Patient searches for a doctor

| Field | Value |
|---|---|
| **ID** | UC-02 |
| **Primary actor** | Patient |
| **Stakeholders and interests** | Patient — wants to find a relevant specialist quickly. PulseCare — wants to surface ACTIVE doctors who match the patient's need. |
| **Preconditions** | Patient is on the landing page or `/doctors` route. |
| **Trigger** | Patient types a specialty into the search bar or clicks a specialty tile. |
| **Linked FRs / NFRs** | FR-03 |

### Main success scenario
1. Patient types "Cardiology" into the specialty search input.
2. System sends `GET /api/v1/doctors?specialty=Cardiology`.
3. Backend queries `doctor` table joined with `hospital` for status=ACTIVE and specialty LIKE %Cardiology%.
4. Backend returns a list of matching doctors with name, specialty, hospital, rating, review count, avatar URL, and next-N open slots.
5. Frontend renders each doctor as a card with a "View profile" + "Book" button.
6. Patient scrolls through the list.

### Extensions
- **1a. Patient also picks a hospital filter** — Query includes `hospitalId=X`; only doctors at that hospital returned.
- **4a. No matching doctors** — System returns `[]`. Frontend shows "No doctors found for this specialty in your filter. Try another specialty or hospital."
- **6a. Patient clicks a doctor card** — Flow continues into UC-03 (if they want to triage first) or UC-04 (if they shortcut to booking).

### Post-conditions
Patient has seen a list of candidate doctors. No DB write.

---

## UC-03 · Patient completes pre-visit triage

| Field | Value |
|---|---|
| **ID** | UC-03 |
| **Primary actor** | Patient |
| **Supporting actor** | Gemini (Google AI Studio) |
| **Stakeholders and interests** | Patient — wants a reliable urgency assessment. Doctor — wants structured intake data in the queue. PulseCare — wants a deterministic safety floor so a chest-pain report is never mis-classified as routine. |
| **Preconditions** | Patient is signed in and on the `/book` page. |
| **Trigger** | Patient clicks "Start triage". |
| **Linked FRs / NFRs / DRs** | FR-05, FR-06, FR-07, DR-15 |

### Main success scenario
1. System displays triage question 1 of 6: "What's bothering you?" (chief complaint text).
2. Patient types a sentence and clicks Next.
3. System advances to question 2: symptoms selection, then 3: duration, 4: pain level (0-10), 5: fever / chest pain / shortness-of-breath checkboxes, 6: review.
4. Patient reviews and clicks **Get recommendation**.
5. Frontend POSTs `/api/v1/triage/assess` with the structured intake.
6. Backend's `TriageService` calls `ai-service` at `POST /triage-assess`.
7. `ai-service` invokes Gemini with a structured prompt; Gemini returns JSON with urgency, rationale, suggested specialty, red flags, recommended actions, confidence.
8. `TriageService` applies the **safety floor**: computes deterministic minimum urgency from raw intake (chest pain, SOB, pain ≥ 8, red-flag keywords → EMERGENCY).
9. `TriageService` sets final urgency = max(AI urgency, safety floor). If upgrade happened, rationale is prefixed `[Safety upgrade from X to Y]`.
10. `TriageService` persists a `triage_assessment` row with `ai_powered=true`, confidence, final urgency, specialty, red flags, actions.
11. Backend returns the full assessment to the frontend.
12. Frontend renders the result card with urgency badge, "AI assessed · N% confidence" pill, rationale, signals, recommended actions, and DR-15 disclaimer.

### Extensions
- **7a. Gemini call fails or returns invalid JSON** — `ai-service` falls back to its deterministic classifier and returns `ai_powered=false`. Flow continues from step 8.
- **8a. Safety floor equals AI urgency** — No upgrade; rationale is used as-is.
- **8b. Safety floor > AI urgency** — Urgency is upgraded; the `[Safety upgrade from …]` prefix is applied.
- **7b. `ai-service` unreachable entirely** — Backend logs `AI triage fallback invoked`, uses its own rule engine, stores `ai_powered=false`. Patient still sees a complete assessment.

### Post-conditions
A new `triage_assessment` row exists. The patient can proceed to UC-04 with the assessment ID attached, or go back and re-triage.

---

## UC-04 · Patient books and pays for an appointment

| Field | Value |
|---|---|
| **ID** | UC-04 |
| **Primary actor** | Patient |
| **Supporting actors** | Razorpay, SMTP, WhatsApp (optional), the doctor's slot row |
| **Stakeholders and interests** | Patient — wants a confirmed slot with a payment receipt. Doctor — wants the patient to actually turn up. PulseCare — wants only verified payments to confirm bookings; must prevent double-booking. |
| **Preconditions** | Patient is signed in, has a valid `assessmentId` from UC-03 (or has provided a shortcut intake), and has selected a doctor. |
| **Trigger** | Patient picks a slot and clicks "Proceed to payment". |
| **Linked FRs / NFRs** | FR-04, FR-13, FR-21, NFR-03, NFR-04 |

### Main success scenario
1. Patient picks a doctor and selects an open slot.
2. Frontend places a 10-minute Redis soft hold on the slot (`POST /api/v1/slots/{slotId}/hold`).
3. Patient (optionally) applies a promo code; system validates and returns discounted amount.
4. Frontend requests a Razorpay payment order: `POST /api/v1/payments/orders` with amount in paise.
5. Backend creates a `payment_order` row and calls Razorpay API; returns order ID.
6. Frontend opens Razorpay checkout widget with the order ID.
7. Patient completes payment in the widget.
8. Razorpay returns `payment_id`, `order_id`, `signature`.
9. Frontend POSTs these to `/api/v1/payments/verify`.
10. Backend verifies the HMAC-SHA256 signature against the shared secret.
11. Backend marks `payment_order.status = PAID`.
12. Backend transactions-and-locks: SELECT `doctor_slot` FOR UPDATE, verify `booked=false`, set `booked=true`, create `appointment` with status BOOKED linked to patient, doctor, slot, assessment, consultation type.
13. Backend releases the Redis soft hold.
14. Backend writes a `payment_outbox` row for the receipt email + WhatsApp.
15. Backend returns the appointment to the frontend.
16. Frontend shows the "Appointment confirmed" page.
17. Asynchronously, the outbox publisher reads the row and sends the email + WhatsApp receipt with a PDF attachment.

### Extensions
- **2a. Slot already on hold by another patient** — Backend returns 409 with hold's remaining seconds. Frontend shows "Someone else is booking this slot — try another." Flow returns to step 1.
- **10a. Signature verification fails** — Backend marks the payment FAILED, releases the hold, returns 400. Frontend shows payment failed. Flow ends; slot remains available.
- **12a. Slot got booked by another transaction between hold and confirm** — Pessimistic lock loses the race; backend returns 409 Conflict. Refund triggered automatically.
- **17a. Email send fails (Gmail throttled)** — Logged, outbox row marked RETRY, no user-facing error. Retried for up to 3 attempts.

### Post-conditions
On success: a new `appointment` in status BOOKED; `doctor_slot.booked=true`; `payment_order.status=PAID`; receipt is queued for async delivery. On signature failure: nothing committed.

---

## UC-05 · Patient and doctor conduct a video consultation

| Field | Value |
|---|---|
| **ID** | UC-05 |
| **Primary actors** | Patient, Doctor |
| **Supporting actors** | Daily.co (WebRTC), Deepgram (transcription), ai-service / Gemini (summary) |
| **Stakeholders and interests** | Patient — wants a smooth telehealth session with clear audio and consent. Doctor — wants a summary and transcript without manual note-taking. |
| **Preconditions** | Appointment is in CONFIRMED status; current time is within the join window (15 min before to 45 min after slot time); both parties have a working camera/microphone. |
| **Trigger** | Patient or doctor clicks "Join video consultation". |
| **Linked FRs / DRs** | FR-10, FR-11, DR-09, DR-15 |

### Main success scenario
1. Patient clicks **Join video consultation**.
2. System displays the consent + safety disclaimer; patient clicks **I agree**.
3. System requests a Daily.co room token and renders the video grid.
4. Doctor joins on their side; session status transitions to IN_PROGRESS.
5. Both parties grant camera + microphone permissions.
6. Live Deepgram transcription appears in a sidebar panel.
7. Doctor types private notes in the notes panel.
8. Doctor clicks **End consultation** when done.
9. Backend marks session as ENDED.
10. Backend calls `ai-service` at `POST /summarize-consultation` with transcript + doctor notes + patient details.
11. `ai-service` runs the LangGraph 5-node pipeline (communication summary → observations → advice → prescribed actions → follow-up).
12. Backend stores the structured summary in `consultation_sessions` with `ai_powered=true`.
13. Both parties see the summary modal with each section rendered.

### Extensions
- **2a. Patient declines consent** — System aborts, session status stays SCHEDULED. Patient sees "Consultation cannot proceed without consent."
- **5a. Microphone permission denied** — System shows "Your microphone is blocked. Please allow it in browser settings to be heard." Flow stays at step 5 until unblocked.
- **8a. One party leaves mid-call** — Remaining party sees a "disconnected" state; they can wait up to 60 seconds for reconnection or end the session themselves.
- **10a. ai-service unreachable** — Backend uses a template fallback summary; `ai_powered=false` is stored.

### Post-conditions
Session row has status ENDED, summary saved, transcript persisted. Doctor can now proceed to UC-06 (issue prescription).

---

## UC-06 · Doctor issues a prescription

| Field | Value |
|---|---|
| **ID** | UC-06 |
| **Primary actor** | Doctor |
| **Stakeholders and interests** | Doctor — wants to issue a clinically-sound prescription without typing boilerplate. Patient — wants a clear, signed PDF they can take to a pharmacy. PulseCare — must ensure DR-03 immutability. |
| **Preconditions** | Doctor is signed in; a COMPLETED consultation exists for the patient; no active DRAFT or SIGNED prescription is already linked to that appointment. |
| **Trigger** | Doctor clicks "Write prescription" from the appointment detail or summary modal. |
| **Linked FRs / DRs** | FR-16, DR-03 |

### Main success scenario
1. Doctor clicks **Write prescription**.
2. Prescription editor opens with an empty medications table.
3. Doctor adds medications one by one: drug name, dose, frequency, duration, meal timing, extra instructions. Each row is validated client-side.
4. Doctor optionally fills: clinical notes, follow-up after N days, follow-up notes.
5. Doctor clicks **Save draft** at any point; prescription stored as DRAFT (invisible to patient).
6. Doctor clicks **Sign** when ready.
7. Backend validates: at least one medication; all required fields present.
8. Backend transitions prescription to SIGNED; `signed_at = now()`; sets `ai_powered=false` (signatures are clinician-authored).
9. Patient can now see the prescription and download the PDF.

### Extensions
- **7a. Prescription empty** — Backend rejects sign with "Cannot sign an empty prescription". Flow returns to step 3.
- **7b. Doctor realizes a mistake AFTER signing** — Doctor cannot edit. Doctor clicks **Void**, enters a reason; backend creates a new VOIDED row linked to the original via `void_of`. A fresh DRAFT form is now available for a corrected prescription. Flow returns to step 3.
- **9a. Patient orders through pharmacy** — Pharmacy use case triggered; `pharmacy_order` created.

### Post-conditions
A SIGNED prescription exists. The patient sees it on `/prescriptions`. The original row is immutable from this point.

---

## UC-07 · Patient cancels and receives a tiered refund

| Field | Value |
|---|---|
| **ID** | UC-07 |
| **Primary actor** | Patient |
| **Supporting actor** | Razorpay (refund API) |
| **Stakeholders and interests** | Patient — wants cancellation to be easy but fair. PulseCare — must enforce the tiered refund policy. |
| **Preconditions** | Appointment is in BOOKED or CONFIRMED status; slot has not started. |
| **Trigger** | Patient clicks "Cancel" on the appointment detail. |
| **Linked FRs** | FR-14 |

### Main success scenario
1. Patient clicks **Cancel** on an appointment.
2. System shows the cancellation modal with the refund tier calculated from `hours_remaining`: ≥ 24 h → 100 %, 12-24 h → 50 %, < 12 h → 0 %.
3. Patient optionally enters a cancellation reason.
4. Patient clicks **Confirm cancellation**.
5. Backend `RefundService` transitions the appointment to CANCELLED; frees the slot (`doctor_slot.booked=false`).
6. Backend records the refund tier and amount on the appointment row.
7. If refund amount > 0, backend calls Razorpay's refund API with the original payment ID.
8. Backend returns the cancellation result to the frontend.
9. Frontend shows "Appointment cancelled. Refund of ₹X processed (Y% refund under tier Z)."

### Extensions
- **1a. Appointment already past** — Button is hidden; attempt via direct API call returns 400.
- **5a. Slot release race** — Another patient tried to book the same slot between steps 4 and 5; the slot is freed anyway; the other patient's hold expires naturally.
- **7a. Razorpay refund fails** — Backend marks refund as PENDING_RETRY; retries up to 3 times; manual admin intervention may be required for persistent failures.

### Post-conditions
Appointment is CANCELLED. Slot is released. Refund is processed (or queued for retry).

---

## UC-08 · Admin approves a doctor sign-up

| Field | Value |
|---|---|
| **ID** | UC-08 |
| **Primary actor** | Admin |
| **Stakeholders and interests** | Admin — must ensure only verified doctors see patients. Doctor — wants quick approval to start practicing. Patient — must be protected from unverified practitioners. |
| **Preconditions** | A doctor has registered via UC-01 with `role=DOCTOR`; their `doctor` row has `status=PENDING`. |
| **Trigger** | Admin visits `/admin/doctors`. |
| **Linked FRs** | FR-15, FR-01 |

### Main success scenario
1. Admin opens the admin doctors page.
2. System shows the PENDING queue with each doctor's name, specialty, registration number, submission timestamp, and uploaded documents.
3. Admin clicks a doctor's row to see the full application.
4. Admin verifies the medical registration number against an external registry (manual step, out of system scope).
5. Admin clicks **Approve**.
6. Backend transitions doctor's status PENDING → ACTIVE.
7. System sends an "Your PulseCare account is active" email to the doctor.
8. Doctor can now log in and see their queue.

### Extensions
- **5a. Admin clicks Reject instead** — Admin must enter a reason. Backend transitions status to REJECTED and emails the doctor the reason. Doctor cannot log in and must re-apply.
- **5b. Admin needs more info** — Admin leaves a note on the application; email sent to doctor requesting additional documentation. Doctor remains PENDING.

### Post-conditions
Doctor status is one of {ACTIVE, REJECTED, PENDING-with-note}. Doctor has received an email about the decision.

---

## Use-case traceability matrix

| Use case | Primary FR | Secondary FRs | NFRs | DRs |
|---|---|---|---|---|
| UC-01 | FR-01 | FR-02 | NFR-01 | — |
| UC-02 | FR-03 | — | NFR-06 | — |
| UC-03 | FR-05 | FR-06, FR-07 | NFR-09 | DR-15 |
| UC-04 | FR-04 | FR-13, FR-21, FR-22 | NFR-03, NFR-04, NFR-06 | DR-17 |
| UC-05 | FR-10 | FR-11 | NFR-08 | DR-09, DR-15 |
| UC-06 | FR-16 | — | — | DR-03 |
| UC-07 | FR-14 | FR-21 | — | — |
| UC-08 | FR-15 | FR-01, FR-21 | NFR-02 | — |

Every M-priority FR is covered by at least one use case.

---

## Diagram reference

Full use-case diagram (actor-to-use-case relationships) is drawn in `docs/diagrams/use-case-diagram.png`.
