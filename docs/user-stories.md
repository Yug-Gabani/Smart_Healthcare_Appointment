# User Stories — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

User stories are grouped by sprint. Format: *As a [role], I want [feature], so that [benefit]* — followed by acceptance criteria and linked requirements. *(See [sprint-details.md](sprint-details.md) for per-sprint sequence and class diagrams.)*

---

## Sprint 1 — Foundation and Authentication
*Oct 26 – Oct 29, 2026*

**Sprint goal:** Project skeleton + role-based authentication so other sprints have a solid foundation to plug into.

---

### US-1.1 Patient registration
> **As a** patient  
> **I want** to create an account with my email, optional phone, and a strong password  
> **so that** I can start booking appointments and viewing my medical history.

**Linked FR:** FR-01 · **Priority:** M  
**Acceptance:**
- Email must be unique (case-insensitive); duplicate registration returns `409 Conflict`.
- Password must be `>= 8` characters with uppercase, lowercase, digit, and special symbol (`PasswordStrengthMeter` + `RegisterRequest`).
- On success, returns `accessToken` + `refreshToken` and navigates to `/patient`.

### US-1.2 Doctor sign-up for approval
> **As a** doctor  
> **I want** to register with my specialty, hospital, and medical registration number  
> **so that** the admin can review and approve my profile before I see patients.

**Linked FR:** FR-01, FR-15 · **Priority:** M  
**Acceptance:**
- Specialty and registration number are required for `role=DOCTOR`.
- Account starts in `PENDING` status; doctor sees read-only notice on `/doctor/profile` and cannot access `/doctor` queue until admin approves (`APPROVED`).

### US-1.3 Secure login session
> **As a** registered user  
> **I want** my login session secured with a short-lived access token and a rotating refresh token  
> **so that** a stolen access token has limited blast radius.

**Linked FR:** FR-01 · **Linked NFR:** NFR-01 · **Priority:** M  
**Acceptance:**
- Access token TTL `<= 15 minutes`; refresh token TTL `<= 7 days`.
- Refresh token rotates on use — replaying an already-used token returns `401`.
- Raw tokens are never stored; only SHA-256 hashes are persisted in `refresh_tokens`.

### US-1.4 Logout from all devices
> **As a** user  
> **I want** to log out everywhere at once  
> **so that** I can secure my account if I suspect compromise.

**Linked FR:** FR-01 · **Priority:** M  
**Acceptance:**
- `POST /api/auth/logout` revokes all active refresh tokens for the user (`204 No Content`).

---

## Sprint 2 — Doctors, Hospitals, Slot System
*Oct 30 – Nov 4, 2026*

**Sprint goal:** Patient can discover hospitals and doctors and hold open slots safely.

---

### US-2.1 Browse doctors by specialty
> **As a** patient  
> **I want** to filter doctors by specialty and hospital  
> **so that** I can quickly find relevant care.

**Linked FR:** FR-03 · **Priority:** M  
**Acceptance:**
- `/api/v1/doctors?specialty=...&hospitalId=...` returns only matching `APPROVED` doctors.
- `PENDING` / `REJECTED` / `SUSPENDED` doctors are hidden from patient search.

### US-2.2 Doctor sets weekly schedule template
> **As a** doctor  
> **I want** to configure my weekly schedule (days, hours, slot length: `15/20/30/45/60` min, `30` min default)  
> **so that** forward slots are generated automatically without entering each one manually.

**Linked FR:** FR-04, FR-24 · **Priority:** M  
**Acceptance:**
- Schedule templates save to `doctor_schedule_templates`.
- `SlotGeneratorService` generates next **30 days** of open slots on save (skipping leave dates).
- Modifying template regenerates unbooked slots without disturbing booked appointments.

### US-2.3 Patient sees available slots & 600s soft hold
> **As a** patient  
> **I want** the slot picker to show unbooked future slots and hold my chosen slot during checkout  
> **so that** another patient cannot steal my slot mid-payment.

