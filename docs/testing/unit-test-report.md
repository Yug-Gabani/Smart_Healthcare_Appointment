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
| **Backend (`apps/backend`)** | JUnit 5 + Spring Boot Test + Mockito + MockMvc (H2) + JaCoCo `0.8.12` | **257** (across **68** classes) | **257** | 0 / 0 | **0** | **100.0%** (`6,887 / 6,887` lines · `3,137 / 3,137` branches) | **39.57 s** *(Surefire test sum)* | `cd apps/backend && ./mvnw -B -o -Daether.syncContext.named.factory=noop clean test` |
| **AI Service (`apps/ai-service`)** | PyTest + `coverage.py` | **56** (`11` + `3` + `5` + `37` hardening) | **56** | 0 / 0 | 0 | **100.0%** (`1,043 / 1,043` stmts) | **1.19 s** (`2.01 s` w/ cov) | `cd apps/ai-service && pytest -q` |
| **Frontend (`apps/frontend`)** | Node native `--test` (`--experimental-test-coverage`) + `tsc`/`vite build` + `oxlint` | **21** (across **8** suites) + Build + **82** files linted | **21** (0 lint errors) | 0 / 0 | 0 | **100.0%** across 9 core TS modules *(TSX UI untested)* | **1.13 s** (`409 ms` build + `176 ms` lint) | `cd apps/frontend && npm test && npm run build && npm run lint` |
| **Chatbot (`apps/chatbot`)** | PyTest (`16` test files + `test_history_summary.py`) + `coverage.py` | **105** | **105** | 0 / 0 | 0 | **78%** (`2,114 / 2,720` stmts; 21 files at 100%) | **4.59 s** (`7.02 s` w/ cov) | `cd apps/chatbot && ./venv/bin/python -m pytest -q` |
| **Combined Verified Tests** | Backend + AI Service + Frontend + Chatbot | **439** | **439** | **0 / 0** | **0** | **100.0%** Backend & AI Service | **~46.5 s** | All 4 subsystem suites executed locally |

---

## 2. Live Code Coverage (JaCoCo `0.8.12` + `coverage.py` + Node V8, Dec 3, 2026)

`jacoco-maven-plugin:0.8.12` (`prepare-agent` + `report`) is wired into `apps/backend/pom.xml` (`@{argLine}` forwarded to `maven-surefire-plugin`), generating `target/jacoco.exec` and `target/site/jacoco/index.html` on every test run.

### 2.1 Aggregate Backend Coverage

| Scope | Classes | Line Coverage | Instruction Coverage | Branch Coverage | Method Coverage |
|---|---:|---:|---:|---:|---:|
| **Business Logic** *(excl. `.entity`, `.dto`, `.config`, `.seed`, `HealthcareApplication`)* | **130** *(nested + inner)* | **100.0%** (`6,087 / 6,087`) | **100.0%** (`30,320 / 30,320`) | **100.0%** (`2,922 / 2,922`) | **100.0%** (`749 / 749`) |
| **All Compiled Backend Classes** | **252** *(bundle)* | **100.0%** (`6,887 / 6,887`) | **100.0%** (`36,313 / 36,313`) | **100.0%** (`3,137 / 3,137`) | **100.0%** (`1,016 / 1,016`) |

### 2.2 AI Service (`apps/ai-service`) Coverage (`100.0%` Statement Coverage)

| Python Module | Covered / Total Statements | Statement Coverage |
|---|---:|---:|
| `graph.py` | `380 / 380` | **100.0%** |
| `chatbot.py` | `238 / 238` | **100.0%** |
| `history_summary.py` | `109 / 109` | **100.0%** |
| `triage.py` | `106 / 106` | **100.0%** |
| `queue_advisor.py` | `93 / 93` | **100.0%** |
| `main.py` | `70 / 70` | **100.0%** |
| `llm_factory.py` | `47 / 47` | **100.0%** |
| **Total AI Service** | **`1,043 / 1,043`** | **100.0%** |

### 2.3 Backend Domain Package & Service Highlights (`100.0%` Across All Packages)

