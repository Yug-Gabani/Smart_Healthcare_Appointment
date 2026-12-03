# GUI Testing & Usability Evaluation — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Target Web Application:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)  
**Frontend Stack:** React 19 · TypeScript · Vite 8 · React Router 7 · Framer Motion · GSAP · Tailwind/CSS Custom Tokens  

---

## 1. Automated Frontend Build, Component & Static Verification

`apps/frontend/package.json` includes a Node native unit test runner (`npm test`) for TypeScript service/utility/API modules, a Vitest + React Testing Library UI component suite (`npm run test:ui`), and a Playwright E2E browser configuration (`playwright.config.ts` / `tests/e2e/pulsecare.spec.ts`). GUI verification combines:
1. **Verified TypeScript Unit Suite (`npm test`):** `22 / 22` passing tests across `9` suites achieving `100.00%` line (`1,905/1,905`), branch (`481/481`), and function (`175/175`) coverage across `10` core TS service/utility/API/motion modules (`api.ts`, `chatbotApi.ts`, `bookingDraft.ts`, `appointmentStatus.ts`, `doctorInitials.ts`, `passwordValidator.ts`, `phoneValidator.ts`, `pharmacyCartUtils.ts`, `animations.ts`, `motion/presets.ts`).
2. **Verified React UI Component Suite (`npm run test:ui`):** `20 / 20` passing Vitest (`@testing-library/react`) tests across `4` files (`authAndModals.test.tsx`, `chatbotAndApp.test.tsx`, `coreComponents.test.tsx`, `modalsAndHeader.test.tsx`).
3. **Verified TypeScript & Production Bundle Build:** `npm run build` (`tsc -b && vite build`) executed cleanly (**2,410 modules transformed**, built in **417 ms**, bundle `dist/assets/index-C7TsQmCP.js` `306.36 kB` gzip).
4. **Verified Static Lint Check:** `npm run lint` (`oxlint`) executed on **94 files** across 116 rules with **0 errors** (`81` non-blocking warnings in hook dependency arrays / `setState` in effects).
5. **Structured Manual GUI Test Cases & Heuristic Audit:** Documented below across every route and interactive modal (plus Playwright spec `tests/e2e/pulsecare.spec.ts` for live full-stack runs).

---

## 2. GUI Test Cases Matrix

### 2.1 Navigation, Authentication & Role Routing

| GUI ID | Route / Component | Action / Test Steps | Expected Visual & Behavioral Result | Status |
|---|---|---|---|---|
| **GUI-01** | `/` (`LandingPage.tsx`, `Header.tsx`) | Open `https://smart-healthcare-appointment-wheat.vercel.app` as guest; inspect capsule header, hospital quick-search (defaults `Ahmedabad`), and footer. | Soft Mint `#eaf6f2` canvas loads; hospital search debounces 300ms and opens `HospitalPreviewModal`; desktop & mobile hamburger menus open cleanly. | Ready / Manual |
| **GUI-02** | `BodyMapHero.tsx` | Hover/click hotspots on Front (`9`) & Back (`5`) anatomy views; press `←` / `→` arrow keys; click `"Can't find it on the figure?"`. | Active hotspot highlights; keyboard arrow navigation cycles regions; clicking `"Start triage"` routes to `/book` with pre-populated complaint. | Ready / Manual |
| **GUI-03** | `/signup` (`AuthPage.tsx`, `PasswordStrengthMeter.tsx`) | Toggle between `PATIENT` and `DOCTOR`; type weak password `"abc"`, then `"PulseCare@2026"`; enter invalid phone `"abc"`. | Strength meter updates live (`weak` → `strong` 5/5 checks); DOCTOR toggle reveals Specialty dropdown, `HospitalAutocomplete`, and Registration Number field; invalid inputs block submit inline. | Ready / Manual |
| **GUI-04** | `/auth/forgot-password` & `/auth/reset-password` | Click `"Forgot password?"` on `/login`; switch between `OTP` (email → 6-digit OTP verify → new password) and `Instant Reset` modes; also test `/auth/reset-password?token=...`. | `ForgotPasswordPage` enforces `PasswordStrengthMeter` + confirmation match across `/password-reset/otp-request`, `/verify-otp`, `/confirm-otp`, and `/instant` flows; `ResetPasswordPage` handles token links. | Ready / Manual |
| **GUI-05** | `ProtectedRoute.tsx` | As `PATIENT`, manually navigate to `/doctor` or `/admin`; as guest, navigate to `/book`. | Cross-role access silently redirects to user's home dashboard (`/patient`); guest redirects to `/login?next=%2Fbook`. | Ready / Manual |

