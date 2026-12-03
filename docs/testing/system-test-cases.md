# System Testing (Black-Box & Acceptance Level Test Cases) — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Scope and Existing QA Evidence

System testing verifies end-to-end functional behavior against requirements (`FR-01`–`FR-22`, `DR-03`–`DR-17`) and use cases (`UC-01`–`UC-12`) without relying on internal code paths. Existing module-level system/QA evidence in the repository complements this specification:
- **Authentication & RBAC QA Suite:** [auth-test-report.md](auth-test-report.md) (`33` passing security & defect-regression cases; Postman/JSON collection at [auth-api-collection.json](auth-api-collection.json)).
- **Chatbot RAG Evaluation:** [EVALUATION_REPORT.md](../../apps/chatbot/docs/chatbot/EVALUATION_REPORT.md) (`71` golden conversational evaluation queries across 10 routes/safety categories).
- **Spring Boot MockMvc Integration Suites:** `AuthFlowIntegrationTest`, `PaymentFlowIntegrationTest`, `PharmacyCommerceIntegrationTest`, `AdminAnalyticsAndExportTest`, `ConsultationControllerSecurityTest`.

---

## 2. Part A — Black-Box Test Cases

### 2.1 Equivalence Partitioning (EP) & Boundary Value Analysis (BVA)

| Test ID | Feature / Input | Partition / Boundary | Input Data | Expected Output / HTTP Status | Status |
|---|---|---|---|---|---|
| **BB-EP-01** | Password registration (`FR-01`) | Invalid: `< 8` chars (BVA `len = 7`) | `"Pass@12"` | `400 Bad Request` (inline + DTO validation error) | Verified (`TC-AUTH-08`) |
| **BB-EP-02** | Password registration (`FR-01`) | Invalid: `8+` chars missing complexity | `"12345678"` / `"password123"` | `400 Bad Request` (weak password rejected) | Verified (`AuthFlowIntegrationTest`) |
| **BB-EP-03** | Password registration (`FR-01`) | Valid: `8` chars with upper/lower/digit/special | `"Pulse@12"` | `201 Created` + JWT & refresh token | Verified (`AuthFlowIntegrationTest`) |
| **BB-EP-04** | Phone registration (`FR-01`) | Invalid non-numeric / malformed phone | `"NOT_A_PHONE_$$$"` | `400 Bad Request` | Verified (`AuthFlowIntegrationTest`) |
| **BB-EP-05** | Phone registration (`FR-01`) | Valid optional blank vs E.164 (`10` digits) | `""` or `"+919876543210"` | `201 Created` | Verified (`TC-AUTH-01`) |
| **BB-BVA-06** | Triage pain scale (`FR-05`, `FR-07`) | BVA: `painLevel = 4` (below urgent threshold) | `pain=4`, no fever/flags, `duration=1` | `ROUTINE` | Verified (`TriageServiceTest`) |
| **BB-BVA-07** | Triage pain scale (`FR-05`, `FR-07`) | BVA: `painLevel = 5` (urgent lower bound) | `pain=5`, no fever/flags, `duration=1` | `URGENT` | Verified (`TriageServiceTest`) |
| **BB-BVA-08** | Triage pain scale (`FR-05`, `FR-07`) | BVA: `painLevel = 7` vs `painLevel = 8` (emergency bound) | `pain=7` vs `pain=8`, no other flags | `7 -> URGENT`, `8 -> EMERGENCY` | Verified (`TriageServiceTest`) |
| **BB-BVA-09** | Cancellation refund tiers (`FR-14`) | BVA: `5.99h`, `6.00h`, `11.99h`, `12.00h`, `23.99h`, `24.00h` | ₹500 paid order (`50000` paise) | `0%` (`₹0`), `25%` (`₹125`), `25%` (`₹125`), `50%` (`₹250`), `50%` (`₹250`), `100%` (`₹500`) | Verified (`RefundServiceTest`) |
| **BB-BVA-10** | File upload size & MIME (`FR-06`) | BVA: `0 B` empty, `10 MB` PDF, `10.5 MB` PDF, `.exe` | Multipart upload to `/api/v1/files/upload` | Empty/`>10MB`/unsupported rejected `400`; valid `<=10MB` JPEG/PNG/PDF → `200`/`201` | Partial (`FileManagementAndVaultTest`) |
| **BB-BVA-11** | Video join window (`FR-10`, `UC-05`) | BVA: `-16 min`, `-15 min`, `+45 min`, `+46 min` around `slotAt` | `POST /api/v1/consultations/appointments/{id}/start` | `-16m`: rejected `400`; `-15m..+45m`: allowed; `+46m`: auto-expires (`EXPIRED`) | Verified (`ConsultationServiceTest`) |
| **BB-EP-12** | Appointment reschedule (`FR-17`) | Valid `BOOKED`/`CONFIRMED` + same-doctor future open slot vs invalid owner/status/past/hold | `PATCH /api/v1/appointments/{id}/reschedule` | Swaps slots atomically, increments `rescheduleCount`, resets status to `BOOKED`; rejects invalid owner/status/cross-doctor/held/past slots | Verified (`AppointmentServiceExtendedTest`, `ClinicControllersDelegationTest`) |

