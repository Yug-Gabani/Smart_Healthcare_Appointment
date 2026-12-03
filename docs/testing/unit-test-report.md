# Unit & Automated Test Report — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Verified Run Date:** December 3, 2026  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Execution Summary (Verified Locally Dec 3, 2026)

| Component | Test / Check Framework | Executed | Passed | Failed / Errors | Skipped | Coverage | Runtime | Command |
|---|---|---:|---:|---:|---:|---:|---|---|
| **Backend (`apps/backend`)** | JUnit 5 + Spring Boot Test + Mockito + MockMvc (H2) + JaCoCo `0.8.12` | **283** (across **73** classes) | **283** | 0 / 0 | **0** | **100.00%** (`7,519 / 7,519` lines · `3,577 / 3,577` branches) | **47.0–59.6 s** *(Maven clean test)* | `cd apps/backend && ./mvnw -B -o -Daether.syncContext.named.factory=noop clean test` |
| **AI Service (`apps/ai-service`)** | PyTest + `coverage.py` | **26** (`11` + `3` + `6` + `6` summary) | **26** | 0 / 0 | 0 | **100.00%** (`1,112 / 1,112` prod stmts · `346 / 346` branches) | **2.24 s** *(w/ branch cov)* | `cd apps/ai-service && pytest -q --cov=. --cov-branch` |
| **Frontend (`apps/frontend`)** | Node native `--test` + Vitest (`@testing-library/react`) + `tsc`/`vite build` + `oxlint` | **22** TS unit (`9` suites) + **20** UI (`4` files) + Build + **94** files linted | **42 / 42** (`0` lint errors) | 0 / 0 | 0 | **100.00%** across 10 core TS modules (`1,905/1,905` lines · `481/481` branches · `175/175` funcs) | **690 ms** unit · **1.68 s** UI · **417 ms** build · **178 ms** lint | `cd apps/frontend && npm test && npm run test:ui && npm run lint && npm run build` |
| **Chatbot (`apps/chatbot`)** | PyTest (`27` test files) + `coverage.py` | **266** | **266** | 0 / 0 | 0 | **100.00%** (`2,716 / 2,716` stmts · `822 / 822` branches across all 57 modules) | **12.26 s** *(w/ branch cov)* | `cd apps/chatbot && ./venv/bin/python -m pytest -q --cov=backend/app --cov-branch` |
| **Combined Verified Tests** | Backend + AI Service + Frontend + Chatbot | **617** | **617** | **0 / 0** | **0** | **100.00%** (`13,252 / 13,252` prod lines/stmts · `100.00%` branches) | **~75 s** | All 5 automated suites executed locally |

---

## 2. Live Code Coverage (JaCoCo `0.8.12` + `coverage.py` + Node V8, Dec 3, 2026)

`jacoco-maven-plugin:0.8.12` (`prepare-agent` + `report`) is wired into `apps/backend/pom.xml` (`@{argLine}` forwarded to `maven-surefire-plugin`), generating `target/jacoco.exec` and `target/site/jacoco/index.html` on every test run.

### 2.1 Aggregate Backend Coverage

| Scope | Classes | Line Coverage | Instruction Coverage | Branch Coverage | Method Coverage |
|---|---:|---:|---:|---:|---:|
| **Business Logic** *(excl. `.entity`, `.dto`, `.config`, `.seed`, `HealthcareApplication`)* | — | **100.00%** (`6,510 / 6,510`) | **100.00%** (`32,420 / 32,420`) | **100.00%** (`3,188 / 3,188`) | **100.00%** (`784 / 784`) |
| **All Compiled Backend Classes** | **257** *(bundle)* | **100.00%** (`7,519 / 7,519`) | **100.00%** (`39,499 / 39,499`) | **100.00%** (`3,577 / 3,577`) | **100.00%** (`1,072 / 1,072`) |

