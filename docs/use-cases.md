# Use Cases — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

Each use case follows the **fully-dressed format** (Cockburn) with ID, actors, stakeholders, preconditions, trigger, main success scenario, extensions, post-conditions, and linked requirements.

---

## Actor Catalogue

| Actor | Description |
|---|---|
| **Patient** | End user who completes triage, books appointments, attends video calls, manages health records, and orders medicines |
| **Doctor** | Verified (`APPROVED`) clinician managing schedules/leaves, live waiting queues, consultations, and prescriptions |
| **Admin** | Platform operator overseeing doctor verification (`PENDING -> APPROVED/REJECTED/SUSPENDED`), KPIs, analytics, and CSV exports |
| **Pharmacist** | Dispensary staff fulfilling prescription-linked orders (`NEW -> DISPENSED -> PICKED_UP`) |
| **Razorpay** | External payment & refund gateway (with test/simulation fallback) |
| **AI Service / LLM (Gemini · OpenRouter)** | FastAPI + LangGraph microservice (`apps/ai-service`) and RAG Chatbot (`apps/chatbot`) |
| **WebRTC + Browser Speech API** | Direct P2P browser media (`RTCPeerConnection` + Google STUN/TURN) + `SpeechRecognition` live captions |
| **SMTP / WhatsApp / Cloudinary** | External email, WhatsApp (`Meta v21 / Twilio`), and object-storage providers (with local/log fallbacks) |

---

## Use Case Catalogue (`UC-01` – `UC-12`)

| ID | Name | Primary Actor | Priority |
|---|---|---|---|
| **UC-01** | Patient / Doctor registers, signs in & resets password | Patient, Doctor | M |
| **UC-02** | Patient searches for doctors & hospitals | Patient | M |
| **UC-03** | Patient completes pre-visit AI triage | Patient | M |
| **UC-04** | Patient holds slot, pays via Razorpay & books appointment | Patient | M |
| **UC-05** | Patient & Doctor conduct WebRTC video consultation + AI summary | Patient, Doctor | S |
| **UC-06** | Doctor creates, signs & voids prescriptions | Doctor | M |
| **UC-07** | Patient cancels & receives 4-tier refund | Patient | M |
| **UC-08** | Admin verifies doctors & reviews platform analytics | Admin | M |
| **UC-09** | Patient manages medical records vault & GDPR compliance export | Patient | S |
| **UC-10** | Patient checks in to live waiting room & accepts early invitation | Patient, Doctor | S |
| **UC-11** | Patient orders from Pharmacy Store & Pharmacist fulfills Rx orders | Patient, Pharmacist | S |
| **UC-12** | User consults PulseCare RAG AI Chatbot | Patient / Guest | C |

---

## UC-01 · Patient / Doctor registers, signs in & resets password

| Field | Value |
|---|---|
| **ID** | UC-01 |
| **Primary Actor** | Patient / Doctor |
| **Stakeholders** | Patient wants quick onboarding; Doctor requires license capture (`PENDING`); PulseCare enforces strong credentials & JWT security |
| **Preconditions** | User is on `/login`, `/signup`, or `/auth/forgot-password` |
| **Trigger** | User submits login, registration, or password reset form |
| **Linked FRs / NFRs** | FR-01, FR-20, NFR-01 |

### Main Success Scenario
1. User enters full name, email, optional phone (`7–15` digits), strong password (`>=8` chars, upper, lower, digit, symbol via `PasswordStrengthMeter`), and selects `PATIENT` or `DOCTOR`.
2. If `DOCTOR`, user supplies specialty, hospital (`HospitalAutocomplete`), and medical registration number.
3. Frontend sends `POST /api/auth/register`; `AuthService` checks email uniqueness (`409` if duplicate), blocks `ADMIN`, hashes password with BCrypt, and inserts `users` (plus `doctors` in `PENDING` status if doctor).
4. Backend issues `15-min` JWT `accessToken` + `7-day` opaque `refreshToken` (stored as SHA-256 hash in `refresh_tokens`).
5. Frontend persists session in `localStorage` and routes to role portal (`/patient` or `/doctor/profile`).

