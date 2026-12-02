# Known Gaps, Incomplete Requirements & Restoration Plan — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Purpose

This document tracks **every requirement, test coverage target, security control, and UX detail that is incomplete, deferred, or divergent from the original SRS**, satisfying the project submission requirement for *"Part of the requirements not completed/implemented in the project"*.

---

## 2. Security, Code & Functional Status

### 2.1 Authentication & Security Defects (`AuthDefectsAndEdgeCasesTest` — Resolved Dec 2, 2026)
All five security defects in `apps/backend/src/test/java/com/group6/healthcare/auth/AuthDefectsAndEdgeCasesTest.java` (originating in [AUTH_TEST_REPORT.md](../tests/reports/AUTH_TEST_REPORT.md)) are **now resolved**, `@Disabled` has been removed, and **5/5 tests pass**:

| Defect ID | Requirement | Resolution Implemented & Verified |
|---|---|---|
| **DEFECT-01** | `FR-01` | `AuthService.register()` now explicitly rejects `Role.PHARMACIST` public self-registration (`400 Bad Request`). |
| **DEFECT-02** | `FR-01` | `AuthService.register()` now explicitly rejects `Role.STAFF` public self-registration (`400 Bad Request`), restricting signup to `PATIENT` and `DOCTOR`. |
| **DEFECT-05** | `NFR-01` | Wired `AuthRateLimitService` (per-email lockout + per-IP window, Redis + in-memory fallback) + `RateLimitExceededException` (`429 Too Many Requests` + `Retry-After`) in `AuthService.login()` & `PasswordResetService`, verified in `AuthDefectsAndEdgeCasesTest` (`5/5`), `AuthRateLimitIntegrationTest` (`5/5`), and `AuthRateLimitAndMainV2CoverageTest`. |

### 2.2 Video Consultation Recording Consent Gate (`DR-09`, `FR-10`)
- **Gap:** `requirements.md` (`DR-09`) and `use-cases.md` (`UC-05`) require an explicit recording/transcription consent modal (`"I agree"`) before initializing camera/microphone streams.
- **Actual Code:** `VideoConsultationRoom.tsx` enters waiting/WebRTC flow directly without rendering a blocking consent modal (`SafetyDisclaimer.tsx` exists as unreferenced dead code).
- **Restoration:** Render a blocking consent acknowledgement dialog inside `VideoConsultationRoom.tsx` prior to `navigator.mediaDevices.getUserMedia(...)`, and persist consent timestamp on `ConsultationSession`.

### 2.3 Email SMTP Credentials & Password Reset (`FR-20`, `FR-21`, `US-6.3`)
- **Clarification vs. Earlier Docs:** Earlier drafts of `requirements.md` and `user-stories.md` noted `FR-20` / `US-6.3` as removed due to Gmail SMTP issues on Render. In the current codebase, **the endpoints (`/api/auth/password-reset/request`, `/confirm`), `PasswordResetService`, `V22__password_reset_tokens.sql`, and frontend routes (`/auth/forgot-password`, `/auth/reset-password`) ARE active and wired**.
- **Remaining Operational Gap:** Without `MAIL_USERNAME` and `MAIL_PASSWORD` (Google App Password) configured in the deployment environment, `AuthEmailService` and `PaymentReceiptEmailService` fall back to logging reset links and simulated receipt dispatches to server logs (`application.yml` L67–79).
- **Restoration Checklist:**
  1. Set `MAIL_USERNAME`, `MAIL_PASSWORD` (16-char Gmail App Password), and `APP_BASE_URL=https://smart-healthcare-appointment-wheat.vercel.app` in Render backend environment variables.
  2. Verify SPF/TLS delivery from Render (or switch `spring.mail` host to Resend/SendGrid SMTP relay if Render blocks outbound port 587 on free tier).

### 2.4 WhatsApp Production Meta API & Kafka Broker (`FR-22`, `NFR-08`)
- **WhatsApp (`FR-22`):** `WhatsAppNotificationService` requires `META_WHATSAPP_TOKEN` / `META_PHONE_NUMBER_ID` (or Twilio credentials) in production; when absent, audit logs record `[WHATSAPP] [PENDING]`.
- **Kafka (`docker-compose.yml`):** Broker is disabled by default (`KAFKA_AUTO_STARTUP=false`); notifications run synchronously/directly via `OutboxPublisherService` fallback rather than multi-consumer Kafka partitions.

---

## 3. Testing & Coverage Gaps (100% Coverage Target)

> **Dec 2 Coverage Upgrade:** `jacoco-maven-plugin:0.8.12` is wired in `apps/backend/pom.xml`, backend tests expanded from `156` (`5` skipped) to **251 passing tests across 67 classes (`0` skipped)** achieving **99.3% line (`6,830/6,878`), `99.5%` instruction (`36,119/36,318`), `97.8%` branch (`3,093/3,163`), and `99.1%` method (`1,000/1,009`) coverage** (`99.3%` lines / `97.8%` branches business logic), and `apps/ai-service` tests expanded from `5` to **19 automated tests** (`16` `unittest` + `3` `test_chatbot` `pytest` cases) reaching **99.7% raw (`1,020/1,023`, ~100% executable) statement coverage across all 7 modules** — yielding **99.4% combined executed coverage (`7,850/7,901` lines)** across Backend + AI Service.