### 2.2 AI Service (`apps/ai-service`) Coverage (`100.00%` Statement & Branch Coverage)

| Python Module | Covered / Total Statements | Branch Coverage | Statement Coverage |
|---|---:|---:|---:|
| `graph.py` | `449 / 449` | **100.00%** (`154 / 154`) | **100.00%** |
| `chatbot.py` | `238 / 238` | **100.00%** (`78 / 78`) | **100.00%** |
| `history_summary.py` | `109 / 109` | **100.00%** (`28 / 28`) | **100.00%** |
| `triage.py` | `106 / 106` | **100.00%** (`30 / 30`) | **100.00%** |
| `queue_advisor.py` | `93 / 93` | **100.00%** (`26 / 26`) | **100.00%** |
| `main.py` | `70 / 70` | **100.00%** (`2 / 2`) | **100.00%** |
| `llm_factory.py` | `47 / 47` | **100.00%** (`28 / 28`) | **100.00%** |
| **Total AI Service (Prod Modules)** | **`1,112 / 1,112`** | **100.00%** (`346 / 346`) | **100.00%** |

### 2.3 Backend Domain Package & Service Highlights (`100.00%` Across All Packages)

| Package Group / Component | Line Coverage | Branch Coverage | Notes |
|---|---:|---:|---|
| **`user`** (`211/211`) | **100.00%** | **100.00%** (`50/50`) | `ComplianceService`, `PatientProfileController`, `ComplianceController` |
| **`common`** (`54/54`) | **100.00%** | **100.00%** (`2/2`) | `GlobalExceptionHandler`, `RateLimitExceededException`, `PingController` |
| **`notification`** (`64/64`) | **100.00%** | **100.00%** (`14/14`) | `NotificationController`, `UserNotificationService` |
| **`config`** (`175/175`) | **100.00%** | **100.00%** (`76/76`) | `HttpsEmailService`, `RedisConfig`, `CloudinaryConfig`, `CorsConfig`, `MailConfig`, `JwtProperties`, `SecurityConfig` |
| **`pharmacy`** (`713/713`) | **100.00%** | **100.00%** (`216/216`) | `PharmacyInvoicePdfService`, `PharmacyOrderService`, `PharmacyCartService`, `MedicineService`, `PharmacyCommerceOrderService` |
| **`clinic`** (`3,878/3,878`) | **100.00%** | **100.00%** (`2,073/2,073`) | `SlotGeneratorService`, `DoctorService`, `DoctorProfileService`, `ClinicSeedRunner`, `AppointmentService`, `ConsultationService`, `PatientHistorySummaryService`, `RedisSlotReservationService`, `AdminExportService`, `AdminDashboardService`, `PrescriptionService`, `TriageService`, `PrescriptionPdfService`, `FileStorageService`, `DoctorReviewService`, `EarlyInvitationService`, `QueueManagerService`, `QueueEmailService` |
| **`payment`** (`1,821/1,821`) | **100.00%** | **100.00%** (`908/908`) | `RefundService`, `PaymentReceiptEmailService`, `PdfReceiptGeneratorService`, `PaymentTestbenchController`, `MinioStorageService`, `OutboxPublisherService`, `OutboxEventService`, `WhatsAppNotificationService`, `PaymentService`, `KafkaPaymentConfig` |
| **`auth`** (`596/596`) | **100.00%** | **100.00%** (`238/238`) | `AuthController`, `AuthRateLimitService`, `JwtService`, `PasswordResetService`, `AuthService`, `AuthEmailService` (`DEFECT-01`–`05` fixed & verified) |
| **`root`** (`7/7`) | **100.00%** | — | `HealthcareApplication` |

