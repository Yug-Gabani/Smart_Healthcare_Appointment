# Known Gaps, Incomplete Requirements & Restoration Plan — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Purpose

This document tracks **every requirement, test coverage target, security control, and UX detail that is incomplete, deferred, or divergent from the original SRS**, satisfying the project submission requirement for _"Part of the requirements not completed/implemented in the project"_.

---

## 2. Security, Code & Functional Status

### 2.1 Authentication & Security Defects (`AuthDefectsAndEdgeCasesTest` — Resolved Dec 2, 2026)

All five security defects in `apps/backend/src/test/java/com/group6/healthcare/auth/AuthDefectsAndEdgeCasesTest.java` (originally flagged in [auth-test-report.md](testing/auth-test-report.md)) are **now resolved**, `@Disabled` has been removed, and **5/5 tests pass**:

| Defect ID     | Requirement | Resolution Implemented & Verified                                                                                                                                                                                                                                                                                                                             |
| ------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **DEFECT-01** | `FR-01`     | `AuthService.register()` now explicitly rejects `Role.PHARMACIST` public self-registration (`400 Bad Request`).                                                                                                                                                                                                                                               |
| **DEFECT-02** | `FR-01`     | `AuthService.register()` now explicitly rejects `Role.STAFF` public self-registration (`400 Bad Request`), restricting signup to `PATIENT` and `DOCTOR`.                                                                                                                                                                                                      |
| **DEFECT-05** | `NFR-01`    | Wired `AuthRateLimitService` (per-email lockout + per-IP window, Redis + in-memory fallback) + `RateLimitExceededException` (`429 Too Many Requests` + `Retry-After`) in `AuthService.login()` & `PasswordResetService`, verified in `AuthDefectsAndEdgeCasesTest` (`5/5`), `AuthRateLimitIntegrationTest` (`5/5`), and `AuthRateLimitAndMainV2CoverageTest`. |

### 2.2 Video Consultation Recording Consent Gate (`DR-09`, `FR-10` — UI Gate Implemented, Optional Audit Timestamp Pending)

- **UI Gate (Resolved Dec 3, 2026):** `VideoConsultationRoom.tsx` now enforces a blocking pre-join **Telehealth Privacy & Consent** dialog (`Before Joining Your Video Consultation`) requiring explicit checkbox acknowledgement + `"I Agree & Join Consultation"` before `navigator.mediaDevices.getUserMedia(...)`, WebRTC signaling, Speech-to-Text transcription, or session activation begins, with `"Decline & Go Back"` exiting cleanly (covered in `apps/frontend/tests/ui/videoConsultationConsent.test.tsx`).
- **Remaining Optional Audit Enhancement:** Consent state is currently client-session gated; persisting a server-side consent timestamp column on `ConsultationSession` (`POST /api/v1/consultations/appointments/{id}/consent`) remains an optional future backend audit enhancement (and `SafetyDisclaimer.tsx` remains unreferenced dead code).

---

## 3. Testing & Coverage Gaps (100% Coverage Target)

> **Dec 3 Coverage & Verification Status:** `jacoco-maven-plugin:0.8.12` and `pitest-maven:1.17.3` are wired in `apps/backend/pom.xml`, backend tests stand at **283 passing tests across 73 classes (`0` skipped)** achieving **100.00% line (`7,519/7,519`), `100.00%` instruction (`39,499/39,499`), `100.00%` branch (`3,577/3,577`), and `100.00%` method (`1,072/1,072`) coverage** (`257` classes), `apps/ai-service` runs **26 passing tests** with **100.00% statement (`1,112/1,112`) and branch (`346/346`) coverage**, `apps/chatbot` runs **266 passing tests** with **100.00% statement (`2,716/2,716`) and branch (`822/822`) coverage** across all `57` modules, and `apps/frontend` passes **22/22** Node TS unit tests (**100.00%** line `1,905/1,905` & branch `481/481` coverage across `10` core TS modules) plus **20/20** Vitest + React Testing Library UI component tests (`617/617` combined passing tests).

| Gap Area                               | Current State                                                                                                                                                                                                                                                                  | Remediation Needed                                                                                                               |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------- |
| **Frontend TSX Line Coverage & E2E**   | `20/20` Vitest UI component tests (`tests/ui/*.test.tsx`) and a Playwright spec (`tests/e2e/pulsecare.spec.ts`) exist, and `npm run lint` (`0` errors) + `npm run build` succeed, but full `.tsx` UI line/branch coverage instrumentation and a live Playwright run remain pending. | Wire `@vitest/coverage-v8` across `src/components/*.tsx` and execute `npm run test:e2e` against a running full-stack instance.   |
| **Live Deployment `ab` Load Test**     | Local JMeter load testing (`run-20261202-235448`, `1,251` samples, APDEX `0.965`) is documented, but the Apache Bench (`ab`) benchmark against live Render/Vercel URLs has not been executed in this offline audit.                                                           | Run the `ab` suite documented in [nfr-test-report.md](testing/nfr-test-report.md) against live deployment and record p95 metrics. |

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
     _(Must be gated behind `import.meta.env.DEV` or an explicit `VITE_ENABLE_SANDBOX_UI` flag before public clinical launch.)_

---

## 5. Explicitly Deferred / Out-of-Scope Requirements (Post-Course Backlog)

From [requirements.md](requirements.md) (§5) and [user-stories.md](user-stories.md):

- Insurance claim adjudication & TPA integration
- Multi-language UI (Hindi, Gujarati) — _note: Chatbot query understanding handles basic Hinglish, but UI chrome is English-only_
- External eRx forwarding to third-party pharmacies outside PulseCare
- National Digital Health Mission (ABDM / NDHM) health-ID integration
- Continuous remote patient vitals monitoring & diagnostic lab test ordering
- Web Push / Firebase notifications replacing 8–15s polling
- Cryptographic PKI/eSign digital signature certificates for PDF prescriptions
- Admin review moderation (flagging/hiding inappropriate doctor reviews)
- Full WebRTC end-to-end media key exchange / multi-party call recording archive
- Lab Discovery & Booking: Enable patients to find nearby diagnostic laboratories, explore available lab tests, compare services, and book appointments.
- Expert Q&A and Patient Discussion Forum: Create a community platform where patients can post health-related questions and receive answers from verified doctors.
- Health Insurance Integration: Add an insurance provider module to allow patients to explore supported insurance providers, view coverage details, and manage insurance information.
