# Unit & Automated Test Report — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Verified Run Date:** December 2, 2026  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Execution Summary (Verified Locally Dec 2, 2026)

| Component | Test / Check Framework | Executed | Passed | Failed / Errors | Skipped | Runtime | Command |
|---|---|---|---|---|---|---|---|
| **Backend (`apps/backend`)** | JUnit 5 + Spring Boot Test + Mockito + MockMvc (H2) | **156** (across **29** classes) | **151** | 0 / 0 | **5** (`@Disabled` in `AuthDefectsAndEdgeCasesTest`) | **01:00 min** | `cd apps/backend && ./mvnw -B -o test` |
| **AI Service (`apps/ai-service`)** | Python `unittest` | **5** | **5** | 0 / 0 | 0 | **0.030 s** | `cd apps/ai-service && ./venv/bin/python -m unittest -v test_consultation_summary.py` |
| **Frontend (`apps/frontend`)** | `tsc -b && vite build` + `oxlint` | Build + 76 files linted | **Pass** (0 lint errors) | 0 | — *(no Jest/Vitest runner configured)* | 508 ms + 186 ms | `npm run build && npm run lint` |
| **Chatbot (`apps/chatbot`)** | PyTest (`16` test files, `105` functions + `test_history_summary.py`) | Inventoried *(pytest not installed in active workspace Python env)* | — | — | — | — | See `apps/chatbot/backend/tests/` & [EVALUATION_REPORT.md](../../apps/chatbot/docs/chatbot/EVALUATION_REPORT.md) |

---

## 2. Code Coverage & 100% Coverage Requirement

### Current Coverage Status & Tooling Note
- **Important Tooling Fact:** `apps/backend/pom.xml` currently does **not** declare `jacoco-maven-plugin`, so running `./mvnw test` executes Surefire without regenerating `target/site/jacoco/index.html` unless JaCoCo is added to `pom.xml`.
- **Historical JaCoCo 0.8.12 Baseline (Prior Run Across 91 Logic Classes):**
  - **Line Coverage:** `65.4%`
  - **Instruction Coverage:** `61.8%`
  - **Branch Coverage:** `41.0%`
- **Why 100% Coverage Is Not Yet Met (Honest Assessment):**
  1. **`TriageService` & `TriageController` (`0` dedicated unit tests):** New Sprint 6 triage logic currently relies on manual/integration smoke flows; its 10 white-box basis paths are specified in [white-box-test-report.md](white-box-test-report.md).
  2. **External Hardware / Network Integrations:** P2P WebRTC media (`VideoConsultationRoom.tsx`), live Gmail SMTP, live Meta WhatsApp API, and live Razorpay capture are verified via mocked/simulated paths or manual staging rather than live external calls.
  3. **Frontend React Components:** `apps/frontend/package.json` contains TypeScript + Vite + `oxlint` checks (`0 errors`) without a Vitest/Playwright runner; GUI validation is documented in [gui-test-cases.md](gui-test-cases.md).
  4. **Sprint 6 Reschedule / Follow-Up Paths:** `AppointmentService.reschedule()` and `bookFollowUp()` need dedicated JUnit coverage.

*(Full remediation roadmap to close the coverage gap is tracked in [known-gaps.md](../known-gaps.md).)*

---

## 3. Complete Backend Test Suite Breakdown (29 Classes, 156 `@Test` Methods)

### 3.1 Authentication & Security (4 Classes · 47 Tests: 42 Active, 5 `@Disabled`)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `auth.ComprehensiveAuthSecurityTest` | **28** | Ordered security matrix (`TC-AUTH-01`–`28`): Patient/Doctor registration, `ADMIN` self-reg block (`400`), duplicate email (`409`), SQL injection (`' OR '1'='1`), disabled user (`401`), JWT tampering (`401`), refresh token rotation & replay block, anti-enumeration password reset (`200`/`400`), cross-role RBAC (`403`). |
| `auth.AuthFlowIntegrationTest` | **10** | Full MockMvc register → `/me` → login → refresh rotation → logout revocation, weak password & invalid phone rejection. |
| `auth.service.JwtServiceTest` | **4** | Token generation/parsing round-trip, tampered signature & wrong-secret rejection, `JwtProperties` secret length validation. |
| `auth.AuthDefectsAndEdgeCasesTest` | **5 (`@Disabled`)** | Security defect discovery suite (`DEFECT-01`–`05`): blocks `PHARMACIST`/`STAFF` self-signup & enforces login brute-force rate limit (`429`). *(Weak password & phone defects fixed; class remains `@Disabled` pending role/rate-limit fixes — see [AUTH_TEST_REPORT.md](../../tests/reports/AUTH_TEST_REPORT.md).)* |