### 2.4 Remaining Repository-Wide Coverage Gaps (Tracked in [known-gaps.md](../known-gaps.md))
All four subsystems — **`apps/backend`** (`7,519/7,519` lines, `3,577/3,577` branches), **`apps/chatbot`** (`2,716/2,716` statements, `822/822` branches), **`apps/ai-service`** (`1,112/1,112` prod statements, `346/346` branches), and **`apps/frontend`** 10 core TypeScript modules (`1,905/1,905` lines, `481/481` branches, `175/175` functions; `22/22` passing tests) — reach **`100.00%`** executed coverage. Additionally, `apps/frontend` React UI views have **`20/20`** passing Vitest (`@testing-library/react`) component tests across 4 files plus a Playwright E2E spec (`tests/e2e/pulsecare.spec.ts`). The remaining coverage gap is:
1. **Frontend React UI Coverage Measurement (`apps/frontend/src/components/*.tsx`):** While 20 component tests pass via `npm run test:ui`, full V8/Istanbul line-coverage instrumentation across every `.tsx` page/component and a live Playwright execution against a running stack remain tracked in [known-gaps.md](../known-gaps.md).

---

## 3. Complete Backend Test Suite Breakdown (73 Classes, 283 `@Test` Methods)

### 3.1 Authentication, Security & User Compliance (11 Classes · 68 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `auth.ComprehensiveAuthSecurityTest` | **28** | Ordered security matrix (`TC-AUTH-01`–`28`): Patient/Doctor registration, `ADMIN` self-reg block (`400`), duplicate email (`409`), SQL injection (`' OR '1'='1`), disabled user (`401`), JWT tampering (`401`), refresh token rotation & replay block, anti-enumeration password reset (`200`/`400`), cross-role RBAC (`403`). |
| `auth.AuthFlowIntegrationTest` | **10** | Full MockMvc register → `/me` → login → refresh rotation → logout revocation, weak password & invalid phone rejection. |
| `auth.AuthDefectsAndEdgeCasesTest` | **5** | **Now enabled & passing (5/5):** blocks `PHARMACIST` & `STAFF` public self-signup (`DEFECT-01/02`), enforces weak-password & phone format rules (`DEFECT-03/04`), and enforces `429 Too Many Requests` brute-force login throttling (`DEFECT-05`). |
| `auth.AuthRateLimitIntegrationTest` | **6** | `AuthRateLimitService` account lockout (`429` + `Retry-After`), password reset rate limiting, and IP/email counter isolation. |
| `auth.service.JwtServiceTest` | **4** | Token generation/parsing round-trip, tampered signature & wrong-secret rejection, `JwtProperties` secret length validation. |
| `auth.service.AuthPrincipalOutboxAndPrescriptionExtendedTest` | **4** | `AppUserPrincipal` flags, `CustomUserDetailsService` lookup/missing throw, `OutboxEventService` serialization failure, `FileController` stream fallback, `PrescriptionService` draft visibility, live `RefundService` paths. |
| `auth.service.PasswordResetAndProfileControllerTest` | **3** | Password reset token request/confirm flow, `PatientProfileController` delegation, `GlobalExceptionHandler` `RateLimitExceededException` (`429` + `Retry-After`). |
| `auth.service.AuthRateLimitAndMainV2CoverageTest` | **3** | `AuthRateLimitService` Redis + in-memory eviction fallback, `AuthEmailService` OTP SMTP/fallback, `PasswordResetService` OTP/instant reset edges, `AuthController` IP extraction, `SlotGeneratorService`, `DoctorProfileService`, `DoctorService`, and `ClinicSeedRunner` branch sweeps. |
| `auth.service.AuthAndQueueEmailServiceTest` | **2** | HTML password reset email (`AuthEmailService`) & `QueueEmailService` early-invitation / check-in email dispatch + no-mail fallback. |
| `auth.PasswordResetOtpAndInstantTest` | **2** | 6-digit password reset OTP verification flow and instant password reset endpoints. |
| `user.service.ComplianceServiceTest` | **1** | GDPR compliance JSON export & anonymization edge paths. |