| Gap Area | Current State | Remediation Needed for 100% Whole-Repo |
|---|---|---|
| **Residual Backend Lines (`0.7%`)** | `48` missed lines out of `6,878` (`PaymentService` `.env`/IO/SDK catch `17`, `HospitalCsvLoader` IO/missing-CSV `5`, `WhatsAppNotificationService` SSL/trust-manager `7`, `AuthEmailService` `2`, `PasswordResetService` `2`, `HealthcareApplication.main` `2`, `AuthRateLimitService` `1`, `ConsultationService` `1`, `AppointmentService` `1`, impossible JVM algorithm/encoding/URL catches `10`); `pitest-maven` is not wired in `pom.xml`. | Refactor `PaymentService` file watcher behind an injectable config provider if targeting `100%` JVM lines; add `pitest-maven` to recompute mutation scores. |
| **Frontend Automated Tests (`0%`)** | `apps/frontend/package.json` (`35,944` non-blank TS/TSX lines across `75` files) has `tsc`/`vite build` and `oxlint` (`0` errors) but no Jest/Vitest/Playwright runner (`17.6%` Backend+AI+Frontend total). | Add Vitest + React Testing Library for validators/components and Playwright E2E smoke suite against `https://smart-healthcare-appointment-wheat.vercel.app`. |
| **Chatbot Local Run (`apps/chatbot`)** | `16` PyTest files + `test_history_summary.py` (`4,100` Python + `1,449` TS/TSX lines) exist in repo, but `pytest` is not installed in this local environment (`15.6%` 4-app lower bound). | Install `apps/chatbot/requirements.txt` in a dedicated virtualenv and run `pytest --cov=app`. |
| **Live Load Benchmark (`NFR-06`)** | Apache Bench (`ab`) load benchmark against Render/Vercel has not been executed in this audit. | Run the `ab` suite documented in [nfr-test-report.md](testing/nfr-test-report.md) against live deployment and record p95 latencies. |

---

## 4. UI / Navigation Bugs & Exposed Test Helpers

Identified during full source inspection of `apps/frontend/src/`:
1. **Broken `/pharmacy/cart` Redirect:** `AppointmentDetail.tsx` (L84), `PatientHistoryPage.tsx` (L95), and `MyPrescriptions.tsx` (L170) navigate to `/pharmacy/cart` instead of `/cart`, bouncing users to `/`.
2. **Broken `/doctor#prescriptions` & Landing Anchors:** `Header.tsx` links to `/doctor#prescriptions` (unhandled in `DoctorDashboard.tsx`) and `#for-hospitals` / `#emergency` (missing in `LandingPage.tsx`), and routes `ADMIN`/`PHARMACIST` mobile profile clicks to `PATIENT`-only `/profile`.
3. **Hardcoded ₹500 Booking Fee:** `PatientTriageBooking.tsx` (L466–482) & `AppointmentConfirmedView.tsx` (L1271) hardcode `50000` paise (`₹500.00`) instead of charging the selected doctor's `consultationFee`.
4. **Test/Demo Bypasses Active in Production UI:**
   - `AuthPage.tsx`: 1-click Demo Login buttons with offline mock user fallback.
   - `PatientTriageBooking.tsx`: `"Instant Pass (Dev/Test)"` checkout button & `TEST_COUPONS`.
   - `CancelRefundModal.tsx`: Visible `🧪 Test Mode` simulated hours buttons (`30h`, `18h`, `8h`, `2h`).
   - `PharmacyCheckoutPage.tsx`: `"Instant Test / Sandbox Payment"` & `"Sandbox Testing Waiver"` (`forceBuy`) for Rx-required medicines.
   *(Must be gated behind `import.meta.env.DEV` or an explicit `VITE_ENABLE_SANDBOX_UI` flag before public clinical launch.)*

---

## 5. Explicitly Deferred / Out-of-Scope Requirements (Post-Course Backlog)

From [requirements.md](requirements.md) (§5) and [user-stories.md](user-stories.md):
- Insurance claim adjudication & TPA integration
- Multi-language UI (Hindi, Gujarati) — *note: Chatbot query understanding handles basic Hinglish, but UI chrome is English-only*
- External eRx forwarding to third-party pharmacies outside PulseCare
- National Digital Health Mission (ABDM / NDHM) health-ID integration
- Continuous remote patient vitals monitoring & diagnostic lab test ordering
- Web Push / Firebase notifications replacing 8–15s polling
- Cryptographic PKI/eSign digital signature certificates for PDF prescriptions
- Admin review moderation (flagging/hiding inappropriate doctor reviews)
- Full WebRTC end-to-end media key exchange / multi-party call recording archive