**Linked FR:** FR-04 · **Linked NFR:** NFR-03 · **Priority:** M  
**Acceptance:**
- `/api/v1/doctors/{id}/slots` surfaces unbooked future slots with hold status.
- `POST /api/v1/slots/{slotId}/hold` acquires a `600s` Redis `SET NX EX` lock (falling back to local map if Redis is offline); conflicting holds return `409 Conflict`.

### US-2.4 Hospital search by city and specialty
> **As a** patient  
> **I want** to search PMJAY hospitals by city, state, name, and specialty  
> **so that** I can find care nearby.

**Linked FR:** FR-03 · **Priority:** M  
**Acceptance:**
- `/api/v1/hospitals/public/search` and `/api/v1/hospitals` filter the 30,000+ seeded hospital directory with 300ms frontend debounce.

### US-2.5 Doctor profile with bio, fee, photo & leave calendar
> **As a** doctor  
> **I want** to manage my profile photo, bio, languages, consultation fee, and leave dates  
> **so that** patients have accurate context and cannot book when I am away.

**Linked FR:** FR-02, FR-24 · **Priority:** S  
**Acceptance:**
- Bio, fee, and languages save via `PUT /api/v1/doctors/me`; leaves (`POST /api/v1/doctors/me/leaves`, `V28`) suppress unbooked slots and block leave dates overlapping booked appointments (`409`).

---

## Sprint 3 — Triage, Appointments, Prescriptions
*Nov 2 – Nov 19, 2026*

**Sprint goal:** Patient goes from symptoms to booked appointment via triage; doctor issues immutable prescriptions with PDFs.

---

### US-3.1 Patient describes symptoms via 6-step questionnaire or body map
> **As a** patient  
> **I want** to enter my symptoms one question at a time or click an interactive body-map hotspot  
> **so that** intake feels guided and low-stress.

**Linked FR:** FR-05, FR-06 · **Linked NFR:** NFR-09 · **Priority:** M  
**Acceptance:**
- `PatientTriageBooking` presents 6 progressive steps (`chiefComplaint` → review + file upload `<= 10 MB`).
- `BodyMapHero` provides 14 anatomical hotspots (9 front, 5 back) that pre-populate `/book`.

### US-3.2 Advisory urgency with suggested specialty
> **As a** patient  
> **I want** to see an advisory urgency (`EMERGENCY` / `URGENT` / `ROUTINE`) and suggested specialty  
> **so that** I know how quickly to seek care.

**Linked FR:** FR-05, FR-07 · **Linked DR:** DR-15, DR-16 · **Priority:** M  
**Acceptance:**
- `EMERGENCY` surfaces `"Call 108 / 112"` escalation prompt.
- Every assessment shows the `DR-15` advisory disclaimer.

### US-3.3 Book after triage (or URL shortcut)
> **As a** patient  
> **I want** booking to carry triage urgency into the doctor's queue  
> **so that** urgent cases are prioritized clinically.

**Linked FR:** FR-04, FR-05 · **Priority:** M  
**Acceptance:**
- `/book` connects `assessmentId` (or 1-line shortcut complaint) to `POST /api/v1/appointments`.

### US-3.4 Doctor sees queue sorted by urgency
> **As a** doctor  
> **I want** my queue prioritized by urgency (`EMERGENCY -> URGENT -> ROUTINE`) and slot time  
> **so that** I review high-risk patients first.

**Linked FR:** FR-09 · **Priority:** M  
**Acceptance:**
- `DoctorDashboard` displays urgency borders, scope filters (`active`/`past`/`all`), and AI Queue Advisor suggestions.

### US-3.5 Doctor writes and signs prescription
> **As a** doctor  
> **I want** to save a draft prescription, refine medications/meal timings, and sign it permanently  
> **so that** patients receive an authoritative medical record.