### 3.2 Clinical, Scheduling, Triage, Video, Seeders & Prescriptions (37 Classes · 135 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `clinic.ConsultationServiceTest` | **14** | Video room creation, in-person rejection, WebRTC signal push/poll filtering, `-15m..+45m` activation window, `+45m` auto-expiry, concurrent session race, AI fallback summary, GDPR export. |
| `clinic.DoctorSlotManagementTest` | **13** | Ad-hoc slot creation, duplicate `409`, leave-date slot conflict, overlapping leave/booked `409`, unbooked/soft-deactivated vs booked slot deletion, cross-doctor isolation, weekly regeneration. |
| `clinic.AppointmentActionTest` | **12** | `ACCEPT`, `COMPLETE`, `NO_SHOW`, `OVERRIDE_URGENCY` (requires reason), illegal transition rejection, IDOR blocking, `COMPLETE` closing open video sessions. |
| `clinic.PrescriptionLifecycleTest` | **12** | `DRAFT` create/edit/delete, `SIGNED` immutability (`DR-03`), empty-Rx sign block, `VOIDED` new-row copy via `void_of` + re-issue draft, cross-doctor/cross-patient denial. |
| `clinic.service.TriageServiceTest` | **6** | `MockRestServiceServer` AI assessment, unreachable AI rule fallback (`aiPowered=false`), chest pain / SOB / `painLevel>=8` / red-flag keyword `EMERGENCY` upgrades, `fever`/`pain>=5`/`duration>=3` `URGENT` upgrades. |
| `clinic.BookingPaymentGateTest` | **5** | Enforces `app.booking.require-paid-order=true`: rejects missing/unpaid/wrong-patient/already-linked `PaymentOrder`, links slot + `AppointmentWindow` on valid `PAID` order. |
| `clinic.FileManagementAndVaultTest` | **5** | `BLOOD_REPORT`/`MRI`/`XRAY` uploads, patient/doctor vault isolation (`AccessDeniedException`), attending doctor access, deletion. |
| `clinic.seed.ClinicSeedAndStorageExtendedTest` | **5** | `AdminSeedRunner`, `PharmacistSeedRunner`, `HospitalCsvLoader`, `ClinicSeedRunner`, `FileStorageService` Cloudinary/error paths, `MinioStorageService` (`100%`), `WhatsAppNotificationService` (`97.5%`). |
| `clinic.service.ClinicAndPaymentRemainingEdgesTest` | **5** | `KafkaPaymentConfig`/`RedisConfig`/`CloudinaryConfig`, entities/DTOs, `PatientHistorySummaryService` AI `RestClient`, `ConsultationService` Redis dialogue/race guards, `AppointmentService` state checks, `PaymentService`, `RefundService`, `PharmacyCommerceOrderService` edge sweep. |
| `clinic.AdminAnalyticsAndExportTest` | **3** | Non-admin `403`, `/api/v1/admin/analytics` 6-month aggregations, streaming CSV exports (210+ rows, UTF-8 BOM, CSV formula-injection escaping). |
| `clinic.NewDoctorHasNoDefaultSlotsTest` | **3** | Ensures new doctors without schedule templates start with zero slots and safe no-op replenishment. |
| `clinic.PrescriptionPdfServiceTest` | **3** | OpenPDF generation (`%PDF-`) for `SIGNED`, `DRAFT`, and `VOIDED` prescriptions. |
| `clinic.service.ConsultationAiSummaryPrecedenceTest` | **3** | `MockRestServiceServer` verifies clinician fields override conflicting AI `/summarize-consultation` outputs + deterministic transcript cleanup fallback. |
| `clinic.service.PharmacyOrderServiceTest` | **3** | Legacy Rx pharmacy order creation, status transitions (`NEW -> DISPENSED -> PICKED_UP`), ownership validation. |
| `clinic.ConsultationControllerSecurityTest` | **2** | Unauthenticated `401`, IDOR/patient `403` on `/end`, `END_CALL` spoof rejection, GDPR compliance export. |
| `clinic.ConsultationSignalingRedisTest` | **2** | Mockito verification of Redis `ZSet` + Lua monotonic signaling (`180s` TTL) and fallback to in-memory room queues. |
| `clinic.DoctorScheduleAndLeaveTest` | **2** | Weekly template saving + 30-day forward slot generation; leave creation/deletion slot suppression & restoration. |
| `clinic.DoctorSuspendReapplyTest` | **2** | Suspended/rejected doctor resubmission workflow & admin system notifications. |
| `clinic.PatientHistorySummaryTest` | **2** | Pre-visit history brief aggregation (visits, meds, questionnaires, allergies) + unassigned doctor/patient `403` isolation. |
| `clinic.service.AppointmentServiceExtendedTest` | **2** | `reschedule()` slot-swap & reschedule limit checks, `bookFollowUp()` linkage, patient/doctor views, cancel w/o `RefundService`. |
| `clinic.service.DoctorProfileAndFileStorageTest` | **2** | Doctor profile updates (`ResourceNotFoundException` on missing profile), local disk file storage & cleanup. |
| `clinic.service.DoctorReviewServiceTest` | **2** | Verified review creation, average rating recomputation, duplicate/uncompleted appointment rejection. |
| `clinic.service.EarlyInvitationServiceTest` | **2** | Early check-in invitations, expiry/response transitions. |
| `clinic.service.FinalBackendLineBranchSweep2Test` | **2** | Deep branch sweep across `AppointmentService`, `ConsultationService`, `DoctorProfileService`, `AdminDashboardService`, `AdminExportService`, `PrescriptionService`, `FileStorageService`, `UserNotificationService`, `HospitalCsvLoader`. |
| `clinic.service.FinalBackendLineBranchSweep3Test` | **2** | Final branch/line sweep covering `PaymentService`, `WhatsAppNotificationService` (mocked `HttpClient`), `PaymentReceiptEmailService`, `RefundService`, `AppointmentService`, `ConsultationService`, `PatientHistorySummaryService`, `AdminExportService`, `RedisSlotReservationService`, `FileStorageService`, `PrescriptionPdfService`, `PharmacyCommerceOrderService`, `PharmacyInvoicePdfService`. |
| `clinic.service.FinalBackendLineBranchSweep4Test` | **2** | Exhaustive branch/line coverage across `AppointmentService` (booking, reschedule, follow-up, auto-expiry, action transitions), `ConsultationService`, `PatientHistorySummaryService`, `PrescriptionService`, `PrescriptionPdfService`, `DoctorService`, `DoctorProfileService`, `DoctorReviewService`, `EarlyInvitationService`, `QueueManagerService`, `AdminDashboardService`, `AdminExportService`, `PharmacyOrderService`, `QueueEmailService`, `FileController`, `PatientProfileController`, `ComplianceService`, and `ClinicSeedRunner`. |
| `clinic.service.FinalBackendLineBranchSweep6Test` | **2** | Residual null/edge branch closure across `PatientProfileController`, `FileController`, `ComplianceService`, `AppointmentService`, `ConsultationService`, `RedisSlotReservationService`, `PrescriptionService`, `PaymentService`, `PaymentReceiptEmailService`, `WhatsAppNotificationService`, `RefundService`, `PharmacyCommerceOrderService`, and `AuthEmailService`. |
| `clinic.service.FinalClinicConsultationAndHistoryBranchSweepTest` | **3** | Branch & lambda sweep for `ConsultationService`, `PatientHistorySummaryService` (`MockRestServiceServer`), and `AppointmentService`. |
| `clinic.service.FinalClinicServicesBranchSweepTest` | **3** | Branch sweep across `AdminDashboardService`, `AdminExportService`, `PrescriptionService`, `PrescriptionPdfService`, `QueueManagerService`, `QueueEmailService`, `EarlyInvitationService`, `DoctorService`, `DoctorProfileService`, `DoctorReviewService`, `FileStorageService`, `FileController`, `HospitalService`, `TriageService`, `RedisSlotReservationService`, `UserNotificationService`, `SlotGeneratorService`, `AdminDoctorService`, and `AppointmentLifecycleScheduler`. |
| `clinic.service.HospitalAndDoctorServiceTest` | **2** | Public hospital filtering & doctor directory queries. |
| `clinic.service.QueueManagerServiceTest` | **2** | Live queue check-in, deterministic triage urgency priority fallback, doctor claim flow. |
| `clinic.CancelAndRebookSlotTest` | **1** | Regression test confirming cancelled slots can be rebooked cleanly while preserving cancelled audit history (`V30_2`). |
| `clinic.controller.ClinicControllersDelegationTest` | **1** | Direct delegation coverage across clinic REST controllers. |
| `clinic.seed.FinalSeedCsvAndBranchSweepTest` | **2** | CSV sentinel filtering (`toHospital`/`cleanOrNull`) & `ClinicSeedRunner` existing-doctor backfill branches. |
| `clinic.service.AdminDashboardServiceUnitTest` | **1** | Admin KPI aggregation, top-doctor & refund totals. |
| `clinic.service.AdminDoctorServiceTest` | **1** | Admin approve/reject doctor onboarding status transitions. |
| `clinic.service.RedisSlotReservationServiceUnitTest` | **1** | Redis hold acquire, owner renewal, collision detection, purge & release unit scenarios. |