### Extensions
- **1a. Forgot Password (`FR-20`):** User clicks `"Forgot password?"` → `/auth/forgot-password` → chooses **6-digit OTP verification** (`POST /api/auth/password-reset/otp-request` → `/verify-otp` → `/confirm-otp`, `10-min` OTP TTL) or **Instant Reset** (`/instant` when enabled), or uses the `60-min` email link flow (`/request` → `/auth/reset-password?token=...` → `/confirm`); all password resets revoke active refresh tokens. *(Email/OTP sending requires SMTP credentials; otherwise OTP/links log on server.)*
- **3a. Weak password / invalid phone / duplicate email / rate limit:** Returns `400`, `409`, or `429 Too Many Requests` (`Retry-After`) on excessive failed logins or reset requests (`AuthRateLimitService`).
- **4a. Access token expires mid-session:** `api.ts` performs single-flight `POST /api/auth/refresh` and replays failed requests silently.

---

## UC-02 · Patient searches for doctors & hospitals

| Field | Value |
|---|---|
| **ID** | UC-02 |
| **Primary Actor** | Patient (or Guest on `/doctors` & `/`) |
| **Preconditions** | User visits `/`, `/doctors`, or `/hospitals` |
| **Trigger** | User filters by specialty, city/state, or hospital name |
| **Linked FRs / NFRs / DRs** | FR-03, NFR-06, DR-07 |

### Main Success Scenario
1. On `/` or `/hospitals`, user searches PMJAY hospital directory (`GET /api/v1/hospitals/public/search` or `/api/v1/hospitals`).
2. On `/doctors`, user selects a specialty tile or hospital filter (`GET /api/v1/doctors`).
3. Backend returns `APPROVED` doctors with hospital, consultation fee, rating, review count, and open slot count.
4. User opens doctor slide-over profile drawer and clicks **Book Appointment** → `/book?doctorId=...&specialty=...`.

### Extensions
- **3a. Unaffiliated hospital or zero matching doctors:** UI clearly shows empty-state filter reset prompt.

---

## UC-03 · Patient completes pre-visit AI triage

| Field | Value |
|---|---|
| **ID** | UC-03 |
| **Primary Actor** | Patient |
| **Supporting Actor** | FastAPI `ai-service` (Gemini / OpenRouter) |
| **Preconditions** | Patient is signed in and opens `/book` (or selects a region on `BodyMapHero`) |
| **Trigger** | Patient completes 6-step symptom intake |
| **Linked FRs / NFRs / DRs** | FR-05, FR-06, FR-07, NFR-09, DR-15, DR-16 |

### Main Success Scenario
1. Patient steps through 6 single-question screens (`chiefComplaint`, `symptoms`, `durationDays`, `painLevel` 0–10, `fever`/`chestPain`/`shortnessOfBreath`, review + optional file attachments `<=10 MB`).
2. Draft progress autosaves per user (`24h` TTL) via `bookingDraft.ts`.
3. Frontend calls `POST /api/v1/triage/assess`; `TriageService` queries `ai-service /triage-assess`.
4. `TriageService.computeSafetyFloor()` checks raw intake (`chestPain`, `shortnessOfBreath`, `painLevel >= 8`, red-flag keywords → `EMERGENCY`; `fever`, `painLevel >= 5`, `durationDays >= 3` → `URGENT`).
5. `finalUrgency = max(aiUrgency, safetyFloor)`; if upgraded, rationale receives `[Safety upgrade from X to Y ...]` prefix.
6. Backend saves `triage_assessments` and returns urgency, specialty, rationale, red flags, recommended actions, and confidence.
7. Frontend renders urgency badge, `"Call 108 / 112"` banner if `EMERGENCY`, and `DR-15` advisory disclaimer.

### Extensions
- **3a. `ai-service` or LLM unreachable:** `TriageService` runs deterministic `classifyWithRules()` + `suggestSpecialty()` (`aiPowered=false`, `confidence=0.70`) and still enforces the safety floor.

---

## UC-04 · Patient holds slot, pays via Razorpay & books appointment

| Field | Value |
|---|---|
| **ID** | UC-04 |
| **Primary Actor** | Patient |
| **Supporting Actors** | Razorpay, Redis 7, SMTP / WhatsApp |
| **Preconditions** | Patient has `assessmentId` (or shortcut intake) and selects an open doctor slot |
| **Trigger** | Patient selects slot and proceeds to payment |
| **Linked FRs / NFRs / DRs** | FR-04, FR-13, FR-21, FR-22, NFR-03, NFR-04, DR-17 |

