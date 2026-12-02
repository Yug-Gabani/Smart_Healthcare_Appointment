# Known Gaps, Incomplete Requirements & Restoration Plan — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Purpose

This document tracks **every requirement, test coverage target, security control, and UX detail that is incomplete, deferred, or divergent from the original SRS**, satisfying the project submission requirement for *"Part of the requirements not completed/implemented in the project"*.

---

## 2. Unimplemented / Open Security & Functional Gaps

### 2.1 Open Authentication & Security Defects (`AuthDefectsAndEdgeCasesTest`)
Five defect-discovery tests were written in `apps/backend/src/test/java/com/group6/healthcare/auth/AuthDefectsAndEdgeCasesTest.java` (documented in [AUTH_TEST_REPORT.md](../tests/reports/AUTH_TEST_REPORT.md)). Two were subsequently fixed (weak password regex + phone format validation, now verified in `AuthFlowIntegrationTest`), while **three remain open** and the defect class remains `@Disabled`:

| Defect ID | Requirement | Current Behavior | Required Fix |
|---|---|---|---|
| **DEFECT-01** | `FR-01` | `AuthService.register()` (L59) blocks only `Role.ADMIN`; public signup with `Role.PHARMACIST` succeeds (`201`). | Add `Role.PHARMACIST` check in `AuthService.register()` (`Role.ADMIN \|\| Role.PHARMACIST \|\| Role.STAFF`). |
| **DEFECT-02** | `FR-01` | Public signup with `Role.STAFF` succeeds (`201`) even though `STAFF` has no portal routes. | Restrict public `/api/auth/register` strictly to `Role.PATIENT` and `Role.DOCTOR`. |
| **DEFECT-05** | `NFR-01` | Rapid failed logins return `401` indefinitely with no throttling or temporary lockout (`429 Too Many Requests`). | Add Redis / Bucket4j / `AuthenticationFailureBadCredentialsEvent` sliding-window lockout after 5 failed attempts. |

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

| Gap Area | Current State | Remediation Needed |
|---|---|---|
| **100% Code Coverage Target** | Not achieved (`65.4%` historical JaCoCo line coverage, `41.0%` branch coverage); `jacoco` and `pitest` plugins are not wired in `apps/backend/pom.xml`. | Add `jacoco-maven-plugin` & `pitest-maven` to `pom.xml` and expand unit tests for uncovered service/controller branches. |
| **`TriageService` & `TriageController`** | **0 dedicated JUnit tests** (`0%` mutation score on 95 mutants in `TriageService`). | Implement `TriageServiceTest` covering the 10 white-box basis paths defined in [white-box-test-report.md](testing/white-box-test-report.md). |
| **`AppointmentService` Sprint 6 Paths** | `reschedule()` and `bookFollowUp()` lack dedicated JUnit tests (`AppointmentService` 29% mutation score). | Expand `AppointmentActionTest` with reschedule slot-swap, max-reschedule limit, and follow-up linkage tests. |
| **Frontend Automated Tests** | `apps/frontend/package.json` has no Jest/Vitest/Playwright runner (`0` automated GUI spec files). | Add Vitest + React Testing Library for validators/drafts and Playwright E2E smoke suite against `https://smart-healthcare-appointment-wheat.vercel.app`. |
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