**Linked FR:** FR-16 · **Linked DR:** DR-03 · **Priority:** M  
**Acceptance:**
- `DRAFT` prescriptions are hidden from patients; empty signing throws `BusinessRuleException`; `SIGNED` rows are immutable.

### US-3.6 Void and re-issue instead of edit
> **As a** doctor  
> **I want** to void a signed prescription with a mandatory reason and draft a replacement  
> **so that** corrections preserve a legal audit trail.

**Linked FR:** FR-16 · **Linked DR:** DR-03 · **Priority:** M  
**Acceptance:**
- `POST /api/v1/prescriptions/{id}/void` creates a new `VOIDED` row linked via `void_of` and leaves the original `SIGNED` record untouched.

### US-3.7 Patient views and downloads prescription PDF
> **As a** patient  
> **I want** to view signed prescriptions and download OpenPDF printouts  
> **so that** I can present them at any pharmacy.

**Linked FR:** FR-16 · **Priority:** M  
**Acceptance:**
- `/prescriptions` renders `SIGNED` / `VOIDED` prescriptions and downloads valid `%PDF-` documents via `/api/v1/prescriptions/{id}/pdf`.

---

## Sprint 4 — WebRTC Video Consultation + Pharmacy
*Nov 5 – Nov 18, 2026*

**Sprint goal:** P2P telehealth consultations with AI summarization + prescription and e-commerce pharmacy modules.

---

### US-4.1 Patient & doctor join WebRTC video consultation
> **As a** patient  
> **I want** to join a live peer-to-peer video consultation within the `-15m..+45m` join window  
> **so that** I can consult remotely even on devices without hardware cameras (canvas fallback).

**Linked FR:** FR-10 · **Priority:** S  
**Acceptance:**
- `VideoConsultationRoom.tsx` connects via `RTCPeerConnection` (Google STUN / optional TURN) + `/signals` polling (`800ms`), supports screen share, and falls back to animated canvas + silent audio when media permissions are denied.

### US-4.2 Live speech transcription during call
> **As a** doctor  
> **I want** real-time speech captions and dialogue capture during the video call  
> **so that** I don't have to manually transcribe the conversation.

**Linked FR:** FR-11 · **Priority:** S  
**Acceptance:**
- Browser Web Speech API (`SpeechRecognition`) and manual utterance input broadcast `TRANSCRIPT_CHUNK` signals and persist durable transcript lines on `ConsultationSession`.

### US-4.3 AI-generated consultation summary (with clinician precedence)
> **As a** doctor  
> **I want** a 5-section structured summary when ending the consultation  
> **so that** visit notes are ready while my clinical overrides always remain intact.

**Linked FR:** FR-11 · **Linked DR:** DR-15 · **Priority:** S  
**Acceptance:**
- `ai-service` executes the 5-node LangGraph (`clean` → `condense`/`map-reduce` → `synthesize` → `guardrails`).
- Clinician observations, advice, prescribed actions, and follow-up always override conflicting LLM output; deterministic fallback activates if `ai-service` is offline.

### US-4.4 Recording consent disclaimer before call (`DR-09` — UI Gate Implemented)
> **As a** patient  
> **I want** an explicit recording/transcription consent check before camera/mic activation  
> **so that** I know how call transcripts are processed.

**Linked FR:** FR-10 · **Linked DR:** DR-09 · **Priority:** M  
**Acceptance:** `VideoConsultationRoom.tsx` renders a blocking pre-join consent dialog (`Before Joining Your Video Consultation`) preventing `getUserMedia`, WebRTC signaling, Speech-to-Text, and auto-start until the checkbox and `"I Agree & Join Consultation"` are confirmed (covered by `apps/frontend/tests/ui/videoConsultationConsent.test.tsx`; optional DB audit timestamp tracked in [known-gaps.md](known-gaps.md)).

### US-4.5 Patient orders medications (Store + Legacy Rx Orders)
> **As a** patient  
> **I want** to browse the Pharmacy Store (`/store`), manage my `/cart`, check out via Razorpay (`/checkout`), or order from a signed prescription  
> **so that** I can fulfill medications online and download tax invoices.