### 3.2 Clinical, Scheduling, Triage Records, Video & Prescriptions (16 Classes · 81 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `clinic.ConsultationServiceTest` | **14** | Video room creation, in-person rejection, WebRTC signal push/poll filtering, `-15m..+45m` activation window, `+45m` auto-expiry, concurrent session race, AI fallback summary, GDPR export. |
| `clinic.AppointmentActionTest` | **12** | `ACCEPT`, `COMPLETE`, `NO_SHOW`, `OVERRIDE_URGENCY` (requires reason), illegal transition rejection, IDOR blocking, `COMPLETE` closing open video sessions. |
| `clinic.PrescriptionLifecycleTest` | **12** | `DRAFT` create/edit/delete, `SIGNED` immutability (`DR-03`), empty-Rx sign block, `VOIDED` new-row copy via `void_of` + re-issue draft, cross-doctor/cross-patient denial. |
| `clinic.DoctorSlotManagementTest` | **9** | Ad-hoc slot creation, duplicate `409`, leave-date slot conflict, overlapping leave/booked `409`, unbooked vs booked slot deletion, cross-doctor isolation. |
| `clinic.BookingPaymentGateTest` | **5** | Enforces `app.booking.require-paid-order=true`: rejects missing/unpaid/wrong-patient/already-linked `PaymentOrder`, links slot + `AppointmentWindow` on valid `PAID` order. |
| `clinic.FileManagementAndVaultTest` | **5** | `BLOOD_REPORT`/`MRI`/`XRAY` uploads, patient/doctor vault isolation (`AccessDeniedException`), attending doctor access, deletion. |
| `clinic.AdminAnalyticsAndExportTest` | **3** | Non-admin `403`, `/api/v1/admin/analytics` 6-month aggregations, streaming CSV exports (210+ rows, UTF-8 BOM, CSV formula-injection escaping). |
| `clinic.NewDoctorHasNoDefaultSlotsTest` | **3** | Ensures new doctors without schedule templates start with zero slots and safe no-op replenishment. |
| `clinic.PrescriptionPdfServiceTest` | **3** | OpenPDF generation (`%PDF-`) for `SIGNED`, `DRAFT`, and `VOIDED` prescriptions. |
| `clinic.service.ConsultationAiSummaryPrecedenceTest` | **3** | `MockRestServiceServer` verifies clinician fields override conflicting AI `/summarize-consultation` outputs + deterministic transcript cleanup fallback. |
| `clinic.ConsultationControllerSecurityTest` | **2** | Unauthenticated `401`, IDOR/patient `403` on `/end`, `END_CALL` spoof rejection, GDPR compliance export. |
| `clinic.ConsultationSignalingRedisTest` | **2** | Mockito verification of Redis `ZSet` + Lua monotonic signaling (`180s` TTL) and fallback to in-memory room queues. |
| `clinic.DoctorScheduleAndLeaveTest` | **2** | Weekly template saving + 30-day forward slot generation; leave creation/deletion slot suppression & restoration. |
| `clinic.PatientHistorySummaryTest` | **2** | Pre-visit history brief aggregation (visits, meds, questionnaires, allergies) + unassigned doctor/patient `403` isolation. |
| `clinic.CancelAndRebookSlotTest` | **1** | Regression test confirming cancelled slots can be rebooked cleanly while preserving cancelled audit history (`V30_2`). |
| `HealthcareApplicationTests` | **1** | Full Spring Boot application context smoke load against H2 (`test` profile). |