### 2.2 Decision Table Testing

#### Decision Table 1: Role-Based Access Control Matrix (`NFR-02`)

| Role \ Endpoint Group | `/api/v1/triage/*` | `/api/v1/appointments/{id}/check-in` | `/api/v1/doctors/me/*` | `/api/v1/prescriptions` (`POST`) | `/api/v1/pharmacy/orders/*` | `/api/v1/admin/*` |
|---|---|---|---|---|---|---|
| **Anonymous (no JWT)** | `401` | `401` | `401` | `401` | `401` | `401` |
| **`PATIENT`** | `200` | `200` (own) | `403` | `403` | `403` | `403` |
| **`DOCTOR` (`APPROVED`)** | `403` | `403` | `200` | `200` (own appt) | `403` | `403` |
| **`PHARMACIST`** | `403` | `403` | `403` | `403` | `200` | `403` |
| **`ADMIN`** | `403` | `403` | `403` | `403` | `403` | `200` |

#### Decision Table 2: Payment Verification & Booking Gate (`FR-04`, `FR-13`, `NFR-04`)

| Condition | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Valid HMAC-SHA256 (or dev test signature in test mode) | T | T | F | T | T |
| `razorpayPaymentId` unused by any other order | T | T | T | F | T |
| Order not previously `PAID` | T | F | T | T | T |
| Target slot/window unbooked & not held by another patient | T | — | — | — | F |
| **Expected Outcome** | `PAID` + `BOOKED` (`200/201`) | Idempotent `PAID` return (`200`) | `FAILED` (`400`) | Replay blocked `FAILED` (`400`) | `409 Conflict` on book |

---

## 3. Part B — Acceptance Level Test Cases (UAT)

All acceptance scenarios target end-to-end clinical and operational journeys on [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app) (and local equivalent).