### Main Success Scenario
1. Frontend acquires a `600s` Redis soft hold (`POST /api/v1/slots/{slotId}/hold`).
2. Patient chooses `VIDEO` or `IN_PERSON`, optionally applies promo code (`PULSE50`, `HEALTH1`, etc.), and initiates `POST /api/v1/payments/create-order`.
3. Patient completes Razorpay widget (or test-mode checkout), posting signature to `POST /api/v1/payments/verify`.
4. `PaymentService` verifies HMAC-SHA256 & replay check, sets `PaymentOrder.status = PAID`, and inserts a `payment_outbox` row.
5. Frontend calls `POST /api/v1/appointments`; `AppointmentService.book()` validates paid order, acquires `PESSIMISTIC_WRITE` locks on `DoctorSlot` and 1-hour `AppointmentWindow` (`bookedCount < capacity`), creates `Appointment` (`BOOKED`), releases Redis hold, and clears booking draft.
6. `OutboxPublisherService` dispatches PDF receipt via Kafka or direct email + WhatsApp fallback and logs `notification_audit_logs`.
7. `AppointmentConfirmedView` shows booking pass, `.ics`/Google Calendar links, PDF receipt, and live delivery audit tracker.

### Extensions
- **1a / 5a. Slot held or window capacity full:** Backend returns `409 Conflict`; patient picks another slot.
- **4a. Signature invalid or `paymentId` replay:** `PaymentService` persists `FAILED` status and rejects `400`.

---

## UC-05 · Patient & Doctor conduct WebRTC video consultation + AI summary

| Field | Value |
|---|---|
| **ID** | UC-05 |
| **Primary Actors** | Patient, Doctor |
| **Supporting Actors** | Browser WebRTC (`RTCPeerConnection`), Browser Web Speech API, FastAPI `ai-service` (5-node LangGraph) |
| **Preconditions** | `VIDEO` appointment exists; current time is within `-15 min` to `+45 min` of `slotAt` |
| **Trigger** | Participant opens `/consultation/:appointmentId` |
| **Linked FRs / DRs** | FR-10, FR-11, DR-09, DR-15 |

### Main Success Scenario
1. Participants enter room; doctor confirms/starts (`POST /api/v1/consultations/appointments/{id}/start`), transitioning session to `IN_PROGRESS`. *(Note: blocking pre-join `DR-09` consent modal is currently missing in `VideoConsultationRoom.tsx` — tracked in [known-gaps.md](known-gaps.md).)*
2. Browser initializes `getUserMedia` (or animated canvas + silent audio fallback if hardware blocked) and negotiates P2P WebRTC over `/signals` (`800ms` polling backed by Redis ZSet / local fallback).
3. Live captions run via browser `SpeechRecognition` / `webkitSpeechRecognition` and manual entry (`TRANSCRIPT_CHUNK`); doctor records clinical observations, vitals, and advice.
4. Doctor clicks **End Consultation** → `POST /api/v1/consultations/appointments/{id}/end`.
5. Backend invokes `ai-service /summarize-consultation` (5-node LangGraph: clean → condense/map-reduce → synthesize → clinician-precedence guardrails).
6. Backend saves `ConsultationSession` (`COMPLETED`), transitions appointment to `COMPLETED`, and displays the 5-section summary.

### Extensions
- **5a. `ai-service` unreachable:** `ConsultationService` generates deterministic summary preserving clinician fields (`ai_powered=false`).

---

## UC-06 · Doctor creates, signs & voids prescriptions

| Field | Value |
|---|---|
| **ID** | UC-06 |
| **Primary Actor** | Doctor |
| **Preconditions** | Doctor owns the appointment; no active `DRAFT` or unvoided `SIGNED` prescription exists on it |
| **Trigger** | Doctor opens `PrescriptionEditor` |
| **Linked FRs / DRs** | FR-16, FR-18, DR-03 |

### Main Success Scenario
1. Doctor adds medications (drug, dose, frequency, duration, multi-select meal timings), clinical notes, and optional `followUpAfterDays` (`1–365`).
2. Doctor saves `DRAFT` (`POST /api/v1/prescriptions`, invisible to patient) and edits (`PUT /api/v1/prescriptions/{id}`).
3. Doctor clicks **Sign & Issue** (`POST /api/v1/prescriptions/{id}/sign`); backend verifies `>=1` medication, sets `SIGNED` + `signedAt`, locking the row permanently (`DR-03`).
4. Patient views Rx on `/prescriptions`, downloads OpenPDF (`GET /api/v1/prescriptions/{id}/pdf`), or clicks **Book Follow-up** (`FR-18`).