### 2.2 Pre-Visit Triage, Slot Hold & Payment Checkout

| GUI ID | Route / Component | Action / Test Steps | Expected Visual & Behavioral Result | Status |
|---|---|---|---|---|
| **GUI-06** | `/book` (`PatientTriageBooking.tsx`) | Step through all 6 triage screens (`chiefComplaint` → `symptoms` → `durationDays` → `painLevel` 0–10 → red flags → review + PDF upload). | Progress bar advances 1–6; Back button preserves prior entries; `chestPain=true` renders `EMERGENCY` banner + `"Call 108 / 112"` + DR-15 advisory disclaimer. | Ready / Manual |
| **GUI-07** | `/book` Draft Persistence (`bookingDraft.ts`) | Fill steps 1–3, reload browser tab (or sign out and back in within 24h) without completing payment. | Draft restores automatically to the same step/fields without losing entered symptoms (no payment secrets stored). | Ready / Manual |
| **GUI-08** | `/book` Checkout & `CouponFeedbackModal` | Select doctor & slot; observe 600s hold timer; apply `PULSE50`; click Razorpay (or Instant Pass in test mode). | Discount updates payable total (`₹500` → `₹250`); `AppointmentConfirmedView` shows calendar export (`.ics` / Google), PDF receipt download, and 3s polling `PipelineAuditModal`. | Ready / Manual |

### 2.3 Patient Dashboard, Queue, Records, Prescriptions & Refunds

| GUI ID | Route / Component | Action / Test Steps | Expected Visual & Behavioral Result | Status |
|---|---|---|---|---|
| **GUI-09** | `/appointments` & `CancelRefundModal.tsx` | Click **Cancel** on an upcoming `BOOKED` appointment; toggle `🧪 Test Mode` time chips (`30h`, `18h`, `8h`, `2h`); confirm cancel. | Modal displays exact refund tier (`100%`, `50%`, `25%`, `0%`), frees slot, and displays simulated/live Razorpay refund ID with copy button. | Ready / Manual |
| **GUI-10** | `/appointments` (`MyAppointments.tsx`) + `NotificationDrawer.tsx` | Check in during `-15m` window or accept Early Consultation Invitation; watch notification bell & drawer. | Appointment enters `WAITING` badge; doctor claim triggers toast, audio chime, and unread badge in `NotificationDrawer` within 8s. | Ready / Manual |
| **GUI-11** | `/patient/records` (`PatientRecordsVault.tsx`) | Drag-and-drop PDF/PNG under `BLOOD_REPORT` / `MRI` / `XRAY`, filter by category, open `MedicalDocumentPreviewModal`, delete item. | Upload succeeds (`<=10 MB`), preview modal renders image/PDF cleanly, delete confirms and removes row. | Ready / Manual |
| **GUI-12** | `/history` & `/prescriptions` (`PatientHistoryPage.tsx`, `MyPrescriptions.tsx`) | Open `/history` KPI tiles and `/prescriptions`; download signed Rx PDF; click `"Book follow-up"` `SlotPickerModal`. | Chronological timeline renders visits/triages/Rx; PDF opens in new tab; follow-up modal filters slots for same doctor. *(See known `/pharmacy/cart` bug in §4.)* | **Defect Found** |
| **GUI-13** | `/profile` (`PatientProfile.tsx`) | Update blood group, allergies, emergency contact; click GDPR Data Export; test Delete Account modal. | Profile saves cleanly; Export downloads JSON bundle; Delete Account button remains disabled until exact `"DELETE"` is typed. | Ready / Manual |