### 3.3 Payments, Refunds, Notifications & Pharmacy (9 Classes · 28 Tests)

| Test Class | `@Test` Count | Scope & Key Scenarios Verified |
|---|---|---|
| `payment.PaymentServiceTest` | **7** | HMAC-SHA256 calculation, valid verify, tampered signature (`FAILED`), live-mode sandbox bypass rejection, cross-order `paymentId` replay detection, idempotent `PAID` return. |
| `payment.RefundServiceTest` | **7** | 4-tier refund computation (`>=24h` 100%, `12–24h` 50%, `6–12h` 25%, `<6h` 0%) + `FREE_CONSULTATION`, `getRefundPreview`, slot release & `PaymentRefund` creation. |
| `pharmacy.PharmacyCommerceIntegrationTest` | **4** | Medicine catalog filtering, cart math & stock limits, prescription validation at checkout, checkout → verify → stock decrement (`100 -> 97`) → idempotency → cross-patient denial. |
| `notification.NotificationControllerTest` | **3** | `CALL_INVITATION` emission on consultation start, single/bulk mark-read, cross-user `AccessDeniedException`. |
| `payment.PaymentTestbenchControllerTest` | **3** | `/simulate-payment`, `/all-apis-check`, HTML `/ui` endpoints. |
| `payment.PdfReceiptGeneratorServiceTest` | **2** | Medical PDF receipt generation for normal and null-field payloads. |
| `payment.WhatsAppNotificationServiceTest` | **2** | E.164 `+91` phone normalization and safe `false` skip when disabled. |
| `payment.PaymentFlowIntegrationTest` | **1** | End-to-end `create-order` → HMAC `verify` → outbox/direct fallback → idempotent verify → PDF receipt → `/orders`. |
| `pharmacy.PharmacyInvoicePdfServiceTest` | **1** | OpenPDF tax invoice generation for multi-item `PharmacyCommerceOrder`. |

---

## 4. AI Service & Chatbot Automated Test Suites

### 4.1 `apps/ai-service/test_consultation_summary.py` (5/5 Passed)
Verified directly with `./venv/bin/python -m unittest -v test_consultation_summary.py`:
1. `test_summarize_preserves_clinician_fields_when_llm_unavailable`
2. `test_summarize_does_not_fabricate_vitals_or_boilerplate_when_blank`
3. `test_clinician_inputs_survive_conflicting_llm_generation`
4. `test_transcript_cleaning_strips_filler_and_speech_stutter_duplicates`
5. `test_long_transcript_routes_to_map_reduce_and_blocks_hallucinated_vitals`

### 4.2 `apps/chatbot/backend/tests/` (16 PyTest Files · 105 Test Functions) + `test_history_summary.py`
Covers input injection/PII guards (`test_guards.py`), emergency detector (`test_emergency.py`), 10-node workflow (`test_graph.py`), intent routing & Hinglish follow-up (`test_router.py`), hybrid RAG & CRAG isolation (`test_retriever.py`, `test_retrieval_isolation.py`, `test_knowledge_sources.py`), grounded answer generation & price checks (`test_answer_generator.py`), RBAC tools (`test_tools.py`), session/memory privacy (`test_sessions.py`, `test_memory_api.py`, `test_workflow_memory.py`, `test_history_window.py`), FastAPI/SSE streaming (`test_api.py`), LLM timeouts (`test_llm.py`), and safety regressions (`test_chatbot_fixes.py`).

---

## 5. CI Integration & White-Box Analysis

- **GitHub Actions (`.github/workflows/ci.yml`):** Runs on every PR and push to `main_v2`/`main` with three jobs: `backend` (`mvn -B -ntp test`), `frontend` (`npm run build`), and `ai-service` (`python -m compileall`, `import main`, `pytest`).
- **White-Box Basis-Path & CFG Analysis:** Detailed control-flow graphs, cyclomatic complexity $V(G)$, and branch test cases are documented in [white-box-test-report.md](white-box-test-report.md).
