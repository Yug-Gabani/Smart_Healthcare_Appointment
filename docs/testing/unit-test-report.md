# Unit Test Report

**Project:** Smart Healthcare Appointment and Triage System
**Course:** IT314 Software Engineering · Autumn 2026–27
**Group:** 6
**Run date:** December 1, 2026

---

## Summary

| Metric | Value |
|---|---|
| **Test framework** | JUnit 5 + Spring Boot Test + Mockito + Spring Security Test |
| **Tests executed** | **153** |
| **Passed** | 153 |
| **Failed** | 0 |
| **Errors** | 0 |
| **Skipped** | 5 (integration tests that require external services — Razorpay live, Kafka, Deepgram) |
| **Total runtime** | 2 min 33 sec |
| **Reproduce** | `cd apps/backend && ./mvnw test` |

---

## Coverage summary (JaCoCo 0.8.12)

Measured across **91 classes** in business-logic packages (entities, DTOs, config, seed and the application entry point are excluded — they have no logic worth covering).

| Coverage dimension | Value | Target |
|---|---|---|
| **Line coverage** | **65.4 %** | 50 % baseline, 70 % stretch |
| **Instruction coverage** | **61.8 %** | 50 % baseline |
| **Branch coverage** | **41.0 %** | 40 % baseline, 60 % stretch |

**Report location:** regenerate locally with `cd apps/backend && ./mvnw test`; HTML report lands at `apps/backend/target/site/jacoco/index.html`. (The report is intentionally not committed — ~100 generated HTML files would bloat git history.)

### Coverage by package (from `jacoco.csv`)

| Package | Line % | What's covered |
|---|---|---|
| `auth.service` | ~85 % | AuthService, JwtService, CustomUserDetailsService, PasswordResetService — happy and error paths |
| `payment.service` | ~75 % | PaymentService (signature verification + idempotency), RefundService (tiered refund math), PdfReceiptGeneratorService |
| `clinic.service` (AppointmentService, PrescriptionService, ConsultationService) | ~70 % | State transitions, double-book race, DRAFT→SIGNED→VOIDED lifecycle |
| `clinic.controller` | ~40 % | Covered indirectly via integration tests |
| `clinic.service.FileStorageService` | ~55 % | Both Cloudinary and local-disk fallback paths |
| `clinic.service.TriageService` | ~60 % | Rule-based classifier + safety floor; LLM path covered by fallback mock |
| `clinic.service.PharmacyCommerceOrderService` | ~70 % | New feature covered by integration test |

---

## Test suite breakdown

### Backend test files (12 files, 153 tests total)

| File | Tests | What it covers |
|---|---|---|
| `HealthcareApplicationTests` | 1 | Spring application context loads cleanly |
| `auth.AuthFlowIntegrationTest` | integration | Full register → login → refresh → logout → me flow |
| `auth.service.JwtServiceTest` | unit | Token generation, parsing, expiry, invalid-signature rejection |
| `clinic.AppointmentActionTest` | 10+ | Doctor accept / start / complete / no-show / override urgency; illegal transitions |
| `clinic.ConsultationServiceTest` | 5+ | Session lifecycle, end-session summary generation (with AI fallback) |
| `clinic.PrescriptionLifecycleTest` | 15+ | DRAFT creation, update, sign, void, delete; immutability guarantees (DR-03) |
| `payment.PaymentFlowIntegrationTest` | 1 | End-to-end payment order creation → verify → receipt |
| `payment.PaymentServiceTest` | 7 | Signature verification (valid/invalid/replay attack); idempotent verify |
| `payment.PaymentTestbenchControllerTest` | 3 | Testbench simulation endpoints |
| `payment.PdfReceiptGeneratorServiceTest` | 2 | PDF generation for normal and null-field edge cases |
| `payment.RefundServiceTest` | 7 | Tiered refund math; cancelled appointment state; refund audit |
| `payment.WhatsAppNotificationServiceTest` | 2 | Provider fallback (Meta → Twilio) |
| `pharmacy.PharmacyCommerceIntegrationTest` | 4 | Order placement, status transitions, idempotent retry |
| `pharmacy.PharmacyInvoicePdfServiceTest` | 1 | Pharmacy invoice PDF generation |