| UAT ID | Linked UC / FR / US | Persona | End-to-End Acceptance Scenario | Pass Criteria | Execution Status |
|---|---|---|---|---|---|
| **UAT-01** | `UC-01`, `FR-01`, `FR-20`, `US-1.1`, `US-1.3` | Patient | Sign up with strong password → verify dashboard access → reload page → wait/simulate token refresh → test 6-digit OTP / instant password reset → log out. | User created, redirected to `/patient`, session persists across reload, OTP/reset updates password, `/auth/logout` revokes refresh token. | Automated (`AuthFlowIntegrationTest`, `PasswordResetOtpAndInstantTest`, `TC-AUTH-*`) + Live UAT |
| **UAT-02** | `UC-08`, `FR-15`, `US-1.2`, `US-5.5` | Doctor + Admin | Doctor registers with specialty & registration no (`PENDING`) → sees read-only pending banner on `/doctor/profile` → Admin approves (`APPROVED`) or suspends (`SUSPENDED`) → suspended doctor edits & re-applies → Admin approves → Doctor sets weekly 30-day schedule. | Doctor blocked from queue while `PENDING`/`SUSPENDED`; re-apply notifies admins (`SYSTEM`) and returns to `PENDING`; after approval doctor sets weekly 30-day schedule. | Automated (`ComprehensiveAuthSecurityTest`, `DoctorSuspendReapplyTest`) + Live UAT |
| **UAT-03** | `UC-02`, `UC-03`, `FR-03`, `FR-05`, `FR-07`, `US-3.1`–`3.3` | Patient | Click chest hotspot on `BodyMapHero` → complete 6-step triage with `chestPain=true` → observe `EMERGENCY` + `Call 108 / 112` prompt + DR-15 disclaimer → upload PDF attachment. | Urgency is never downgraded below `EMERGENCY`; attachment links to triage record; Cardiological doctors listed. | Automated (`TriageServiceTest`, `FileManagementAndVaultTest`) + Live UAT |
| **UAT-04** | `UC-04`, `FR-04`, `FR-13`, `FR-21`, `NFR-03` | 2 Patients | Two patients attempt to hold/book the same slot simultaneously; Patient A pays via Razorpay test mode (`PULSE50`). | Patient A gets 600s hold & `BOOKED` appointment + PDF receipt + outbox audit trail; Patient B gets `409 Conflict`. | Automated (`BookingPaymentGateTest`, `PaymentFlowIntegrationTest`) + Live UAT |
| **UAT-05** | `UC-10`, `US-6.10`–`6.11` | Patient + Doctor | Within check-in window (or via Early Invitation), Patient checks in → Doctor sees `WAITING` patient on `/doctor` queue, runs AI Queue Advisor, clicks `Claim`, triggers `CALL_INVITATION` notification. | Patient receives in-app notification & audio chime within 8s poll; `queueStatus` progresses `WAITING -> DOCTOR_READY`. | Live UAT |
| **UAT-06** | `UC-05`, `FR-10`, `FR-11`, `DR-09`, `DR-15`, `US-4.1`–`4.4` | Patient + Doctor | Both join `/consultation/:appointmentId` → acknowledge blocking `DR-09` recording/transcription consent gate → WebRTC peer connection establishes (or canvas fallback if no camera) → exchange chat & speech dialogue → Doctor enters clinical notes & clicks End Consultation. | Media/STT stay blocked until `"I Agree & Join Consultation"`; 5-section LangGraph summary renders; clinician notes override AI text; appointment transitions to `COMPLETED`. | Automated (`ConsultationServiceTest`, `ConsultationAiSummaryPrecedenceTest`, `tests/ui/videoConsultationConsent.test.tsx`) + Live UAT |
| **UAT-07** | `UC-06`, `FR-16`, `DR-03`, `US-3.5`–`3.7` | Doctor + Patient | Doctor creates Rx draft → adds medication → signs Rx → Patient downloads PDF → Doctor voids signed Rx with reason and issues corrected draft. | Original Rx stays immutable; new `VOIDED` row references `voidOf`; patient sees both and downloads valid PDF. | Automated (`PrescriptionLifecycleTest`, `PrescriptionPdfServiceTest`) |
| **UAT-08** | `UC-07`, `FR-14`, `US-5.3` | Patient | Patient opens `CancelRefundModal` on `BOOKED` appointment, previews refund tier (`100%`/`50%`/`25%`/`0%`), confirms cancellation. | Appointment becomes `CANCELLED`, slot frees (`booked=false`) for rebooking, `PaymentRefund` row recorded. | Automated (`RefundServiceTest`, `CancelAndRebookSlotTest`) |
| **UAT-09** | `UC-11`, `FR-12`, `US-4.5`–`4.6` | Patient + Pharmacist | Patient browses `/store`, adds medicines to `/cart`, completes `/checkout`, downloads tax invoice PDF on `/orders/pharmacy`; Pharmacist transitions legacy Rx order `NEW -> DISPENSED -> PICKED_UP` on `/pharmacy`. | Cart clears, medicine stock decrements (`PharmacyCommerceIntegrationTest`), invoice PDF opens, order status updates. | Automated (`PharmacyCommerceIntegrationTest`, `PharmacyInvoicePdfServiceTest`) |
| **UAT-10** | `UC-09`, `FR-02`, `FR-19` | Patient | Patient updates health profile (`/profile`), uploads medical report to `/patient/records`, inspects timeline `/history`, exports GDPR JSON (`/api/v1/compliance/export`). | Profile persists, vault document previews/deletes cleanly, GDPR export returns full JSON archive. | Automated (`FileManagementAndVaultTest`, `ConsultationControllerSecurityTest`) |
| **UAT-11** | `UC-08`, `FR-15`, `US-5.4` | Admin | Admin inspects KPIs on `/admin`, views 6M revenue/cancellation charts on Analytics tab, exports Appointments & Transactions CSVs. | KPIs match DB counts, CSV downloads with UTF-8 BOM and formula-injection escaping. | Automated (`AdminAnalyticsAndExportTest`) |
| **UAT-12** | `UC-12` | Guest / Patient | User opens floating `ChatWidget`, asks about booking policy, live doctor fees/medicines, and chest-pain emergency; submits thumbs-up feedback. | Streaming SSE answer via `/ai/chatbot/stream` (`apps/ai-service`) or `apps/chatbot` shows citations, emergency numbers, and safely blocks prompt injections. | Automated (`apps/ai-service/test_chatbot.py` + `apps/chatbot/backend/tests/` — 105 tests; `EVALUATION_REPORT.md` — 71/71) |