**Linked FR:** FR-12 · **Priority:** S  
**Acceptance:**
- `/store` → `/cart` → `/checkout` deducts inventory stock atomically and provides PDF tax invoices on `/orders/pharmacy`.
- Legacy `/orders` supports `patientOrdersApi.create` and cancellation in `NEW` state. *(Known redirect bug `/pharmacy/cart` from Rx/Appointment detail logged in [known-gaps.md](known-gaps.md).)*

### US-4.6 Pharmacist manages dispensary orders
> **As a** pharmacist  
> **I want** a dedicated dashboard (`/pharmacy`) grouped by order status  
> **so that** I can dispense, mark picked up, or cancel orders cleanly.

**Linked FR:** FR-12 · **Priority:** S  
**Acceptance:**
- `PharmacyDashboard` groups `NEW`, `DISPENSED`, `PICKED_UP`, `CANCELLED` and enforces state transitions via `PharmacyController`.

---

## Sprint 5 — Payment Gateway, Admin, Cancel/Refund
*Nov 6 – Nov 28, 2026*

**Sprint goal:** End-to-end payments, transactional outbox notifications, 4-tier refunds, and Admin oversight.

---

### US-5.1 Pay via Razorpay with idempotent HMAC verification
> **As a** patient  
> **I want** booking confirmation gated on verified Razorpay payment  
> **so that** confirmed slots are protected against duplicate or forged transactions.

**Linked FR:** FR-13 · **Linked NFR:** NFR-04 · **Priority:** M  
**Acceptance:**
- `PaymentService.verifyPayment` checks HMAC-SHA256 (`MessageDigest.isEqual`), rejects cross-order `paymentId` replay attacks, and returns idempotently on duplicate `PAID` calls.

### US-5.2 Transactional Outbox PDF receipts (Email & WhatsApp)
> **As a** patient  
> **I want** a PDF receipt queued reliably after payment  
> **so that** I receive payment confirmation even if downstream brokers restart.

**Linked FR:** FR-21, FR-22 · **Linked DR:** DR-17 · **Priority:** M  
**Acceptance:**
- `PaymentOutbox` writes in the same transaction; `OutboxPublisherService` publishes to Kafka or direct email/WhatsApp fallback and logs `NotificationAuditLog`; `PipelineAuditModal` tracks channel states every `3s`.

### US-5.3 Cancel with 4-tier refund
> **As a** patient  
> **I want** transparent tiered refunds (`>=24h: 100%`, `12–24h: 50%`, `6–12h: 25%`, `<6h: 0%`)  
> **so that** cancellation outcomes are fair and predictable.

**Linked FR:** FR-14 · **Priority:** M  
**Acceptance:**
- `CancelRefundModal` previews server-computed percentage/amount, frees the slot for rebooking, and persists `PaymentRefund`.

### US-5.4 Admin sees KPIs, analytics charts & CSV exports
> **As an** admin  
> **I want** system KPIs, monthly revenue/refund charts, and streaming CSV exports  
> **so that** I can monitor clinic operations and reconcile transactions.

**Linked FR:** FR-15 · **Priority:** M  
**Acceptance:**
- `/admin` displays KPI cards, `3M/6M/12M` analytics (`AdminAnalyticsPanel`), and formula-escaped UTF-8 BOM CSV downloads (`AdminExportService`).

### US-5.5 Admin approves, rejects, suspends, or reinstates doctors
> **As an** admin  
> **I want** full lifecycle governance over doctor accounts  
> **so that** only verified active practitioners treat patients.

**Linked FR:** FR-15 · **Priority:** M  
**Acceptance:**
- `PENDING -> APPROVED` unlocks doctor portal; `REJECTED` and `SUSPENDED` require a reason; `REJECTED`/`SUSPENDED` doctors can re-apply (`POST /api/v1/doctors/me/resubmit`) triggering admin notifications, and `reinstate` restores `APPROVED`.