### 3.3 Payments, Refunds, HTTPS Email & Pharmacy Commerce (18 Classes · 55 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `payment.PaymentServiceTest` | **7** | HMAC-SHA256 calculation, valid verify, tampered signature (`FAILED`), live-mode sandbox bypass rejection, cross-order `paymentId` replay detection, idempotent `PAID` return. |
| `payment.RefundServiceTest` | **7** | 4-tier refund computation (`>=24h` 100%, `12–24h` 50%, `6–12h` 25%, `<6h` 0%) + `FREE_CONSULTATION`, `getRefundPreview`, slot release & `PaymentRefund` creation. |
| `config.HttpsEmailServiceTest` | **4** | `HttpsEmailService` Brevo/Resend HTTPS API dispatch, failover, error codes (`<200`/`>=300`), attachment guards, and `AuthEmailService`/`QueueEmailService`/`PaymentReceiptEmailService` HTTPS fallbacks. |
| `payment.config.KafkaPaymentConfigTest` | **4** | Kafka topic, DLQ, and retry resolver configuration & error handling. |
| `payment.service.PaymentAndPdfMutationHardeningTest` | **4** | Mutation-hardening assertions across `PaymentService` and `PdfReceiptGeneratorService`. |
| `pharmacy.PharmacyCommerceIntegrationTest` | **4** | Medicine catalog filtering, cart math & stock limits, prescription validation at checkout, checkout → verify → stock decrement (`100 -> 97`) → idempotency → cross-patient denial. |
| `payment.PaymentTestbenchControllerTest` | **3** | `/simulate-payment`, `/all-apis-check`, HTML `/ui` endpoints. |
| `payment.WhatsAppNotificationServiceTest` | **3** | E.164 `+91` phone normalization, SMS/WhatsApp provider fallback, and safe `false` skip when disabled. |
| `pharmacy.PharmacyExtendedCoverageTest` | **3** | Pharmacy controllers, `MedicineService`, `PharmacyCartService` error/edge branches & `PharmacyCommerceOrderService` live HMAC + cart clearing. |
| `payment.service.FinalPaymentAndMessagingBranchSweepTest` | **3** | Mocked `HttpClient` coverage for `WhatsAppNotificationService` (`Meta`/`Twilio`/template/fallback) & `MinioStorageService`, plus `PaymentService`, `PaymentReceiptEmailService`, `OutboxPublisherService`, `RefundService`, and `PaymentController`/`PaymentTestbenchController` edge paths. |
| `payment.FinalBackendLineBranchSweep1Test` | **2** | `PaymentTestbenchController.simulatePayment`, `MailConfig`/`JwtProperties`, `AuthEmailService`/`QueueEmailService`, `AuthRateLimitService`, `GlobalExceptionHandler`, `ComplianceController`, `ConsultationController`, `RefundService`, entity lifecycle hooks. |
| `payment.FinalBackendLineBranchSweep5Test` | **2** | Comprehensive payment/auth branch sweep covering `PaymentService` (`RazorpayClient` SDK order/fallback, test prefixes, Kafka/outbox), `PdfReceiptGeneratorService`, `PharmacyInvoicePdfService`, `WhatsAppNotificationService`, `PaymentReceiptEmailService`, `PaymentTestbenchController`, `OutboxPublisherService`, `RefundService`, `PharmacyCommerceOrderService`, `AuthService`, `PasswordResetService`, `AuthEmailService`, and `HealthcareApplication` Flyway strategy. |
| `pharmacy.FinalPharmacyAndAuthBranchSweepTest` | **2** | Edge & branch sweep for `PharmacyCommerceOrderService`, `PharmacyCartService`, `MedicineService`, `PharmacyOrderService`, `PharmacyInvoicePdfService`, `AuthService`, `AuthEmailService`, `PasswordResetService`, `AuthController`, and `PatientProfileController`. |
| `payment.PdfReceiptGeneratorServiceTest` | **2** | Medical PDF receipt generation for normal and null-field payloads. |
| `payment.service.PaymentExtendedAndEmailTest` | **2** | `PaymentController` refund/status endpoints & `PaymentReceiptEmailService` receipt/cancellation formatting + DLQ audit log. |
| `payment.PaymentFlowIntegrationTest` | **1** | End-to-end `create-order` → HMAC `verify` → outbox/direct fallback → idempotent verify → PDF receipt → `/orders`. |
| `payment.service.OutboxPublisherServiceTest` | **1** | Outbox polling, retry exhaustion → `DLQ` audit log, and Kafka outage fallback. |
| `pharmacy.PharmacyInvoicePdfServiceTest` | **1** | OpenPDF tax invoice generation for multi-item `PharmacyCommerceOrder`. |

