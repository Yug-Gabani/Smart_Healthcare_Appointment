# Unit & Automated Test Report — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Verified Run Date:** December 2, 2026  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Execution Summary (Verified Locally Dec 2, 2026)

| Component | Test / Check Framework | Executed | Passed | Failed / Errors | Skipped | Line Coverage | Runtime | Command |
|---|---|---|---|---|---|---:|---|---|
| **Backend (`apps/backend`)** | JUnit 5 + Spring Boot Test + Mockito + MockMvc (H2) + JaCoCo `0.8.12` | **251** (across **67** classes) | **251** | 0 / 0 | **0** | **99.3%** (`6,830 / 6,878`) | **45.531 s** | `cd apps/backend && ./mvnw -B -o -Daether.syncContext.named.factory=noop clean test` |
| **AI Service (`apps/ai-service`)** | Python `unittest` (`trace`) + `test_chatbot` (`pytest`) | **19** (`5` + `11` + `3`) | **19** | 0 / 0 | 0 | **99.7%** (`1,020 / 1,023`) | **0.291 s** | `cd apps/ai-service && ./venv/bin/python -m unittest test_ai_service_all test_consultation_summary -v` |
| **Combined Measured Suites** | Backend JaCoCo + AI Service `trace` | **270** | **270** | 0 / 0 | 0 | **99.4%** (`7,850 / 7,901`) | ~46 s | Combined executed test suites |
| **Frontend (`apps/frontend`)** | `tsc -b && vite build` + `oxlint` | Build + 76 files linted | **Pass** (0 errors) | 0 | — *(no Jest/Vitest runner configured)* | **0% (`N/A`)** (`35,944` src lines) | 508 ms + 186 ms | `npm run build && npm run lint` |
| **Chatbot (`apps/chatbot`)** | PyTest (`16` test files, `105` functions + `test_history_summary.py`) | Inventoried *(pytest not installed in local env)* | — | — | — | Not measured locally (`4,100` Python + `1,449` TS/TSX lines) | — | See `apps/chatbot/backend/tests/` & [EVALUATION_REPORT.md](../../apps/chatbot/docs/chatbot/EVALUATION_REPORT.md) |

---

## 2. Live Code Coverage (JaCoCo `0.8.12` + Python `trace`, Dec 2, 2026)

`jacoco-maven-plugin:0.8.12` (`prepare-agent` + `report`) is wired into `apps/backend/pom.xml` (`@{argLine}` forwarded to `maven-surefire-plugin`), generating `target/jacoco.exec` and `target/site/jacoco/index.html` on every test run.

### 2.1 Aggregate Backend Coverage

| Scope | Classes | Line Coverage | Instruction Coverage | Branch Coverage | Method Coverage |
|---|---:|---:|---:|---:|---:|
| **Business Logic** *(excl. `.entity`, `.dto`, `.config`, `.seed`, `HealthcareApplication`)* | **130** *(nested + inner)* | **99.3%** (`6,039 / 6,080`) | **99.4%** (`30,162 / 30,336`) | **97.8%** (`2,884 / 2,948`) | **98.9%** (`735 / 743`) |
| **All Compiled Backend Classes** | **252** *(bundle)* | **99.3%** (`6,830 / 6,878`) | **99.5%** (`36,119 / 36,318`) | **97.8%** (`3,093 / 3,163`) | **99.1%** (`1,000 / 1,009`) |

### 2.2 AI Service (`apps/ai-service`) Coverage (`99.7%` Statement / ~100% Executable)

| Python Module | Covered / AST Statements | Line Coverage |
|---|---:|---:|
| `graph.py` | `377 / 379` | **99.5%** |
| `chatbot.py` | `232 / 233` | **99.6%** |
| `history_summary.py` | `108 / 108` | **100.0%** |
| `triage.py` | `103 / 103` | **100.0%** |
| `queue_advisor.py` | `92 / 92` | **100.0%** |
| `main.py` | `61 / 61` | **100.0%** |
| `llm_factory.py` | `47 / 47` | **100.0%** |
| **Total AI Service** | **`1,020 / 1,023`** | **99.7%** |

### 2.3 Backend Domain Package & Service Highlights