### US-5.6 Promo codes at checkout
> **As a** patient  
> **I want** to apply promo codes (e.g., `PULSE50`, `HEALTH1`, `FREECONSULT`)  
> **so that** I receive discounts before paying.

**Linked FR:** FR-13 · **Priority:** S  
**Acceptance:**
- Discounts apply to order total cleanly with feedback modal (`CouponFeedbackModal`).

---

## Sprint 6 — AI Triage, Live Queue, Chatbot, and Continuity
*Nov 15 – Dec 2, 2026*

**Sprint goal:** LLM triage + safety floor, live waiting room & windows, pre-visit history briefs, RAG chatbot, notifications, and resilient session continuity.

---

### US-6.1 AI triage rationale & deterministic fallback
> **As a** patient  
> **I want** personalized AI triage advice that still works seamlessly if the LLM is unavailable  
> **so that** I always get an actionable recommendation.

**Linked FR:** FR-05, FR-07 · **Linked DR:** DR-15 · **Priority:** M  
**Acceptance:**
- `ai-service /triage-assess` returns `aiPowered=true` when configured, or falls back cleanly to rule engine (`aiPowered=false`).

### US-6.2 Safety floor on AI output
> **As a** patient  
> **I want** chest pain, shortness of breath, or `pain >= 8` never downgraded below `EMERGENCY`  
> **so that** critical red flags are never missed.

**Linked FR:** FR-07 · **Linked DR:** DR-15 · **Priority:** M  
**Acceptance:**
- `TriageService.computeSafetyFloor()` monotonically upgrades urgency and prefixes rationale when upgraded.

### US-6.3 Self-service password reset (`V22`, `/auth/forgot-password`, `/auth/reset-password`)
> **As a** user  
> **I want** to reset a forgotten password via email token, 6-digit OTP verification, or configured instant reset  
> **so that** I can recover my account independently.

**Linked FR:** FR-20 · **Priority:** S *(Active locally/codebase; requires SMTP env creds for real mail/OTP delivery — see [known-gaps.md](known-gaps.md))*  
**Acceptance:**
- Supports email token reset (`/request`, `/confirm`), 6-digit OTP reset (`/otp-request`, `/verify-otp`, `/confirm-otp`), and configurable `/instant` reset; enforces strong password, rate limiting (`AuthRateLimitService`), and revokes active refresh tokens.

### US-6.4 Reschedule appointment to a new slot
> **As a** patient  
> **I want** to move a `BOOKED`/`CONFIRMED` appointment to another slot of the same doctor  
> **so that** I avoid cancelling and re-paying.

**Linked FR:** FR-17 · **Priority:** S  
**Acceptance:**
- Swaps slots atomically, increments `reschedule_count`, and resets status to `BOOKED`.

### US-6.5 & US-6.6 Doctor-recommended 1-click follow-up
> **As a** doctor / patient  
> **I want** to recommend a follow-up window on a prescription and book it in one click  
> **so that** continuity of care skips redundant triage steps.

**Linked FR:** FR-18 · **Priority:** S  
**Acceptance:**
- Links `parent_appointment_id`, carries urgency forward, and picks open slots for the same doctor.

### US-6.7 Patient care history timeline
> **As a** patient  
> **I want** a unified `/history` page showing visits, triages, and prescriptions  
> **so that** I can track my entire medical journey.

**Linked FR:** FR-19 · **Priority:** S  
**Acceptance:**
- Renders 4 KPI cards and chronological event cards with PDF download links.

### US-6.8 & US-6.9 Silent token refresh & 24h booking draft recovery
> **As a** patient  
> **I want** expired access tokens refreshed silently and half-filled booking forms autosaved  
> **so that** session expiry never loses my progress.