### 3.4 Notifications & Cross-Domain Hardening / Branch Sweeps (7 Classes · 25 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `MutationHardeningPitestTest` | **8** | PITest mutation-hardening assertions across auth, triage, appointment, prescription, consultation, payment, and refund boundary logic. |
| `FinalGapClosure100PercentTest` | **4** | Final 100.00% JaCoCo line & branch closure across `PaymentReceiptEmailService`, `PasswordResetService`, `DoctorService`, and `PaymentTestbenchController`. |
| `FinalRemaining100PercentSweepTest` | **4** | Line & branch sweep across `AppointmentService`, `PaymentService`, `HospitalCsvLoader`, `WhatsAppNotificationService`, `AuthEmailService`, `PasswordResetService`, `AuthRateLimitService`, `ConsultationService`, and `HealthcareApplication`. |
| `notification.NotificationControllerTest` | **3** | `CALL_INVITATION` emission on consultation start, single/bulk mark-read, cross-user `AccessDeniedException`. |
| `FinalRemainingCompoundBranchSweepTest` | **3** | Compound boolean short-circuit (`null` vs blank vs valid) & fallback branch sweep across payment, messaging, email, pharmacy, consultation, history, queue, file storage, scheduler, and controllers. |
| `FinalEntityDtoConfigAndSmallBranchSweepTest` | **2** | `@PrePersist`/`@PreUpdate` entity lifecycle hooks across all JPA entities, DTO converters, `JwtProperties`/`MailConfig`, `JwtAuthenticationFilter`, and `KafkaPaymentConfig` DLQ destination resolver. |
| `HealthcareApplicationTests` | **1** | Full Spring Boot application context smoke load against H2 (`test` profile). |