| Package Group / Component | Line Coverage | Branch Coverage | Notes |
|---|---:|---:|---|
| **`user`** (`211/211`) | **100.0%** | **100.0%** (`50/50`) | `ComplianceService`, `PatientProfileController`, `ComplianceController` |
| **`common`** (`54/54`) | **100.0%** | **100.0%** (`2/2`) | `GlobalExceptionHandler`, `RateLimitExceededException`, `PingController` |
| **`notification`** (`64/64`) | **100.0%** | **100.0%** (`14/14`) | `NotificationController`, `UserNotificationService` |
| **`config`** (`87/87`) | **100.0%** | **100.0%** (`22/22`) | `RedisConfig`, `CloudinaryConfig`, `CorsConfig`, `MailConfig`, `JwtProperties`, `SecurityConfig` (`KafkaPaymentConfig` `100.0%`) |
| **`pharmacy`** (`713/713`) | **100.0%** | **100.0%** (`216/216`) | `PharmacyInvoicePdfService`, `PharmacyOrderService`, `PharmacyCartService`, `MedicineService`, `PharmacyCommerceOrderService` |
| **`clinic`** (`3,788/3,788`) | **100.0%** | **100.0%** (`1,991/1,991`) | `SlotGeneratorService`, `DoctorService`, `DoctorProfileService`, `ClinicSeedRunner`, `AppointmentService`, `ConsultationService`, `PatientHistorySummaryService`, `RedisSlotReservationService`, `AdminExportService`, `AdminDashboardService`, `PrescriptionService`, `TriageService`, `PrescriptionPdfService`, `FileStorageService`, `DoctorReviewService`, `EarlyInvitationService`, `QueueManagerService` |
| **`payment`** (`1,447/1,447`) | **100.0%** | **100.0%** (`656/656`) | `RefundService`, `PaymentReceiptEmailService`, `PdfReceiptGeneratorService`, `PaymentTestbenchController`, `MinioStorageService`, `OutboxPublisherService`, `OutboxEventService`, `WhatsAppNotificationService`, `PaymentService` |
| **`auth`** (`516/516`) | **100.0%** | **100.0%** (`186/186`) | `AuthController`, `AuthRateLimitService`, `JwtService`, `PasswordResetService`, `AuthService`, `AuthEmailService` (`DEFECT-01`–`05` fixed & verified) |

### 2.4 Remaining Repository-Wide Coverage Gaps (Tracked in [known-gaps.md](../known-gaps.md))
Both **`apps/backend`** (`6,887/6,887` lines, `3,137/3,137` branches) and **`apps/ai-service`** (`1,043/1,043` statements) now reach **`100.0%`** executed coverage, and **`apps/frontend`** core TypeScript service/utility/API/motion modules (`animations.ts`, `chatbotApi.ts`, `presets.ts`, `api.ts`, `bookingDraft.ts`, `appointmentStatus.ts`, `passwordValidator.ts`, `pharmacyCartUtils.ts`, `phoneValidator.ts`) reach **`100.0%`** line, branch, and function coverage (`21/21` passing tests). The remaining monorepo coverage gaps are:
1. **Frontend React UI Components (`apps/frontend/src/components/*.tsx` & `features/chatbot/components/*.tsx`):** No Jest/Vitest/React Testing Library or Playwright browser suite exercises JSX/TSX UI views end-to-end yet.
2. **Chatbot Service (`apps/chatbot`, `78%` statement coverage):** `105/105` PyTest cases pass locally (`2,114/2,720` statements covered across `backend/app`, `21` files at `100%`, `606` uncovered statements primarily in document upload/auth/appointments routers and history persistence).

---

## 3. Complete Backend Test Suite Breakdown (68 Classes, 257 `@Test` Methods)

### 3.1 Authentication, Security & User Compliance (11 Classes · 67 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `auth.ComprehensiveAuthSecurityTest` | **28** | Ordered security matrix (`TC-AUTH-01`–`28`): Patient/Doctor registration, `ADMIN` self-reg block (`400`), duplicate email (`409`), SQL injection (`' OR '1'='1`), disabled user (`401`), JWT tampering (`401`), refresh token rotation & replay block, anti-enumeration password reset (`200`/`400`), cross-role RBAC (`403`). |
| `auth.AuthFlowIntegrationTest` | **10** | Full MockMvc register → `/me` → login → refresh rotation → logout revocation, weak password & invalid phone rejection. |
| `auth.AuthDefectsAndEdgeCasesTest` | **5** | **Now enabled & passing (5/5):** blocks `PHARMACIST` & `STAFF` public self-signup (`DEFECT-01/02`), enforces weak-password & phone format rules (`DEFECT-03/04`), and enforces `429 Too Many Requests` brute-force login throttling (`DEFECT-05`). |
| `auth.AuthRateLimitIntegrationTest` | **5** | `AuthRateLimitService` account lockout (`429` + `Retry-After`), password reset rate limiting, and IP/email counter isolation. |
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