| Package Group / Component | Line Coverage | Notes |
|---|---:|---|
| **`user`** (`211/211`) | **100.0%** | `ComplianceService` `100.0%` (`98.0%` branch), `PatientProfileController` `100.0%`, `ComplianceController` `100.0%` |
| **`common`** (`54/54`) | **100.0%** | `GlobalExceptionHandler` `100.0%` (lines & branches), `RateLimitExceededException` `100.0%` |
| **`notification`** (`64/64`) | **100.0%** | `NotificationController` `100.0%`, `UserNotificationService` `100.0%` (`100.0%` branch `14/14`) |
| **`config`** (`87/87`) | **100.0%** | `RedisConfig`, `CloudinaryConfig`, `CorsConfig`, `MailConfig`, `JwtProperties`, `SecurityConfig` (`KafkaPaymentConfig` `100.0%` line & branch) |
| **`pharmacy`** (`711/713`) | **99.7%** | **`100.0%` branches (`216/216`)**: `PharmacyInvoicePdfService` `100.0%`, `PharmacyOrderService` `100%`, `PharmacyCartService` `100%`, `MedicineService` `100%`, `PharmacyCommerceOrderService` `99.0%` (`100.0%` branch) |
| **`clinic`** (`3,775/3,788`) | **99.7%** | `SlotGeneratorService` `100.0%` (`100%` branch), `DoctorService` `100.0%`, `DoctorProfileService` `100.0%`, `ClinicSeedRunner` `100.0%`, `AppointmentService` `99.8%` (`97.1%` branch), `ConsultationService` `99.8%` (`97.2%` branch), `PatientHistorySummaryService` `100.0%` (`98.6%` branch), `RedisSlotReservationService` `100.0%` (`98.9%` branch), `AdminExportService` `100.0%` (`100%` branch), `AdminDashboardService` `100.0%` (`100%` branch), `PrescriptionService` `100.0%` (`100%` branch), `TriageService` `100.0%` (`100%` branch), `PrescriptionPdfService` `99.3%` (`100%` branch), `FileStorageService` `98.2%` (`97.7%` branch) |
| **`payment`** (`1,418/1,442`) | **98.3%** | `RefundService` `100.0%` (`99.0%` branch), `PaymentReceiptEmailService` `100.0%` (`96.1%` branch), `PdfReceiptGeneratorService` `100.0%` (`100%` branch), `PaymentTestbenchController` `100.0%` (`100%` branch), `MinioStorageService` `100%` (`100%` branch), `OutboxPublisherService`/`OutboxEventService` `100%`, `WhatsAppNotificationService` `97.5%` (`95.1%` branch), `PaymentService` `95.1%` (`92.8%` branch) |
| **`auth`** (`507/514`) | **98.6%** | `AuthController` `100.0%` (`100%` branch), `AuthRateLimitService` `99.2%` (`97.0%` branch), `JwtService` `100.0%`, `PasswordResetService` `98.2%` (`100%` branch), `AuthService` `97.8%` (`100%` branch), `AuthEmailService` `96.5%` (`DEFECT-01/02/05` fixed & verified) |

### 2.4 Why Repository-Wide 100.0% Across All Files Remains Blocked (Residual Gap)
Executed server suites stand at **`99.7%`** raw / ~100% executable (`apps/ai-service`) and **`99.3%`** (`apps/backend`, `99.4%` combined; `99.5%` backend instructions, `97.8%` backend branches, `99.1%` methods). The remaining blockers to literal `100.0%` across the whole monorepo are tracked honestly in [known-gaps.md](../known-gaps.md):
1. **Frontend React UI (`apps/frontend`, `35,944` TS/TSX lines across `75` files):** `package.json` configures `vite build` and `oxlint` (`0` errors) without Jest/Vitest/Playwright (`0%` automated UI test coverage; `17.6%` combined `Backend + AI + Frontend`).
2. **Chatbot (`apps/chatbot`, `4,100` Python + `1,449` TS/TSX lines):** `16` PyTest files exist in `apps/chatbot/backend/tests/` + `test_history_summary.py`, but `pytest` is not installed locally (`15.6%` lower bound across all 4 apps).
3. **Remaining `48` Lines in `apps/backend` (`0.7%`):** Host `.env` file writer & missing-config IO guards (`PaymentService` `17`), missing-CSV/parser IO guards (`HospitalCsvLoader` `5`), TLS init catch & anonymous `X509TrustManager` stubs (`WhatsAppNotificationService` `7`), Tomcat `HealthcareApplication.main` (`2`), `AuthEmailService`/`PasswordResetService`/`AuthRateLimitService`/`ConsultationService`/`AppointmentService` defensive catch/guard branches (`7`), and impossible JVM algorithm/encoding/URL catch blocks (`10`).