### Extensions
- **3a. Empty prescription:** Rejected with `400 BusinessRuleException`.
- **3b. Correction needed after signing:** Doctor clicks **Void** with mandatory reason (`POST /api/v1/prescriptions/{id}/void`); backend creates a NEW `VOIDED` row linked via `void_of`, preserving original `SIGNED` row and permitting a new `DRAFT`.

---

## UC-07 · Patient cancels & receives 4-tier refund

| Field | Value |
|---|---|
| **ID** | UC-07 |
| **Primary Actor** | Patient |
| **Supporting Actor** | Razorpay Refund API |
| **Preconditions** | Appointment is `BOOKED` or `CONFIRMED` (not completed/cancelled/expired/no-show) |
| **Trigger** | Patient clicks **Cancel** in `/appointments` or `/appointments/:id` |
| **Linked FRs** | FR-14 |

### Main Success Scenario
1. `CancelRefundModal` fetches `GET /api/v1/payments/appointments/{id}/refund-preview` showing server-computed tier:
   - `>= 24h` → `100%` (`FULL_100`)
   - `12–24h` → `50%` (`PARTIAL_50`)
   - `6–12h` → `25%` (`PARTIAL_25`)
   - `< 6h` → `0%` (`NO_REFUND_0`)
   - `₹0` booking → `FREE_CONSULTATION` (`0%`)
2. Patient enters optional reason and confirms (`POST /api/v1/payments/appointments/{id}/cancel-and-refund`).
3. `RefundService` cancels appointment, releases `DoctorSlot` (`booked=false`) & window seat, executes live/simulated Razorpay refund, updates `PaymentOrder`, and persists `PaymentRefund` + `NotificationAuditLog`.

---

## UC-08 · Admin verifies doctors & reviews platform analytics

| Field | Value |
|---|---|
| **ID** | UC-08 |
| **Primary Actor** | Admin |
| **Preconditions** | Admin signed in on `/admin` or `/admin/doctors` |
| **Trigger** | Admin inspects `PENDING` doctor queue or Analytics tab |
| **Linked FRs / NFRs** | FR-15, NFR-02 |

### Main Success Scenario
1. Admin reviews KPI counters (`GET /api/v1/admin/overview`), monthly revenue & cancellation charts (`GET /api/v1/admin/analytics`), and doctor roster (`GET /api/v1/admin/doctors`).
2. Admin inspects a `PENDING` doctor's registration number and specialty, then clicks **Approve** (`POST /api/v1/admin/doctors/{id}/approve`).
3. Doctor status transitions `PENDING -> APPROVED`, unlocking `/doctor` and `/doctor/profile` schedule setup.
4. Admin optionally downloads Appointments or Transactions streaming CSV (`GET /api/v1/admin/exports/*.csv`).

### Extensions
- **2a. Reject / Suspend & Re-apply:** Admin supplies mandatory reason; status becomes `REJECTED` or `SUSPENDED` (both rejected and suspended doctors can edit their profile & `POST /api/v1/doctors/me/resubmit` to re-apply as `PENDING` with admin `SYSTEM` notifications; admins can also directly `reinstate`).

---

## UC-09 · Patient manages medical records vault & GDPR compliance export

| Field | Value |
|---|---|
| **ID** | UC-09 |
| **Primary Actor** | Patient |
| **Linked FRs** | FR-02, FR-06, FR-19 |

1. Patient opens `/patient/records`, uploads JPEG/PNG/PDF up to `10 MB` tagged `BLOOD_REPORT`, `MRI`, `XRAY`, `PRESCRIPTION`, or `OTHER` (`POST /api/v1/files/upload`), previews via `MedicalDocumentPreviewModal`, or deletes owned records.
2. On `/history`, patient reviews unified timeline across visits, triages, and prescriptions.
3. On `/profile`, patient downloads full JSON data export (`GET /api/v1/compliance/export`) or permanently soft-deletes account (`DELETE /api/v1/compliance/account` after typing `"DELETE"`).

---