*(Verified Surefire sum across all **73** `TEST-*.xml` reports: `11` Auth/Compliance [`68`] + `37` Clinical/Triage/Rx/Seed [`135`] + `18` Payments/HTTPS/Pharmacy [`55`] + `7` Notifications/Cross-Domain Sweeps [`25`] = **73 classes, 283 passing tests, 0 skipped**.)*

---

## 4. AI Service, Frontend & Chatbot Automated Test Suites

### 4.1 `apps/ai-service/` (`26/26` Passed · `100.00%` Statement & Branch Coverage)
- **`test_consultation_summary.py` (`6/6` passed):** Clinician field precedence, no fabricated vitals on blank inputs, transcript cleanup, map-reduce summarization, `_parse_summary_response` validation, and invalid-JSON retry recovery.
- **`test_ai_service_all.py` (`11/11` passed):** `llm_factory`, `triage`, `queue_advisor`, `history_summary`, `graph`, `main.py` FastAPI routes & `__main__`, plus full `chatbot.py` session/live-DB/LLM/streaming/feedback/clear-session sweep.
- **`test_chatbot.py` (`3/3` passed):** `/chatbot/message` memory & citations, emergency detection, SSE `/chatbot/stream` & `/chatbot/feedback`.
- **`test_chatbot` / `triage` / `graph` coverage:** Covers `1,112 / 1,112` production statements (`100.00%`) and `346 / 346` production branches (`100.00%`).