---

## 3. Complete Backend Test Suite Breakdown (67 Classes, 251 `@Test` Methods)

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

### 3.2 Clinical, Scheduling, Triage, Video, Seeders & Prescriptions (37 Classes · 134 Tests)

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
| `clinic.seed.FinalSeedCsvAndBranchSweepTest` | **1** | CSV sentinel filtering (`toHospital`/`cleanOrNull`) & `ClinicSeedRunner` existing-doctor backfill branches. |
| `clinic.service.AdminDashboardServiceUnitTest` | **1** | Admin KPI aggregation, top-doctor & refund totals. |
| `clinic.service.AdminDoctorServiceTest` | **1** | Admin approve/reject doctor onboarding status transitions. |
| `clinic.service.RedisSlotReservationServiceUnitTest` | **1** | Redis hold acquire, owner renewal, collision detection, purge & release unit scenarios. |

### 3.3 Payments, Refunds & Pharmacy Commerce (15 Classes · 41 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `payment.PaymentServiceTest` | **7** | HMAC-SHA256 calculation, valid verify, tampered signature (`FAILED`), live-mode sandbox bypass rejection, cross-order `paymentId` replay detection, idempotent `PAID` return. |
| `payment.RefundServiceTest` | **7** | 4-tier refund computation (`>=24h` 100%, `12–24h` 50%, `6–12h` 25%, `<6h` 0%) + `FREE_CONSULTATION`, `getRefundPreview`, slot release & `PaymentRefund` creation. |
| `pharmacy.PharmacyCommerceIntegrationTest` | **4** | Medicine catalog filtering, cart math & stock limits, prescription validation at checkout, checkout → verify → stock decrement (`100 -> 97`) → idempotency → cross-patient denial. |
| `payment.PaymentTestbenchControllerTest` | **3** | `/simulate-payment`, `/all-apis-check`, HTML `/ui` endpoints. |
| `pharmacy.PharmacyExtendedCoverageTest` | **3** | Pharmacy controllers, `MedicineService`, `PharmacyCartService` error/edge branches & `PharmacyCommerceOrderService` live HMAC + cart clearing. |
| `payment.FinalBackendLineBranchSweep1Test` | **2** | `PaymentTestbenchController.simulatePayment`, `MailConfig`/`JwtProperties`, `AuthEmailService`/`QueueEmailService`, `AuthRateLimitService`, `GlobalExceptionHandler`, `ComplianceController`, `ConsultationController`, `RefundService`, entity lifecycle hooks. |
| `payment.FinalBackendLineBranchSweep5Test` | **2** | Comprehensive payment/auth branch sweep covering `PaymentService` (`RazorpayClient` SDK order/fallback, test prefixes, Kafka/outbox), `PdfReceiptGeneratorService`, `PharmacyInvoicePdfService`, `WhatsAppNotificationService`, `PaymentReceiptEmailService`, `PaymentTestbenchController`, `OutboxPublisherService`, `RefundService`, `PharmacyCommerceOrderService`, `AuthService`, `PasswordResetService`, `AuthEmailService`, and `HealthcareApplication` Flyway strategy. |
| `payment.service.FinalPaymentAndMessagingBranchSweepTest` | **2** | Mocked `HttpClient` coverage for `WhatsAppNotificationService` (`Meta`/`Twilio`/template/fallback) & `MinioStorageService`, plus `PaymentService`, `PaymentReceiptEmailService`, `OutboxPublisherService`, `RefundService`, and `PaymentController`/`PaymentTestbenchController` edge paths. |
| `pharmacy.FinalPharmacyAndAuthBranchSweepTest` | **2** | Edge & branch sweep for `PharmacyCommerceOrderService`, `PharmacyCartService`, `MedicineService`, `PharmacyOrderService`, `PharmacyInvoicePdfService`, `AuthService`, `AuthEmailService`, `PasswordResetService`, `AuthController`, and `PatientProfileController`. |
| `payment.PdfReceiptGeneratorServiceTest` | **2** | Medical PDF receipt generation for normal and null-field payloads. |
| `payment.WhatsAppNotificationServiceTest` | **2** | E.164 `+91` phone normalization and safe `false` skip when disabled. |
| `payment.service.PaymentExtendedAndEmailTest` | **2** | `PaymentController` refund/status endpoints & `PaymentReceiptEmailService` receipt/cancellation formatting + DLQ audit log. |
| `payment.PaymentFlowIntegrationTest` | **1** | End-to-end `create-order` → HMAC `verify` → outbox/direct fallback → idempotent verify → PDF receipt → `/orders`. |
| `payment.service.OutboxPublisherServiceTest` | **1** | Outbox polling, retry exhaustion → `DLQ` audit log, and Kafka outage fallback. |
| `pharmacy.PharmacyInvoicePdfServiceTest` | **1** | OpenPDF tax invoice generation for multi-item `PharmacyCommerceOrder`. |