**Linked NFR:** NFR-05 · **Priority:** M / S  
**Acceptance:**
- Single-flight `refreshPromise` deduplication in `api.ts`; per-user 24h `localStorage` draft recovery in `bookingDraft.ts` (excluding payment secrets).

### US-6.10 & US-6.11 Appointment windows, live waiting queue & early invitations (`V31`–`V33`)
> **As a** patient / doctor  
> **I want** 1-hour capacity windows, timezone-synced slots (`V33`), day-of-visit check-in, doctor claim/release, and early consultation invitations  
> **so that** clinic wait queues stay synchronized and idle slots can be filled early.

**Linked FR:** FR-04, FR-09, FR-24 · **Priority:** S  
**Acceptance:**
- Check-in transitions `SCHEDULED -> WAITING` within window bounds; `claim` sets `DOCTOR_READY` (`10m` join deadline) and emits `CALL_INVITATION` notifications (`8s` poll + browser chime); weekly schedule sync uses clinic timezone and softly deactivates referenced slots (`V33`).

### US-6.12 Pre-visit AI patient history brief
> **As a** doctor  
> **I want** a pre-visit summary of past consultations, prescriptions, allergies, and questionnaires  
> **so that** I prepare for the patient in seconds.

**Linked FR:** FR-07 · **Priority:** S  
**Acceptance:**
- `GET /api/v1/appointments/{id}/patient-history-summary` calls `/summarize-patient-history` with deterministic fallback (`PatientHistorySummaryTest` passes).

### US-6.13 Patient medical records vault (`V29`) & GDPR compliance
> **As a** patient  
> **I want** to organize lab reports/MRIs/X-rays in `/patient/records`, export my data JSON, and delete my account  
> **so that** I retain full control over my health documents.

**Linked FR:** FR-02, FR-06 · **Priority:** S  
**Acceptance:**
- Verified in `FileManagementAndVaultTest` and `ConsultationControllerSecurityTest`.

### US-6.14 Doctor reviews & ratings
> **As a** patient  
> **I want** to submit a 1–5 star review (optionally anonymous) after a completed consultation  
> **so that** other patients see authentic clinician feedback.

**Linked FR:** FR-25 · **Priority:** C  
**Acceptance:**
- `DoctorReviewModal` submits to `DoctorReviewController` and updates doctor rating averages.

### US-6.15 PulseCare RAG AI Chatbot (`apps/ai-service` & `apps/chatbot`)
> **As a** patient or visitor  
> **I want** a floating AI assistant with verified live-DB answers, citations, emergency short-circuiting, and triage handoff  
> **so that** I can get instant answers about platform workflows, doctors, and medicines.

**Linked FR:** FR-26 · **Priority:** C  
**Acceptance:**
- `ChatWidget` streams SSE responses via `/ai/chatbot/stream` (`apps/ai-service/chatbot.py` live backend DB queries) or standalone `apps/chatbot` (10-node LangGraph with PII redaction, injection blocking, and per-user memory isolation).

---

## Summary by Sprint

| Sprint | Stories | Priority Breakdown |
|---|---|---|
| 1. Foundation & Auth | 4 (`US-1.1`–`1.4`) | 4 M |
| 2. Doctors, Hospitals, Slots & Leaves | 5 (`US-2.1`–`2.5`) | 4 M · 1 S |
| 3. Triage, Appointments, Rx | 7 (`US-3.1`–`3.7`) | 7 M |
| 4. WebRTC Video + Pharmacy | 6 (`US-4.1`–`4.6`) | 1 M · 5 S |
| 5. Payment, Outbox, Admin, Refund | 6 (`US-5.1`–`5.6`) | 5 M · 1 S |
| 6. AI Triage, Queue, Chatbot, UX | 15 (`US-6.1`–`6.15`) | 3 M · 10 S · 2 C |
| **Total** | **43** | **24 M · 17 S · 2 C** |

*(Open gaps, unimplemented security checks, and deferred post-course backlog are consolidated in [known-gaps.md](known-gaps.md).)*