## UC-10 · Patient checks in to live waiting room & accepts early invitation

| Field | Value |
|---|---|
| **ID** | UC-10 |
| **Primary Actors** | Patient, Doctor |
| **Linked FRs** | FR-09, FR-21 |

1. Within `checkInOpenMinutesBeforeWindow` (`15m`), patient clicks **Check In** (`POST /api/v1/appointments/{id}/check-in`), transitioning `queueStatus -> WAITING` and recording `QueueAuditEvent`.
2. Optionally, doctor invites an eligible patient early (`POST /api/v1/early-invitations`), sending `EARLY_CONSULTATION_INVITATION`; patient accepts (`POST /api/v1/early-invitations/{id}/accept`) to enter `WAITING`.
3. Doctor runs AI Queue Advisor (`POST /ai/queue-advisor`) and clicks **Claim** (`POST /api/v1/appointments/{id}/claim`), setting `DOCTOR_READY` (`10m` join deadline) and firing a `CALL_INVITATION` notification (8s poll + chime).

---

## UC-11 · Patient orders from Pharmacy Store & Pharmacist fulfills Rx orders

| Field | Value |
|---|---|
| **ID** | UC-11 |
| **Primary Actors** | Patient, Pharmacist |
| **Linked FRs** | FR-12 |

1. **E-Commerce Store Flow:** Patient browses `/store` (`OTC`/`RX` catalog), manages `/cart`, selects delivery address & signed prescription on `/checkout` (`POST /api/v1/pharmacy/checkout/create-order` → `/verify`), deducts stock atomically, and downloads PDF tax invoice on `/orders/pharmacy`.
2. **Legacy Prescription Fulfillment Flow:** Patient submits Rx order (`POST /api/v1/me/orders`); Pharmacist logs into `/pharmacy` and progresses order `NEW -> DISPENSED -> PICKED_UP` (or `CANCELLED` with reason).

---

## UC-12 · User consults PulseCare RAG AI Chatbot

| Field | Value |
|---|---|
| **ID** | UC-12 |
| **Primary Actor** | Patient / Guest |
| **Linked FRs** | FR-26 |

1. User opens floating `ChatWidget`, selects quick reply or asks a platform/health/doctor/medicine/appointment query via SSE (`POST /ai/chatbot/stream` via `apps/ai-service` or `/api/chatbot/stream` via `apps/chatbot`).
2. `apps/ai-service/chatbot.py` checks emergency patterns and queries live PulseCare backend APIs (`/doctors`, `/hospitals`, `/pharmacy`, `/appointments`) for grounded answers, while `apps/chatbot` provides the 10-node LangGraph pipeline (`input_guard`, `emergency_detector` prioritizing `112`/`108`/`911`, hybrid RAG + CRAG grading, read-only RBAC tools, and price grounding) and streams answers with citations.

---

## Use-Case Traceability Matrix

| Use Case | Primary FR | Secondary FRs | NFRs | DRs |
|---|---|---|---|---|
| **UC-01** | FR-01 | FR-20 | NFR-01, NFR-05 | — |
| **UC-02** | FR-03 | — | NFR-06 | DR-07 |
| **UC-03** | FR-05 | FR-06, FR-07 | NFR-08, NFR-09 | DR-15, DR-16 |
| **UC-04** | FR-04 | FR-13, FR-21, FR-22 | NFR-03, NFR-04, NFR-06 | DR-17 |
| **UC-05** | FR-10 | FR-11 | NFR-08 | DR-09, DR-15 |
| **UC-06** | FR-16 | FR-18 | — | DR-03 |
| **UC-07** | FR-14 | FR-21 | — | DR-11 |
| **UC-08** | FR-15 | FR-01, FR-24 | NFR-02 | DR-07 |
| **UC-09** | FR-02 | FR-06, FR-19 | NFR-10 | — |
| **UC-10** | FR-09 | FR-21 | NFR-03 | DR-11 |
| **UC-11** | FR-12 | FR-13 | NFR-04 | — |
| **UC-12** | FR-26 | FR-05 | NFR-08 | DR-15 |

---

## Diagram Reference

![PulseCare System Use Case Diagram](diagrams/use-case-diagram.png)

Source asset: [diagrams/use-case-diagram.png](diagrams/use-case-diagram.png) · Related UML models: [design-document.md](design-document.md).