### 4.2 `apps/frontend/tests/` (`22/22` Unit + `20/20` UI Passed · `100.00%` Core TS Coverage)
- **Node Unit Suite (`npm test`, `22/22` passed across `9` suites):** Verifies `api.ts`, `chatbotApi.ts`, `bookingDraft.ts`, `appointmentStatus.ts`, `doctorInitials.ts`, `passwordValidator.ts`, `phoneValidator.ts`, `pharmacyCartUtils.ts`, `animations.ts`, `motion/presets.ts`, and `import.meta.env` resolution (`100.00%` line `1,905/1,905`, `100.00%` branch `481/481`, and `100.00%` function `175/175` coverage across all 10 modules).
- **Vitest + React Testing Library (`npm run test:ui`, `20/20` passed across `4` files):** `authAndModals.test.tsx`, `chatbotAndApp.test.tsx`, `coreComponents.test.tsx`, and `modalsAndHeader.test.tsx`.
- **Playwright E2E (`tests/e2e/pulsecare.spec.ts`):** End-to-end browser spec configured in `playwright.config.ts`.

### 4.3 `apps/chatbot/backend/tests/` (`266/266` Passed · `100.00%` Statement & Branch Coverage)
Executed via `./venv/bin/python -m pytest -q --cov=backend/app --cov-branch`:
- Covers input injection/PII guards, emergency detector, 10-node workflow, intent routing & Hinglish follow-up, hybrid RAG & CRAG isolation, grounded answer generation & price checks, RBAC tools, session/memory privacy, FastAPI/SSE streaming, LLM timeouts, document upload/deletion, database migration/init, `test_history_summary.py`, and exhaustive mutation-hardening & branch closure suites (**2,716 / 2,716** statements and **822 / 822** branches across all 57 modules).

---

## 5. CI Integration & White-Box Analysis

- **GitHub Actions (`.github/workflows/ci.yml`):** Runs on every PR and push to `main_v2`/`main` with three jobs: `backend` (`mvn -B -ntp test`), `frontend` (`npm run build`), and `ai-service` (`python -m compileall`, `import main`, `pytest`).
- **White-Box Basis-Path & CFG Analysis:** Detailed control-flow graphs, cyclomatic complexity $V(G)$, and branch test cases are documented in [white-box-test-report.md](white-box-test-report.md).