### 2.4 Doctor, Telehealth Video, Admin & Pharmacy Portals

| GUI ID | Route / Component | Action / Test Steps | Expected Visual & Behavioral Result | Status |
|---|---|---|---|---|
| **GUI-14** | `/doctor/profile` & `/doctor` (`DoctorDashboard.tsx`) | Approved doctor configures weekly schedule (`15/20/30/45/60` min), adds a leave date, checks Live Waiting Queue & AI Queue Advisor; suspended doctor edits & re-applies on `/doctor/profile`; `/doctors` uses searchable hospital dropdown. | Schedule generates 30-day forward slots in clinic timezone (`Asia/Kolkata`) skipping leave dates & softly deactivating old referenced slots (`V33`); suspended doctors can resubmit for admin review; `/doctors` filters via compact searchable hospital dropdown. | Ready / Manual |
| **GUI-15** | `PrescriptionEditor.tsx` | Open editor on active appointment; try signing empty Rx; add medication + meal chips; Save Draft → Sign → Void with blank/valid reason. | Empty sign shows validation error; `SIGNED` disables all fields except **Void**; blank void reason blocked; valid void creates `VOIDED` record + unlocks new `DRAFT`. | Ready / Manual |
| **GUI-16** | `/consultation/:appointmentId` (`VideoConsultationRoom.tsx`) | Join as Patient and Doctor within `-15m..+45m`; inspect blocking DR-09 consent gate before capture; click `"I Agree & Join Consultation"` (or `"Decline & Go Back"`); test mic/video toggle, screen share, live chat, Web Speech STT captions, and End Consultation. | Blocking pre-join consent dialog prevents `getUserMedia`/STT/call start until checkbox + `"I Agree & Join Consultation"` are confirmed; local video (or fallback) connects via P2P WebRTC; ending call displays 5-section LangGraph summary. *(Component test in `tests/ui/videoConsultationConsent.test.tsx`.)* | Ready / Manual |
| **GUI-17** | `/admin` & `/admin/doctors` (`AdminDashboard.tsx`, `AdminDoctors.tsx`, `AdminAnalyticsPanel.tsx`) | Inspect KPI cards; filter `PENDING` doctors; inspect slide-over drawer; approve/suspend with reason; switch Analytics (`3M/6M/12M`) & download CSVs. | Charts render SVG bars/donut cleanly; Reject/Suspend require non-blank reason; CSV downloads open cleanly in Excel/Sheets with UTF-8 BOM. | Ready / Manual |
| **GUI-18** | `/store`, `/cart`, `/checkout`, `/pharmacy` | Browse/filter `OTC`/`RX` medicines on `/store`; update `/cart` qty toward ₹500 free delivery bar; checkout on `/checkout`; transition legacy order on `/pharmacy`. | Cart subtotal and delivery fee recalculate live; order moves to `/orders/pharmacy` with Tax Invoice PDF; Pharmacist transitions `NEW -> DISPENSED -> PICKED_UP`. | Ready / Manual |
| **GUI-19** | `ChatWidget.tsx` & `ChatWindow.tsx` | Open floating widget; test quick-reply chips; submit query + `Escape` key; expand/collapse drawer; submit feedback modal. | SSE tokens stream incrementally; citations expand cleanly; `Escape` closes window; feedback submits `201`. | Ready / Manual |

---

## 3. Nielsen's 10 Usability Heuristics Evaluation (`NFR-09`)