### 3.4 Notifications & Cross-Domain Branch Sweeps (4 Classes · 9 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `notification.NotificationControllerTest` | **3** | `CALL_INVITATION` emission on consultation start, single/bulk mark-read, cross-user `AccessDeniedException`. |
| `FinalRemainingCompoundBranchSweepTest` | **3** | Compound boolean short-circuit (`null` vs blank vs valid) & fallback branch sweep across payment, messaging, email, pharmacy, consultation, history, queue, file storage, scheduler, and controllers. |
| `FinalEntityDtoConfigAndSmallBranchSweepTest` | **2** | `@PrePersist`/`@PreUpdate` entity lifecycle hooks across all JPA entities, DTO converters, `JwtProperties`/`MailConfig`, `JwtAuthenticationFilter`, and `KafkaPaymentConfig` DLQ destination resolver. |
| `HealthcareApplicationTests` | **1** | Full Spring Boot application context smoke load against H2 (`test` profile). |

*(Verified Surefire sum across all **67** `TEST-*.xml` reports: `11` Auth/Compliance [`67`] + `37` Clinical/Triage/Rx/Seed [`134`] + `15` Payments/Pharmacy [`41`] + `4` Notifications/Cross-Domain Sweeps [`9`] = **67 classes, 251 passing tests, 0 skipped**.)*

---

## 4. AI Service & Chatbot Automated Test Suites

### 4.1 `apps/ai-service/` (`19/19` Passed · `99.7%` Statement / ~100% Executable Coverage)
- **`test_consultation_summary.py` (`5/5` passed):** Clinician field precedence, no fabricated vitals on blank inputs, transcript cleanup & map-reduce summarization.
- **`test_ai_service_all.py` (`11/11` passed):** `llm_factory`, `triage`, `queue_advisor`, `history_summary`, `graph`, `main.py` FastAPI routes & `__main__`, plus full `chatbot.py` session/live-DB/LLM/streaming/feedback/clear-session sweep.
- **`test_chatbot.py` (`3/3` passed):** `/chatbot/message` memory & citations, emergency detection, SSE `/chatbot/stream` & `/chatbot/feedback`.

### 4.2 `apps/chatbot/backend/tests/` (16 PyTest Files · 105 Test Functions) + `test_history_summary.py`
Covers input injection/PII guards (`test_guards.py`), emergency detector (`test_emergency.py`), 10-node workflow (`test_graph.py`), intent routing & Hinglish follow-up (`test_router.py`), hybrid RAG & CRAG isolation (`test_retriever.py`, `test_retrieval_isolation.py`, `test_knowledge_sources.py`), grounded answer generation & price checks (`test_answer_generator.py`), RBAC tools (`test_tools.py`), session/memory privacy (`test_sessions.py`, `test_memory_api.py`, `test_workflow_memory.py`, `test_history_window.py`), FastAPI/SSE streaming (`test_api.py`), LLM timeouts (`test_llm.py`), and safety regressions (`test_chatbot_fixes.py`).

---

## 5. CI Integration & White-Box Analysis

- **GitHub Actions (`.github/workflows/ci.yml`):** Runs on every PR and push to `main_v2`/`main` with three jobs: `backend` (`mvn -B -ntp test`), `frontend` (`npm run build`), and `ai-service` (`python -m compileall`, `import main`, `pytest`).
- **White-Box Basis-Path & CFG Analysis:** Detailed control-flow graphs, cyclomatic complexity $V(G)$, and branch test cases are documented in [white-box-test-report.md](white-box-test-report.md).