### 3.3 Payments, Refunds & Pharmacy Commerce (15 Classes · 42 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `payment.PaymentServiceTest` | **7** | HMAC-SHA256 calculation, valid verify, tampered signature (`FAILED`), live-mode sandbox bypass rejection, cross-order `paymentId` replay detection, idempotent `PAID` return. |
| `payment.RefundServiceTest` | **7** | 4-tier refund computation (`>=24h` 100%, `12–24h` 50%, `6–12h` 25%, `<6h` 0%) + `FREE_CONSULTATION`, `getRefundPreview`, slot release & `PaymentRefund` creation. |
| `pharmacy.PharmacyCommerceIntegrationTest` | **4** | Medicine catalog filtering, cart math & stock limits, prescription validation at checkout, checkout → verify → stock decrement (`100 -> 97`) → idempotency → cross-patient denial. |
| `payment.PaymentTestbenchControllerTest` | **3** | `/simulate-payment`, `/all-apis-check`, HTML `/ui` endpoints. |
| `pharmacy.PharmacyExtendedCoverageTest` | **3** | Pharmacy controllers, `MedicineService`, `PharmacyCartService` error/edge branches & `PharmacyCommerceOrderService` live HMAC + cart clearing. |
| `payment.FinalBackendLineBranchSweep1Test` | **2** | `PaymentTestbenchController.simulatePayment`, `MailConfig`/`JwtProperties`, `AuthEmailService`/`QueueEmailService`, `AuthRateLimitService`, `GlobalExceptionHandler`, `ComplianceController`, `ConsultationController`, `RefundService`, entity lifecycle hooks. |
| `payment.FinalBackendLineBranchSweep5Test` | **2** | Comprehensive payment/auth branch sweep covering `PaymentService` (`RazorpayClient` SDK order/fallback, test prefixes, Kafka/outbox), `PdfReceiptGeneratorService`, `PharmacyInvoicePdfService`, `WhatsAppNotificationService`, `PaymentReceiptEmailService`, `PaymentTestbenchController`, `OutboxPublisherService`, `RefundService`, `PharmacyCommerceOrderService`, `AuthService`, `PasswordResetService`, `AuthEmailService`, and `HealthcareApplication` Flyway strategy. |
| `payment.service.FinalPaymentAndMessagingBranchSweepTest` | **3** | Mocked `HttpClient` coverage for `WhatsAppNotificationService` (`Meta`/`Twilio`/template/fallback) & `MinioStorageService`, plus `PaymentService`, `PaymentReceiptEmailService`, `OutboxPublisherService`, `RefundService`, and `PaymentController`/`PaymentTestbenchController` edge paths. |
| `pharmacy.FinalPharmacyAndAuthBranchSweepTest` | **2** | Edge & branch sweep for `PharmacyCommerceOrderService`, `PharmacyCartService`, `MedicineService`, `PharmacyOrderService`, `PharmacyInvoicePdfService`, `AuthService`, `AuthEmailService`, `PasswordResetService`, `AuthController`, and `PatientProfileController`. |
| `payment.PdfReceiptGeneratorServiceTest` | **2** | Medical PDF receipt generation for normal and null-field payloads. |
| `payment.WhatsAppNotificationServiceTest` | **2** | E.164 `+91` phone normalization and safe `false` skip when disabled. |
| `payment.service.PaymentExtendedAndEmailTest` | **2** | `PaymentController` refund/status endpoints & `PaymentReceiptEmailService` receipt/cancellation formatting + DLQ audit log. |
| `payment.PaymentFlowIntegrationTest` | **1** | End-to-end `create-order` → HMAC `verify` → outbox/direct fallback → idempotent verify → PDF receipt → `/orders`. |
| `payment.service.OutboxPublisherServiceTest` | **1** | Outbox polling, retry exhaustion → `DLQ` audit log, and Kafka outage fallback. |
| `pharmacy.PharmacyInvoicePdfServiceTest` | **1** | OpenPDF tax invoice generation for multi-item `PharmacyCommerceOrder`. |

### 3.4 Notifications & Cross-Domain Branch Sweeps (5 Classes · 13 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `FinalRemaining100PercentSweepTest` | **4** | Final closure of all remaining backend lines & branches (`100.0%` JaCoCo line/branch/instruction/method) across `AppointmentService`, `PaymentService`, `HospitalCsvLoader`, `WhatsAppNotificationService`, `AuthEmailService`, `PasswordResetService`, `AuthRateLimitService`, `ConsultationService`, and `HealthcareApplication`. |
| `notification.NotificationControllerTest` | **3** | `CALL_INVITATION` emission on consultation start, single/bulk mark-read, cross-user `AccessDeniedException`. |
| `FinalRemainingCompoundBranchSweepTest` | **3** | Compound boolean short-circuit (`null` vs blank vs valid) & fallback branch sweep across payment, messaging, email, pharmacy, consultation, history, queue, file storage, scheduler, and controllers. |
| `FinalEntityDtoConfigAndSmallBranchSweepTest` | **2** | `@PrePersist`/`@PreUpdate` entity lifecycle hooks across all JPA entities, DTO converters, `JwtProperties`/`MailConfig`, `JwtAuthenticationFilter`, and `KafkaPaymentConfig` DLQ destination resolver. |
| `HealthcareApplicationTests` | **1** | Full Spring Boot application context smoke load against H2 (`test` profile). |

