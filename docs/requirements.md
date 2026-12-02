# Software Requirements Specification — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)
**Course:** IT314 Software Engineering · Autumn 2026–27
**Group:** 6
**Version:** 1.0 · December 2026

---

## 1. Introduction

### 1.1 Purpose
This document specifies the Functional Requirements (FR), Non-Functional Requirements (NFR) and Domain Rules (DR) for PulseCare — a web platform where patients book appointments, complete an AI-advisory pre-visit triage, consult doctors in person or by video, and receive digital prescriptions that can be fulfilled through partnered pharmacies.

### 1.2 Scope
PulseCare is an **advisory tool**, not a medical service. AI output is clinician-reviewed. No treatment is prescribed by the system itself. The system covers:

- Patient registration, triage, booking, payment, and consultation
- Doctor queue management and prescription issuance
- Pharmacy order dispatch
- Administrative oversight and KPIs

### 1.3 Priority Conventions
Each requirement is tagged **MoSCoW**:
- **M** (Must have) — the system is not shippable without it
- **S** (Should have) — significantly improves the product but shippable without
- **C** (Could have) — nice to have, polish
- **W** (Won't have — this release) — explicitly deferred

---

## 2. Functional Requirements

### 2.1 Authentication and Profile

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-01** | **Register, log in, log out, refresh token** — Users register with email + password and a role (PATIENT / DOCTOR / PHARMACIST / ADMIN self-signup disabled). Login returns a short-lived access token (15 min) + a rotatable refresh token (7 days). | M | Register returns 201; login returns 200 with `accessToken` + `refreshToken`; logout revokes all refresh tokens for the user. |
| **FR-02** | **Patient profile management** — Patients edit personal info (phone, DoB, address, emergency contact) and health information (blood group, allergies, chronic conditions). | M | `GET /api/v1/users/me/profile` returns all fields; `PUT` persists updates with validation. |
| ~~FR-20~~ | **Self-service password reset** — REMOVED from this release. Email-based reset flow was implemented but SMTP delivery through Gmail could not be stabilised in time for the demo. The Flyway migration V22 (`password_reset_tokens`) remains for forward compatibility; the Java code, endpoints and UI pages have been removed. See `docs/known-gaps.md` for the restoration plan. | — | — |

### 2.2 Doctor / Hospital Discovery

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-03** | **Browse doctors and hospitals** — Patients search doctors by specialty and hospital. Hospitals searchable by state, city, specialty. | M | `/api/v1/doctors` supports `specialty` and `hospitalId` filters; `/api/v1/hospitals` supports `state`, `city`, `specialty`. |
| **FR-04** | **Slot booking with concurrency control** — Patient picks an open slot, which is locked atomically to prevent double-booking under race conditions. Two patients booking the same slot simultaneously result in one 200 and one 409 Conflict. | M | Pessimistic lock on `doctor_slot.booked`; Redis 2-phase soft-hold prevents parallel checkout; integration test `AppointmentActionTest` verifies the race case. |
| **FR-09** | **Appointment listing and status** — Patients see their appointments grouped by status (upcoming / past). Doctors see their queue sorted by urgency. | M | `GET /api/v1/appointments/me` for patients; `GET /api/v1/appointments/queue?scope=active\|past\|all` for doctors. |

### 2.3 Triage

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-05** | **AI-advisory pre-visit triage** — Patient submits structured intake (chief complaint, symptoms, duration, pain 0-10, fever, chest pain, shortness of breath); system returns advisory urgency + specialty + rationale + red flags + recommended actions. | M | `POST /api/v1/triage/assess` returns `urgency ∈ {EMERGENCY, URGENT, ROUTINE}`, specialty string, 2-3 sentence rationale. |
| **FR-06** | **Attachments on triage** — Patient can upload photos or lab reports with the triage assessment (JPEG/PNG/PDF up to 10 MB). | S | Upload endpoint stores to Cloudinary with local disk fallback; attachments link to triage + appointment IDs. |
| **FR-07** | **Safety floor over AI output** — A deterministic red-flag check runs over the raw intake independently of LLM response and can only UPGRADE urgency, never downgrade. If AI says ROUTINE but patient reports chest pain, final urgency is EMERGENCY. | M | Unit test asserts chest-pain + pain ≥ 8 cases always land in EMERGENCY regardless of mocked LLM output; rationale is prefixed with `[Safety upgrade from X to Y]`. |

### 2.4 Clinical Workflow

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-10** | **Telehealth video consultation** — At the scheduled time, patient and doctor join a video room (Daily.co powered). Consent + safety disclaimer shown before joining. | S | Consultation status progresses SCHEDULED → IN_PROGRESS → ENDED; audio/video + text chat function in real time. |
| **FR-11** | **Live transcription + AI meeting summary** — In-call speech is transcribed (Deepgram) and visible to both parties. At end of consultation, a 5-node LangGraph pipeline generates a structured summary (communication, observations, advice, prescribed actions, follow-up). | S | `POST /api/v1/consultations/appointments/{id}/end` returns structured summary; AI call falls back to template when ai-service is unreachable. |
| **FR-16** | **Prescription lifecycle** — Doctor creates a DRAFT, edits it (medications, dose, frequency, duration, meal timing, extra instructions), SIGNS it (immutable from that point); SIGNED can only be VOIDED, which creates a new row referencing the original. | M | State machine enforced in `PrescriptionService`; signing an empty prescription is rejected; voiding a SIGNED prescription requires a non-blank reason. |
| **FR-17** | **Reschedule appointment** — Patient moves an existing BOOKED/CONFIRMED appointment to a new slot on the same doctor without cancelling. | S | `PATCH /api/v1/appointments/{id}/reschedule` atomically swaps slots; `reschedule_count` increments; status resets to BOOKED. |
| **FR-18** | **Doctor-recommended follow-up** — Doctor sets `followUpAfterDays` + notes on prescription; patient sees a one-click "Book follow-up" button on their prescription view. | S | `POST /api/v1/appointments/follow-up` creates a new appointment linked via `parent_appointment_id`; urgency carries over. |
| **FR-19** | **Patient care history timeline** — Patient views every past consultation, prescription, and triage in chronological order on a single page. | S | `/history` route shows merged timeline with status chips, prescription counts, follow-up badges. |

### 2.5 Payment

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-13** | **Razorpay payment gateway** — Patient pays appointment fee (₹500 default, discount by coupon) before booking confirms. Signature verification on return. | M | `POST /api/v1/payments/orders` → `/verify` flow with HMAC-SHA256 signature check; payment success triggers appointment confirmation. |
| **FR-14** | **Cancellation with tiered refund** — Patient cancels an appointment; refund percentage depends on hours remaining (≥ 24h: 100 %, 12-24h: 50 %, < 12h: 0 %). | M | `POST /api/v1/appointments/{id}/cancel` triggers refund calculation; refund amount + tier returned. |
| **FR-21** | **Email receipts and notifications** — Payment receipt (PDF) emailed to patient; password reset link emailed; AuthEmailService falls back to logging the link when SMTP is unconfigured. | M | `JavaMailSender.send` on success; dev fallback logs reset URL to server log. |
| **FR-22** | **WhatsApp receipt notification** | S | Sent via Meta WhatsApp Business API with Twilio fallback; disabled by default via `WHATSAPP_ENABLED` flag. |

### 2.6 Pharmacy

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-12** | **Pharmacy order fulfillment** — Patient orders medications from a signed prescription through the PulseCare pharmacy; pharmacist sees orders on a dashboard; status progresses NEW → DISPENSED → PICKED_UP. | S | Order lifecycle enforced in `PharmacyOrderService`; CANCELLED branch supported. |

### 2.7 Administration

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-15** | **Admin portal** — Admin sees system-wide KPIs (appointments today, revenue, active doctors, pending approvals); approves or rejects doctor sign-ups; reviews doctor applications. | M | `/admin` and `/admin/doctors` routes gated by `ADMIN` role; KPI counters from `AdminDashboardService`; approval triggers `DoctorStatus` transition PENDING → ACTIVE. |

---

## 3. Non-Functional Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **NFR-01** | **Authentication strength** — Passwords stored as BCrypt hashes (10 rounds). Access tokens are JWT HS256, signed with 32+ char secret, 15-min validity. Refresh tokens are 48-byte random, stored as SHA-256 hashes, rotated on use, 7-day validity. | M | `SecurityConfig` wires BCryptPasswordEncoder; `JwtService` uses jjwt with configurable secret; refresh token rotation verified in integration tests. |
| **NFR-02** | **Role-based access control** — Endpoints check caller's role via `@PreAuthorize`. Patients cannot access doctor/admin endpoints; doctors see only their own appointments and prescriptions. | M | `@PreAuthorize("hasRole('X')")` on every mutation endpoint; integration test attempting cross-role access gets 403. |
| **NFR-03** | **Concurrency for slot booking** — Simultaneous booking of the same slot by two patients is serialized: DB-level `SELECT … FOR UPDATE` on `doctor_slot` row + Redis soft-hold for pre-payment reservation. | M | Verified by concurrent-book integration test; one caller receives 200, the other 409. |
| **NFR-04** | **Idempotent payment handling** — Duplicate payment webhooks for the same `payment_id` do not double-charge or double-confirm an appointment. | M | `payment_orders.unique(payment_id)` constraint; outbox + listener use `ConcurrentHashMap<paymentId>` for de-dup. |
| **NFR-05** | **Session resilience** — Patient filling a multi-step form does not lose progress on access-token expiry (silent refresh) or forced re-login (localStorage booking draft, 24-hour TTL). | S | Verified manually: let access token expire mid-booking → booking completes without login prompt. Clear refresh token → re-login → return to same step with every field populated. |
| **NFR-06** | **Performance** — Golden-path API response times: `/api/v1/doctors?specialty=X` < 500 ms p95; `/api/v1/triage/assess` < 3 s p95 (includes AI call); `/api/v1/appointments` (book) < 1.5 s p95. | S | Load test with Apache Bench, 500 requests, concurrency 20 — report in `docs/testing/nfr-test-report.md`. |
| **NFR-07** | **Scalability** — Backend is stateless (JWT auth, DB-backed sessions); multiple instances can run behind a load balancer without session stickiness. | S | No in-memory session stores; file uploads to Cloudinary (external) or S3-style MinIO. |
| **NFR-08** | **Availability** — Service survives single-component failures. Redis unavailability disables slot soft-hold but booking still works via DB lock. AI service unavailability falls back to deterministic rule engine. Mail failure is logged, not propagated to the caller. | M | Verified by taking each component offline in dev and confirming graceful degradation. |
| **NFR-09** | **Usability** — Triage questions presented one at a time to reduce cognitive load. Error messages are in plain language. Forms show inline validation. The booking flow autosaves drafts. | S | Heuristic evaluation documented in `docs/testing/gui-test-cases.md`. |
| **NFR-10** | **Data integrity** — All schema changes managed by Flyway migrations (V1–V24); each migration is additive and backward-compatible. Multi-row updates occur in `@Transactional` blocks. | M | Flyway runs on every startup; `flyway_schema_history` audited. |
| **NFR-11** | **Observability** — Structured application logs with log level configurable per environment; Spring Actuator `/actuator/health` surfaces DB + Redis + disk status; `/actuator/info` surfaces build metadata. | C | Health endpoint verified in CI. |

---

## 4. Domain Rules / Design Requirements

Derived from course lectures and the healthcare-regulatory context assumed by the project brief.

| ID | Rule | Rationale |
|---|---|---|
| **DR-03** | **Prescription Immutability** — Once a prescription is SIGNED, it cannot be edited. Corrections are made by VOIDING the original (which creates a new row linked via `void_of`) and issuing a new one. | Medico-legal: a dispensed prescription is a legally valid document. Amending in place would invalidate the audit trail. |
| **DR-07** | **Unaffiliated Hospitals** — The hospitals table stores affiliated and non-affiliated hospitals; only affiliated hospitals' doctors show in booking. | Non-affiliated hospitals are shown in search but marked as "No doctors available through PulseCare." |
| **DR-09** | **Patient Consent for Video Recording** — Recording consent is shown before the video room loads. Both parties must acknowledge before the stream starts. | Telemedicine recordings are protected under DPDP Act (India); explicit consent is required. |
| **DR-11** | **Immutable Audit Trail** — Every clinical mutation (triage, prescription, appointment status change, consultation end) writes to a `notification_audit_log` table. Rows are append-only. | Supports retrospective incident review. |
| **DR-15** | **AI Output is Advisory Only** — Any assessment, summary, or advice generated by an LLM is labeled as such in the UI and stored in columns separate from clinician-confirmed data (`ai_powered` flag). A clinician's confirmation is always required before any treatment. | AI is not a medical device; the clinician remains the decision-maker. |
| **DR-16** | **Emergency Escalation Contact** — Patient profile stores an emergency contact (name + phone). Any EMERGENCY-urgency triage surfaces the "Call 108 / 112" prompt. | Safety net for self-booking of truly emergent cases. |
| **DR-17** | **Notification Receipts** — Successful payments produce a PDF receipt stored and delivered via email + WhatsApp. Receipts are archived in the outbox table for 180 days. | Supports consumer-protection + accounting audit. |

---

## 5. Out of Scope (This Release)

- Insurance claim processing
- Multi-language UI (Hindi, Gujarati)
- Electronic prescription forwarding (eRx) to external pharmacies outside the PulseCare network
- Integration with national electronic health records (NDHM / ABDM)
- Remote patient monitoring (continuous vitals)
- Lab test ordering

---

## 6. Glossary

| Term | Definition |
|---|---|
| **Access token** | Short-lived JWT carried in the `Authorization: Bearer` header; 15-min TTL |
| **Refresh token** | Long-lived opaque hex string used once to obtain a new access token; 7-day TTL |
| **Triage** | Pre-visit urgency classification based on structured patient intake |
| **Safety floor** | A deterministic urgency lower bound computed from raw intake; the AI's advisory output can never lower the final urgency below this value |
| **Slot** | A named 15-minute window on a doctor's schedule; `booked=false` means available |
| **Hold** | A pre-payment Redis-backed soft reservation of a slot; 10-minute default TTL |
| **Outbox** | Transactional outbox pattern: events are written to a DB table in the same transaction as the business change, then published asynchronously |

---

## 7. References

- Project GitHub: `github.com/Yug-Gabani/Smart_Healthcare_Appointment`
- Flyway migration catalogue: `apps/backend/src/main/resources/db/migration/V*.sql`
- Live deployment: [View Live App](https://smart-healthcare-appointment-wheat.vercel.app)
- Course materials: IT314 Autumn 2026 lectures on SRS, MoSCoW, use-case modelling