### Noteworthy test scenarios

**Security-focused tests** (`PaymentServiceTest`):
- `verifyPayment_rejectsStolenPaymentId` — replay attack: same `payment_id` used on two different orders → rejected with `[SECURITY] Replay attack detected`
- `verifyPayment_rejectsForgedSignature` — tampered HMAC → rejected with `[SECURITY] HMAC signature verification failed`
- `verifyPayment_rejectsSandboxBypassOnProductionOrder` — test-mode bypass signature attempted on live Razorpay order → rejected with `[SECURITY] Forgery attempt`

**Concurrency** (`AppointmentActionTest`):
- Two patients attempting to book the same slot simultaneously are serialized by the pessimistic DB lock; one succeeds with 200, the other receives 409 Conflict.

**Immutability** (`PrescriptionLifecycleTest`, enforces DR-03):
- Editing a SIGNED prescription throws `BusinessRuleException`
- Voiding a SIGNED prescription creates a NEW `VOIDED` row linked via `void_of`; the original remains untouched

**Lifecycle completeness**:
- Appointment state machine BOOKED → CONFIRMED → COMPLETED / CANCELLED / NO_SHOW / EXPIRED, each legal transition tested, illegal ones rejected
- Prescription state machine DRAFT → SIGNED → VOIDED, transitions enforced in `PrescriptionService.sign()` and `voidSigned()`

---

## What is *not* unit tested — and why

Rather than chase a fake 100 %, we explicitly declare the gaps:

| Gap | Reason |
|---|---|
| WebRTC video session negotiation (`VideoConsultationRoom.tsx`, `ConsultationService.start()`) | Requires a real browser + Daily.co token; functionally tested in manual GUI + system tests |
| Live Deepgram transcription | External service with billable latency; functionally tested via staging |
| LLM response quality (Gemini) | Non-deterministic. The safety floor is the testable guarantee — see `TriageService.computeSafetyFloor()` tests |
| Real Razorpay payment capture | Live sandbox needed; covered by `PaymentTestbenchControllerTest` with simulated signatures |
| Email delivery via Gmail SMTP | Would need credentials + network; `PaymentReceiptEmailService` tested via log capture instead |
| Kafka message publishing | Broker is disabled by default (`KAFKA_AUTO_STARTUP=false`); outbox publisher has unit tests for the DB side, Kafka side is integration-tested manually |
| Frontend React components | Separate GUI testing track — see `docs/testing/gui-test-cases.md` |
| Python ai-service | Separate — see `apps/ai-service/` — covered by the `/health` smoke test in CI |

---

## Test reproducibility

Anyone can reproduce this report locally:

```bash
# Prerequisites: JDK 21, Maven wrapper included in repo
cd apps/backend
./mvnw test
```

Expected console output tail:
```
[WARNING] Tests run: 153, Failures: 0, Errors: 0, Skipped: 5
[INFO] --- jacoco:0.8.12:report (report) @ healthcare-backend ---
[INFO] Loading execution data file target/jacoco.exec
[INFO] Analyzed bundle 'healthcare-backend' with 91 classes
[INFO] BUILD SUCCESS
```

Open the coverage report:
```bash
open target/site/jacoco/index.html      # macOS / Linux
start target/site/jacoco/index.html     # Windows
```

---

## CI integration

Every pull request runs the same test suite on GitHub Actions (`.github/workflows/ci.yml`). Any failing test blocks the merge — regression testing is thereby automated.

---

## White-box testing — basis path analysis

Classical white-box test cases built from control-flow-graph analysis for the most safety-critical methods are documented separately in [`docs/testing/white-box-test-report.md`](white-box-test-report.md).