*(Verified Surefire sum across all **68** `TEST-*.xml` reports: `11` Auth/Compliance [`67`] + `37` Clinical/Triage/Rx/Seed [`135`] + `15` Payments/Pharmacy [`42`] + `5` Notifications/Cross-Domain Sweeps [`13`] = **68 classes, 257 passing tests, 0 skipped**.)*

---

## 4. AI Service, Frontend & Chatbot Automated Test Suites

### 4.1 `apps/ai-service/` (`56/56` Passed · `100.0%` Statement Coverage · `92.50%` `mutmut` Score)
- **`test_consultation_summary.py` (`5/5` passed):** Clinician field precedence, no fabricated vitals on blank inputs, transcript cleanup & map-reduce summarization.
- **`test_ai_service_all.py` (`11/11` passed):** `llm_factory`, `triage`, `queue_advisor`, `history_summary`, `graph`, `main.py` FastAPI routes & `__main__`, plus full `chatbot.py` session/live-DB/LLM/streaming/feedback/clear-session sweep.
- **`test_chatbot.py` (`3/3` passed):** `/chatbot/message` memory & citations, emergency detection, SSE `/chatbot/stream` & `/chatbot/feedback`.
- **`test_mutation_hardening.py` – `test_mutation_hardening_part5.py` (`37/37` passed):** Mutation-hardening suites (`8` + `6` + `3` + `3` + `17` tests) asserting exact prompt templates, `assertLogs` warnings, live-DB section formatting, citation tie-breaking, extractive scoring weights, and guardrail routes.

### 4.2 `apps/frontend/tests/` (`21/21` Passed Across 8 Suites · `100.00%` Coverage on 9 Core TS Modules)
Executed via `npm test` (`node --import ./tests/vite-env-register.mjs --test --experimental-test-coverage`):
- **`apiService.test.ts`**, **`frontendServices.test.ts`**, **`frontendUtils.test.ts`**, **`viteEnv.test.ts`**: Verify `api.ts` (auth lifecycle, single-flight `401` refresh deduplication, all clinical/admin/pharmacy/payment/AI endpoints), `chatbotApi.ts` (HTTP + SSE stream parsing, feedback, session clear), `bookingDraft.ts`, `appointmentStatus.ts`, `passwordValidator.ts`, `phoneValidator.ts`, `pharmacyCartUtils.ts`, `animations.ts`, `motion/presets.ts`, and `import.meta.env` resolution (`100.00%` line, branch, and function coverage on all 9 modules).

### 4.3 `apps/chatbot/backend/tests/` (`105/105` Passed · `78%` Statement Coverage)
Executed via `./venv/bin/python -m pytest -q`:
- Covers input injection/PII guards (`test_guards.py`), emergency detector (`test_emergency.py`), 10-node workflow (`test_graph.py`), intent routing & Hinglish follow-up (`test_router.py`), hybrid RAG & CRAG isolation (`test_retriever.py`, `test_retrieval_isolation.py`, `test_knowledge_sources.py`), grounded answer generation & price checks (`test_answer_generator.py`), RBAC tools (`test_tools.py`), session/memory privacy (`test_sessions.py`, `test_memory_api.py`, `test_workflow_memory.py`, `test_history_window.py`), FastAPI/SSE streaming (`test_api.py`), LLM timeouts (`test_llm.py`), safety regressions (`test_chatbot_fixes.py`), and `test_history_summary.py`.

---

## 5. CI Integration & White-Box Analysis

- **GitHub Actions (`.github/workflows/ci.yml`):** Runs on every PR and push to `main_v2`/`main` with three jobs: `backend` (`mvn -B -ntp test`), `frontend` (`npm run build`), and `ai-service` (`python -m compileall`, `import main`, `pytest`).
- **White-Box Basis-Path & CFG Analysis:** Detailed control-flow graphs, cyclomatic complexity $V(G)$, and branch test cases are documented in [white-box-test-report.md](white-box-test-report.md).
