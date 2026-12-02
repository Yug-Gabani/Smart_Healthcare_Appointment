# Software Requirements Specification — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Version:** 1.1 · December 2, 2026  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Introduction

### 1.1 Purpose
This document specifies the Functional Requirements (FR), Non-Functional Requirements (NFR), and Domain Rules (DR) for PulseCare — a web platform where patients book appointments, complete an AI-advisory pre-visit triage, consult doctors in person or via peer-to-peer WebRTC video, receive immutable digital prescriptions, and order medications through the integrated pharmacy.

### 1.2 Scope
PulseCare is an **advisory tool**, not a certified medical service. AI output is clinician-reviewed, and no treatment is prescribed by the system itself. The system covers:

- Patient registration, profile, records vault, triage, booking, payment, and consultation
- Doctor schedule/leave management, live waiting queue, early invitations, and prescription issuance
- Pharmacy store, cart, checkout, and prescription-order dispatch
- Administrative verification, analytics charts, and CSV exports
- Conversational RAG AI chatbot assistant (`apps/chatbot`)

### 1.3 Priority Conventions
Each requirement is tagged **MoSCoW**:
- **M** (Must have) — the system is not shippable without it
- **S** (Should have) — significantly improves the product, shippable without
- **C** (Could have) — nice to have, polish
- **W** (Won't have — this release) — explicitly deferred

---

## 2. Functional Requirements

### 2.1 Authentication, Profile, and Compliance

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-01** | **Register, log in, log out, refresh token** — Users register with email + strong password (`>=8` chars, upper, lower, digit, symbol) and role (`PATIENT` / `DOCTOR`; `ADMIN`, `PHARMACIST`, and `STAFF` public self-signup blocked). Login returns a short-lived JWT access token (`15 min`) + rotatable SHA-256 refresh token (`7 days`). | M | Register returns `201`; login returns `200` with `accessToken` + `refreshToken`; logout revokes all refresh tokens for the user (`AuthDefectsAndEdgeCasesTest` 5/5 verified). |
| **FR-02** | **Patient profile & GDPR/HIPAA compliance** — Patients edit personal info (phone, DoB, address, emergency contact) and health info (blood group, allergies, chronic conditions), export all personal data as JSON, or soft-delete their account. | M | `GET/PUT /api/v1/users/me/profile` validates & persists fields; `GET /api/v1/compliance/export` returns archive; `DELETE /api/v1/compliance/account` requires `"DELETE"` confirmation in UI. |
| **FR-20** | **Self-service password reset** — Implemented across `AuthController` (`/api/auth/password-reset/request`, `/confirm`), `PasswordResetService`, Flyway `V22`, and React routes (`/auth/forgot-password`, `/auth/reset-password`). | S | Request always returns `200` (anti-enumeration); SHA-256 token expires in `60 min`; confirm revokes all active refresh tokens. *(Note: actual email delivery requires `MAIL_USERNAME`/`MAIL_PASSWORD` env vars; otherwise link logs to server console — see [known-gaps.md](known-gaps.md).)* |

### 2.2 Doctor, Hospital Discovery, Scheduling, and Queue

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-03** | **Browse doctors and hospitals** — Patients search `APPROVED` doctors by specialty and hospital, and search 30,000+ PMJAY hospitals (`hospitals.csv`) by query, state, city, and specialty. | M | `/api/v1/doctors` filters by `specialty` & `hospitalId`; `/api/v1/hospitals/public/search` & `/api/v1/hospitals` filter by `q`, `state`, `city`, `specialty`. |
| **FR-04** | **Slot booking with concurrency control & 1-hour windows** — Patient acquires a 600s Redis soft-hold on an open slot, pays, and books inside an `AppointmentWindow` locked via `PESSIMISTIC_WRITE`. | M | Redis `SET NX EX` prevents parallel checkout; DB `SELECT ... FOR UPDATE` on slot + window enforces capacity (`409 Conflict` when full or held). |
| **FR-09** | **Appointment listing, live waiting queue & early invitations** — Patients view upcoming/past/cancelled visits, check in (`-15m` before window), and respond to early invitations. Doctors manage `ACTIVE/PAST/ALL` queues sorted by urgency and receive AI Queue Advisor rankings. | M | `GET /api/v1/appointments/me`, `POST /{id}/check-in`, `POST /{id}/claim`, `POST /{id}/release`, `GET /api/v1/appointments/queue`, and `/api/v1/early-invitations/*`. |
| **FR-24** | **Doctor weekly schedule templates & leave calendar** — Doctors configure weekly recurring schedules (15/20/30/45/60-min slots; 30-day forward generation) and manage vacation/leave dates (`V28`). | S | `PUT /api/v1/doctors/me/schedule` regenerates unbooked slots; `POST /api/v1/doctors/me/leaves` suppresses/deletes unbooked slots (rejects overlap with booked slots). |

### 2.3 Triage, Records Vault, and Clinical AI

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-05** | **AI-advisory pre-visit triage** — Patient submits 6-step intake (chief complaint, symptoms, duration, pain 0–10, fever, chest pain, shortness of breath) or interactive body-map hotspot; system returns urgency, specialty, rationale, red flags, and actions. | M | `POST /api/v1/triage/assess` calls `ai-service /triage-assess` (Gemini / OpenRouter) and falls back to deterministic rules when unreachable; returns `urgency ∈ {EMERGENCY, URGENT, ROUTINE}`. |
| **FR-06** | **Triage attachments & patient medical records vault** — Patients upload medical files (`BLOOD_REPORT`, `MRI`, `XRAY`, `PRESCRIPTION`, `OTHER`, up to 10 MB) linked to triage/appointments or stored in `/patient/records`. | S | `FileController` stores in Cloudinary with `./uploads` local disk fallback; patient/attending-doctor isolation enforced (`V29`). |
| **FR-07** | **Safety floor over AI output & pre-visit history brief** — `TriageService.computeSafetyFloor()` evaluates raw intake independently of LLM and can only UPGRADE urgency (never downgrade). Doctors also get a pre-visit AI patient history brief (`GET /api/v1/appointments/{id}/patient-history-summary`). | M | Chest pain, SOB, `painLevel >= 8`, or red-flag keywords guarantee `EMERGENCY` with `[Safety upgrade from X to Y ...]` rationale prefix. |

### 2.4 Clinical Consultation and Prescription Workflow

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-10** | **Peer-to-peer WebRTC telehealth video consultation** — Patient and doctor join a video room (`/consultation/:appointmentId`, `-15m` to `+45m` window) powered by `RTCPeerConnection` (Google STUN / optional TURN) with Redis/in-memory signaling (`800ms` poll) and canvas/audio fallback when camera/mic are unavailable. | S | Session progresses `SCHEDULED -> WAITING -> IN_PROGRESS -> COMPLETED`; audio/video, screen share, and text chat operate in real time. *(Missing DR-09 pre-join consent dialog tracked in [known-gaps.md](known-gaps.md).)* |
| **FR-11** | **Live speech transcription + LangGraph meeting summary** — In-call speech is captured via browser Web Speech API (`SpeechRecognition`) and manual utterances (`TRANSCRIPT_CHUNK`). On call end, `ai-service` runs a 5-node LangGraph pipeline to generate structured sections while strictly preserving clinician overrides. | S | `POST /api/v1/consultations/appointments/{id}/end` stores `summaryCommunication`, `summaryObservations`, `summaryDoctorAdvice`, `summaryPrescribedActions`, `summaryFollowUp`; falls back deterministically if `ai-service` is unreachable. |
| **FR-16** | **Prescription lifecycle & PDF export** — Doctor creates `DRAFT`, edits medications (drug, dose, frequency, duration, multi-select meal timings), signs (`SIGNED`, immutable), or voids (`VOIDED`, inserts new row referencing `void_of`). Patients download OpenPDF documents. | M | Enforced in `PrescriptionService` (`DR-03`); empty-Rx signing rejected; `GET /api/v1/prescriptions/{id}/pdf` renders signed PDF. |
| **FR-17** | **Reschedule appointment** — Patient moves a `BOOKED`/`CONFIRMED` appointment to another open slot of the same doctor without re-paying. | S | `PATCH /api/v1/appointments/{id}/reschedule` swaps slots atomically, increments `reschedule_count`, and resets status to `BOOKED`. |
| **FR-18** | **Doctor-recommended follow-up** — Doctor enters `followUpAfterDays` (`1–365`) + notes on prescription; patient books follow-up in one click. | S | `POST /api/v1/appointments/follow-up` links `parent_appointment_id` from a `COMPLETED` visit and carries over urgency. |
| **FR-19** | **Patient care history timeline** — Patient views past consultations, prescriptions, and triage assessments chronologically on `/history`. | S | `/history` renders 4 KPI tiles plus merged timeline with PDF downloads. |
| **FR-25** | **Doctor reviews & ratings** — Patients rate completed consultations (`1–5` stars, tags, anonymous option). | C | `POST /api/v1/appointments/{id}/review` updates `doctor.rating` and `reviewCount`; `GET /api/v1/reviews/landing` powers landing testimonials. |

### 2.5 Payment, Refunds, and Notifications

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-13** | **Razorpay payment gateway & promos** — Patient pays appointment fee (`₹500` base, discountable via promo codes e.g. `PULSE50`, `HEALTH1`) before booking confirms; HMAC-SHA256 verified server-side. | M | `POST /api/v1/payments/create-order` → `/verify` enforces constant-time HMAC check, replay protection, and `require-paid-order=true` booking gate. |
| **FR-14** | **Cancellation with 4-tier refund** — Patient cancels an upcoming appointment; refund percentage depends on hours remaining before `slotAt`: `>= 24h: 100%`, `12–24h: 50%`, `6–12h: 25%`, `< 6h: 0%` (plus `FREE_CONSULTATION` `0%` tier). | M | `RefundService` computes exact tier/paise server-side, releases slot, triggers Razorpay/simulated refund, and logs `PaymentRefund`. |
| **FR-21** | **Email receipts, PDFs & notifications** — Transactional Outbox dispatches payment PDF receipts via Kafka or direct fallback; in-app notifications (`V30_3`) poll every `8s` with Web Audio chime and browser alerts. | M | `PaymentReceiptEmailService` & `AuthEmailService` fall back cleanly to logged simulated dispatch when SMTP is unconfigured; `NotificationController` manages read state. |
| **FR-22** | **WhatsApp receipt notification** — Dispatches payment confirmation via Meta Cloud API v21 or Twilio fallback when credentials are configured. | S | Controlled via `WHATSAPP_ENABLED` & provider env vars; skips cleanly with audit status `PENDING` when credentials are absent. |

### 2.6 Pharmacy and AI Chatbot

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-12** | **Pharmacy fulfillment & e-commerce store** — Supports both (a) legacy Rx-to-pharmacy order lifecycle (`NEW -> DISPENSED -> PICKED_UP` / `CANCELLED` on `/pharmacy` & `/orders`) and (b) public medicine catalog (`/store`), cart (`/cart`), Razorpay checkout (`/checkout`), stock deduction, and PDF tax invoices (`/orders/pharmacy`). | S | `PharmacyController`, `PharmacyOrderService`, `MedicineCatalogController`, `PharmacyCartController`, `PharmacyCheckoutController`, and `PharmacyInvoicePdfService`. |
| **FR-26** | **Conversational RAG AI Chatbot** — Global floating `ChatWidget` answers platform FAQs, doctor/medicine queries, and triggers emergency alerts or triage handoff over SSE (`apps/chatbot`). | C | 10-node LangGraph with hybrid retrieval (dense + BM25 + RRF + CRAG), prompt-injection guard, PII masking, and per-user memory. |

### 2.7 Administration

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **FR-15** | **Admin verification, analytics & CSV exports** — Admin oversees KPIs, approves/rejects/suspends/reinstates doctors (`PENDING -> APPROVED | REJECTED | SUSPENDED`), inspects revenue/cancellation charts (`3M/6M/12M`), and exports streaming CSVs. | M | `/admin` and `/admin/doctors` gated by `hasRole('ADMIN')`; `AdminExportService` escapes CSV formulas and writes UTF-8 BOM. |

---

## 3. Non-Functional Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|---|---|---|---|
| **NFR-01** | **Authentication strength** — Passwords stored with BCrypt (`10` rounds); JWT HS256 (`>= 32` char secret, `15-min` TTL); 48-byte refresh tokens stored as SHA-256 hashes, rotated on single use (`7-day` TTL); sliding-window brute-force throttle (`429`). | M | Verified in `JwtServiceTest`, `AuthFlowIntegrationTest`, `ComprehensiveAuthSecurityTest`, `AuthDefectsAndEdgeCasesTest`, `LoginRateLimiterTest`. |
| **NFR-02** | **Role-based access control** — Endpoints enforce `@PreAuthorize("hasRole(...)")` plus entity ownership checks against IDOR; public registration restricted to `PATIENT`/`DOCTOR`. | M | Verified across backend security tests (`401` anonymous, `403` cross-role, `400` privileged self-signup). |
| **NFR-03** | **Concurrency for slot & window booking** — DB `PESSIMISTIC_WRITE` (`SELECT ... FOR UPDATE`) on `DoctorSlot` & `AppointmentWindow`, paired with Redis `SET NX EX` soft holds + Lua atomic release. | M | Double-checkout attempts return `409 Conflict`; window capacity prevents overbooking. |
| **NFR-04** | **Idempotent payment handling** — Duplicate verify calls for the same `razorpayOrderId` return existing `PAID` state; cross-order `razorpayPaymentId` reuse is rejected as a replay attack. | M | Verified in `PaymentServiceTest`, `PaymentFlowIntegrationTest`, `PharmacyCommerceIntegrationTest`. |
| **NFR-05** | **Session resilience** — Silent single-flight refresh (`api.ts`) prevents 401 drops mid-flow; `bookingDraft.ts` persists booking state per user for `24h` without storing payment credentials. | S | Verified in source code and manual flow checks. |
| **NFR-06** | **Performance** — Target API p95: `/api/v1/doctors` `< 500 ms`, `/api/v1/triage/assess` `< 3 s`, `/api/v1/appointments` `< 1.5 s`. Frontend Vite bundle built in `508 ms` (`299.13 kB` gzip). | S | See local metrics & Apache Bench plan in [testing/nfr-test-report.md](testing/nfr-test-report.md). |
| **NFR-07** | **Scalability** — Stateless JWT Spring Security (`SessionCreationPolicy.STATELESS`), external PostgreSQL 16 + Redis 7 + optional Cloudinary/MinIO. | S | No server-side HTTP session state. |
| **NFR-08** | **Availability & Graceful Degradation** — Survives single-component outages: Redis → local `ConcurrentHashMap`; Kafka → direct email outbox; AI service → rule/template fallback; Cloudinary → `./uploads`; SMTP → simulated log. | M | Verified live during offline Maven test run (`220` passed, `0` failures, `0` skipped — see [testing/nfr-test-report.md](testing/nfr-test-report.md)). |
| **NFR-09** | **Usability** — One-question-at-a-time triage, inline field validation, password strength meter, and draft autosave. | S | Heuristic evaluation & 19 GUI test cases in [testing/gui-test-cases.md](testing/gui-test-cases.md). |
| **NFR-10** | **Data integrity** — Additive Flyway schema migrations (`V1`–`V32`, 36 scripts) validated via Hibernate `ddl-auto: validate` and `@Transactional` service boundaries. | M | `HealthcareApplication.java` runs `flyway.repair(); flyway.migrate();` on startup. |
| **NFR-11** | **Observability** — Spring Actuator exposes `/actuator/health` & `/actuator/info` (`show-details: always`), plus `/api/ping` and AI `/health`. | C | Verified in `application.yml` and `SecurityConfig`. |

---

## 4. Domain Rules / Design Requirements

| ID | Rule | Rationale |
|---|---|---|
| **DR-03** | **Prescription Immutability** — Once `SIGNED`, a prescription cannot be edited or deleted. Corrections create a **new** `VOIDED` row linked via `void_of` and unlock a fresh `DRAFT`. | Medico-legal auditability: dispensed prescriptions cannot be silently altered in place. |
| **DR-07** | **Hospital & Doctor Verification** — Only `APPROVED` doctors appear in patient booking; unaffiliated/inactive hospitals expose no bookable doctors. | Protects patients from unverified practitioners. |
| **DR-09** | **Patient Consent for Video Recording / Transcription** — Explicit recording/transcription consent must be acknowledged before camera/mic capture begins. | Telemedicine privacy compliance *(currently missing UI gate in `VideoConsultationRoom.tsx` — logged in [known-gaps.md](known-gaps.md))*. |
| **DR-11** | **Immutable Audit Trail** — Payment notifications append to `notification_audit_logs`; live queue transitions append to `queue_audit_events`. | Supports retrospective incident & delivery auditing. |
| **DR-15** | **AI Output is Advisory Only** — Triage assessments, consultation summaries, and history briefs store `ai_powered` metadata and display clinician-review disclaimers; clinician notes always override AI fields. | AI is not a medical device; clinician owns medical decisions. |
| **DR-16** | **Emergency Escalation Contact** — Patient profile stores emergency contact (`name` + `phone`); `EMERGENCY` triage surfaces immediate `"Call 108 / 112"` escalation guidance. | Safety net for emergent self-triaged patients. |
| **DR-17** | **Notification Receipts** — Successful payments generate an OpenPDF receipt archived via `payment_outbox` and `notification_audit_logs`. | Consumer protection & accounting audit trail. |

---

## 5. Out of Scope (This Release)

- Insurance claim processing & TPA adjudication
- Multi-language UI (Hindi, Gujarati)
- External eRx forwarding to pharmacies outside PulseCare
- National electronic health record integration (ABDM / NDHM)
- Continuous remote vitals monitoring & diagnostic lab test ordering

*(Full details of incomplete items, open defects, and restoration steps are documented in [known-gaps.md](known-gaps.md).)*

---

## 6. Glossary

| Term | Definition |
|---|---|
| **Access token** | Short-lived HS256 JWT carried in `Authorization: Bearer`; `15-min` TTL |
| **Refresh token** | 48-byte opaque hex string rotated on single use; `7-day` TTL stored as SHA-256 hash |
| **Triage** | Pre-visit urgency classification (`EMERGENCY`, `URGENT`, `ROUTINE`) based on structured intake |
| **Safety floor** | Deterministic urgency lower bound computed from raw intake (`TriageService.computeSafetyFloor`) |
| **Slot / Window** | Configurable doctor slot (`15–60` min, `30` min default, 30-day horizon) grouped into 1-hour `AppointmentWindow` capacity buckets |
| **Hold** | Pre-payment Redis-backed (`SET NX EX`) soft slot reservation; `600s` (`10-min`) default TTL |
| **Outbox** | Transactional outbox pattern (`payment_outbox`) persisting events atomically with payment updates |

---

## 7. References

- **Live Web App:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)
- **GitHub Repository:** `github.com/Yug-Gabani/Smart_Healthcare_Appointment`
- **Architecture & Design Docs:** [system-design.md](system-design.md) · [object-design.md](object-design.md) · [design-document.md](design-document.md) · [sprint-details.md](sprint-details.md)
- **Requirements Traceability & Gaps:** [use-cases.md](use-cases.md) · [user-stories.md](user-stories.md) · [known-gaps.md](known-gaps.md)
- **Testing & QA Reports:** [unit-test-report.md](testing/unit-test-report.md) · [white-box-test-report.md](testing/white-box-test-report.md) · [mutation-test-report.md](testing/mutation-test-report.md) · [system-test-cases.md](testing/system-test-cases.md) · [gui-test-cases.md](testing/gui-test-cases.md) · [nfr-test-report.md](testing/nfr-test-report.md)