| Heuristic | Rating | Observed Implementation Evidence |
|---|---|---|
| **1. Visibility of System Status** | **Good** | 6-step triage progress bar (`PatientTriageBooking`), 600s Redis hold countdown, 5-bar `PasswordStrengthMeter`, live queue status pills, and 3s `PipelineAuditModal` channel tracker. |
| **2. Match Between System & Real World** | **Good** | Interactive anatomical `BodyMapHero`, human-readable meal timing chips (`Before Breakfast`, `After Dinner`), and plain-language urgency levels (`EMERGENCY / URGENT / ROUTINE`). |
| **3. User Control & Freedom** | **Good** | Back button across triage sub-steps, 24h autosaved booking draft (`bookingDraft.ts`), Draft/Discard/Void prescription controls, and appointment reschedule without re-paying. |
| **4. Consistency & Standards** | **Needs Polish** | Uniform "Soft Mint" `#eaf6f2` / `#0f766e` design system across views, **but** emergency helpline numbers differ across screens (`108/112` in Triage vs `112/911` in Chatbot) and dead links exist (see §4). |
| **5. Error Prevention** | **Good** | Confirm dialogs on `"DELETE"` account deletion, empty-Rx sign block, mandatory void/reject/suspend reasons, and 2-phase slot hold preventing checkout collisions. |
| **6. Recognition Rather Than Recall** | **Good** | `COMMON_SYMPTOMS` chips, `HospitalAutocomplete`, `CustomSelect` searchable specialties, `SlotPickerModal`, and pre-filled delivery addresses on pharmacy checkout. |
| **7. Flexibility & Efficiency of Use** | **Good** | URL shortcut booking (`/book?specialty=...&doctorId=...`), doctor queue scope tabs, 1-click follow-up booking from prescriptions, and CSV exports. |
| **8. Aesthetic & Minimalist Design** | **Good** | Clean card spacing, one-question-at-a-time triage reducing cognitive overload (`NFR-09`), and slide-over detail drawers avoiding full-page context loss. |
| **9. Help Users Recognize, Diagnose, and Recover from Errors** | **Good** | Clear 409 slot-conflict banner, microphone/camera blocked fallback stream, inline field validation, and automatic silent token refresh on `401`. |
| **10. Help & Documentation** | **Good** | Integrated floating AI `ChatWidget` with RAG FAQ/policy lookup, DR-15 safety disclaimers, and tooltipped refund policy tiers. |

---

## 4. GUI & Navigation Defects Identified During Code Review

1. **Broken Route Redirect on `"Order Prescribed Medicines"` (High UX Bug):** `AppointmentDetail.tsx` (L84), `PatientHistoryPage.tsx` (L95), and `MyPrescriptions.tsx` (L170) call `navigate('/pharmacy/cart')`, which is not defined in `App.tsx` (the registered route is `/cart`), causing the wildcard `*` route to bounce users back to `/`.
2. ~~**Missing Pre-Call Recording Consent Gate (`DR-09`):**~~ **Resolved (Dec 3, 2026):** `VideoConsultationRoom.tsx` now displays a blocking pre-join consent dialog requiring explicit acknowledgement before `getUserMedia`, WebRTC signaling, Speech-to-Text, or session auto-start runs (client-side gate; optional server-side timestamp tracked in [known-gaps.md](../known-gaps.md)).
3. **Broken Doctor Navigation Anchor (`Header.tsx` L278):** Clicking `/doctor#prescriptions` navigates to `/doctor`, where `DoctorDashboard.tsx` only switches on `#availability`, `#patients`, and `#transcripts` (falling back to queue).
4. **Broken Landing Anchors & Mobile Profile Link:** `Header.tsx` (`#for-hospitals`) and `BodyMapHero.tsx` (`#emergency`) point to hash IDs not present in `LandingPage.tsx`; `Header.tsx` mobile menu routes `ADMIN` and `PHARMACIST` users to `PATIENT`-gated `/profile`.
5. **Hospital Route Role Gate & Hardcoded ₹500 Fee:** `/hospitals` and `/hospitals/:id` are restricted to `PATIENT` despite public API endpoints; `PatientTriageBooking.tsx` (L466–482) hardcodes `50000` paise (`₹500.00`) instead of dynamically reading every doctor's `consultationFee`.
6. **Legacy Dead Components:** `AuthModal.tsx`, `ExplainTriage.tsx`, and `SafetyDisclaimer.tsx` remain unreferenced in `apps/frontend/src/components/`.

