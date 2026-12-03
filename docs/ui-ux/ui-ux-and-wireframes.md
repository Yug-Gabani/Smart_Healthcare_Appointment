# UI/UX Design & Wireframes — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Visual Design System ("Soft Mint" Theme)

Verified directly from `apps/frontend/src/index.css` (`[data-surface="warm"]`, `[data-theme="light"]`), `index.html`, and `animations.css`:

| Token Category | Token Name | Value | Usage |
|---|---|---|---|
| **Canvas & Surface** | `--canvas` | `#eaf6f2` | Page background canvas |
| | `--surface` / `--surface-raised` | `#ffffff` | Cards, drawers, modals, capsule header |
| | `--accent-soft` / `--info` | `#ccebe3` / `#eaf6f2` | Subtle highlighted badges & callouts |
| **Borders** | `--border` / `--border-strong` | `#d9ece7` / `#c2e2db` | Card borders & active inputs |
| **Brand & Actions** | `--primary` / `--primary-hover` | `#0f766e` / `#115e59` | Primary CTAs, active nav, teal medical accent |
| | `--accent` / `--accent-hover` | `#ff6b5b` / `#fa5543` | Warm coral secondary highlights & emergency urgency |
| **Status Semantic** | `--success` / `--warning` / `--danger` | `#0f766e` / `#f59e0b` / `#dc2626` | Routine/Urgent/Emergency & verification badges |
| **Typography Ink** | `--ink` / `--ink-body` / `--ink-muted` | `#0b3f3a` / `#52736d` / `#8aa39d` | Headings, body copy (`15px`, `1.55` line-height), captions |
| **Fonts** | `--font-sans` | `'Space Grotesk', ui-sans-serif, system-ui` | Primary UI & display typography |
| | `--font-mono` | `'JetBrains Mono', monospace` | Token/order IDs, timestamps, OTP/metrics |
| **Geometry & Depth** | `--radius-card` / `--radius-btn` / `--radius-pill` | `14px` / `14px` / `9999px` | Consistent rounded card/button & pill navigation language |
| **Motion** | `animations.css` + Framer Motion + GSAP | `PageTransition`, `.hover-lift`, `.btn-swoosh` | Respects `@media (prefers-reduced-motion: reduce)` |

---

## 2. Information Architecture & Route Sitemap (`App.tsx`)

```text
/ (LandingPage for Guest/Patient; role-redirects Doctor -> /doctor, Admin -> /admin, Pharmacist -> /pharmacy)
├── Public Routes
│   ├── /login, /signup             -> AuthPage (Login, Patient/Doctor Signup, Strength Meter, Demo Login)
│   ├── /auth/forgot-password       -> ForgotPasswordPage (6-Digit OTP Verification & Instant Reset Modes)
│   ├── /auth/reset-password        -> ResetPasswordPage (?token=...)
│   ├── /doctors                    -> DoctorListingPage (10-Specialty Grid + Searchable Hospital Dropdown + Profile Drawer)
│   ├── /store                      -> PharmacyStore (Medicine Catalog, OTC/RX filters)
│   └── /cart                       -> PharmacyCartPage (Free ₹500 Delivery Bar)
│
├── Patient Portal (PATIENT)
│   ├── /patient                    -> PatientDashboard (Next Visit, Summary Cards, Health Snapshot)
│   ├── /book                       -> PatientTriageBooking (6-Step Triage + Slots + Razorpay + Drafts)
│   ├── /appointments               -> MyAppointments (Upcoming/Past/Cancelled, Check-In, Early Invites)
│   ├── /appointments/:id           -> AppointmentDetail (Rx/Invoice PDFs, Reschedule, Cancel)
│   ├── /history                    -> PatientHistoryPage (KPI Tiles + Chronological Timeline)
│   ├── /prescriptions              -> MyPrescriptions (Signed/Voided Rx, PDF, 1-Click Follow-Up)
│   ├── /patient/records            -> PatientRecordsVault (Upload, Preview Modal, Delete)
│   ├── /hospitals, /hospitals/:id  -> Hospitals & HospitalDetail (30,000+ PMJAY Directory)
│   ├── /profile                    -> PatientProfile (Personal/Health Info, GDPR Export, Delete)
│   ├── /checkout                   -> PharmacyCheckoutPage (Rx Selection + Razorpay)
│   ├── /orders/pharmacy            -> PharmacyCustomerOrdersPage (Commerce Orders + Tax Invoice PDF)
│   └── /orders                     -> PatientOrders (Legacy Rx Fulfillment Orders)
│
├── Doctor Portal (DOCTOR)
│   ├── /doctor                     -> DoctorDashboard (#my-queue, #availability, #patients, #transcripts)
│   └── /doctor/profile             -> DoctorProfile (Pending Banner, Bio/Fee, Weekly Schedule, Leaves)
│
├── Admin Portal (ADMIN)
│   ├── /admin                      -> AdminDashboard (KPIs, Verifications, Analytics, Ledgers)
│   └── /admin/doctors              -> AdminDoctors (Approve / Reject / Suspend / Reinstate)
│
├── Pharmacist Portal (PHARMACIST)
│   └── /pharmacy                   -> PharmacyDashboard (NEW / DISPENSED / PICKED_UP / CANCELLED)
│
├── Telehealth (PATIENT | DOCTOR)
│   └── /consultation/:appointmentId -> VideoConsultationRoom (WebRTC + Web Speech STT + Notes + Summary)
│
└── Global Overlay (non-auth / non-consultation routes)
    ├── AppointmentReminderBanner + Header (Capsule Nav + NotificationDrawer + NotificationOptInPrompt)
    └── ChatWidget (Floating AI Assistant — /ai/chatbot SSE streaming, Quick Replies, Citations)
```

---

## 3. Low-Fidelity Wireframes (Primary Screens)

### 3.1 Landing Page & Interactive Body Map (`LandingPage.tsx`, `BodyMapHero.tsx`)

```text
+-----------------------------------------------------------------------------------+
| [PulseCare]    Find Doctors   Hospitals   Book Care   Store     [Bell] [Sign In]  |  <- Capsule Header
+-----------------------------------------------------------------------------------+
|                                                                                   |
|  Left Column: Hero & Search                   Right Column: BodyMapHero (SVG)     |
|  "Smart Triage. Trusted Doctors."             +-------------------------------+   |
|  +---------------------------------------+    | [Front] [Back]   14 Hotspots  |   |
|  | City: [Ahmedabad v] [Search Hospital] |    |       (o) Head/Neuro          |   |
|  +---------------------------------------+    |      / | \  Chest / Cardio    |   |
|  [Start Triage & Book]  [Browse Doctors]      |        |    Abdomen           |   |
|                                               |       / \   Knee / Ortho      |   |
|  4 Quick Entry Tiles:                         |  "Can't find it?" [6 Chips]   |   |
|  [Find Doctors] [Video Consult] [Pharmacy]    |  [Start Triage for Region ->] |   |
|  [My Health Records]                          +-------------------------------+   |
+-----------------------------------------------------------------------------------+
|  SpecialtyGrid (10 Specialties)  |  Patient Reviews  |  Footer (Group 6 · IT314) |
+-----------------------------------------------------------------------------------+
```

### 3.2 Authentication & Password Strength (`AuthPage.tsx`, `PasswordStrengthMeter.tsx`)

```text
+---------------------------------------------------------------+
|               [ Sign In ]   |   [ Create Account ]            |
+---------------------------------------------------------------+
|  Role Toggle:   (o) Patient     ( ) Doctor                    |
|  Full Legal Name:  [_____________________________________]    |
|  Email Address:    [_____________________________________]    |
|  Phone (Optional): [_____________________________________]    |
|  Password:         [________________________] [Show/Hide]     |
|  Strength Bar: [====][====][====][====][    ]  Good (4/5)     |
|    [x] 8+ chars  [x] Upper  [x] Lower  [x] Number  [ ] Symbol |
|  (If Doctor): Specialty [v] | Hospital Autocomplete | Reg No  |
|                                                               |
|  [                 Create Account                  ]          |
|  Quick Demo: [Demo Patient]  [Demo Doctor]                    |
|                                         Forgot password? ->   |
+---------------------------------------------------------------+
```

### 3.3 One-Question-at-a-Time Triage & Checkout (`PatientTriageBooking.tsx`)

```text
+-----------------------------------------------------------------------------------+
| Step 1: Symptom Intake (Progress 1..6) -> Step 2: AI Advisory -> Step 3: Book/Pay |
+-----------------------------------------------------------------------------------+
|  [Step 1 of 6: Chief Complaint]                      (Autosaved 24h Draft Active) |
|  "What's bothering you today?"                                                    |
|  [ Persistent chest discomfort when climbing stairs...                           ] |
|  (< Back)                                                                (Next >) |
+-----------------------------------------------------------------------------------+
|  [Step 2: AI Triage Result Card]                                                  |
|  +-----------------------------------------------------------------------------+  |
|  | [EMERGENCY]  Suggested Specialty: Cardiology   [AI assessed · 92% conf.]    |  |
|  | (!) Call 108 / 112 immediately if symptoms worsen.                          |  |
|  | Rationale: [Safety upgrade...] Chest pain flagged by clinical safety floor. |  |
|  | Disclaimer (DR-15): Advisory only; clinician reviews before treatment.      |  |
|  +-----------------------------------------------------------------------------+  |
+-----------------------------------------------------------------------------------+
|  [Step 3: Slot Picker & Checkout]                                                 |
|  Mode: [Video] [In-Person]  |  14-Day Slot Chips: [10:00] [10:30] (Held 09:42)   |
|  Promo Code: [PULSE50] [Apply]   Total: Rs. 250.00   [Pay via Razorpay] [Instant] |
+-----------------------------------------------------------------------------------+
```

### 3.4 Doctor Queue, Slide-Over Drawer & Prescription Editor (`DoctorDashboard.tsx`, `PrescriptionEditor.tsx`)

```text
+-----------------------------------------------------------------------------------+
| KPIs: [Waiting: 4] [Today: 11] [Completed: 6] [Emergency: 1]   [AI Queue Advisor] |
+-----------------------------------------------------------------------------------+
| Live Queue & Window Capacity (Window 10:00-11:00: 4/6 booked)  | Slide-Over (480px)|
| Filters: [Active | Past | All]   [EMG | URG | RTN]             |------------------|
|----------------------------------------------------------------| Patient: Aarav   |
| |EMG| Aarav P.  | 10:00 | WAITING      | [Claim] [Invite Early]| Pre-Visit Brief  |
| |URG| Meera K.  | 10:30 | DOCTOR_READY | [Start Video] [Rx]    | Vault Reports(2) |
| |RTN| Rohan V.  | 11:00 | SCHEDULED    | [Accept]              | [Write Rx Modal] |
+----------------------------------------------------------------+------------------+

[Modal: PrescriptionEditor]
+--------------------------------------------------------------------+
| Status: [DRAFT]  Appointment: #A104  |  Patient: Aarav Patel       |
| Medications:                                                       |
|  1. [Atorvastatin] [20mg] [1-0-1] [30 days] [After Dinner] [x]     |
|  + Add Medication                                                  |
| Clinical Notes: [Monitor lipids...]  Follow-up: [14] days          |
| [Save Draft]  [Discard]  [Sign & Issue (Immutable)]  [Void (Signed)]|
+--------------------------------------------------------------------+
```

### 3.5 WebRTC Video Consultation Room (`VideoConsultationRoom.tsx`)

```text
+-----------------------------------------------------------------------------------+
| PulseCare Telehealth · Room #PC-8841 · 12:43 Elapsed        [End Consultation]   |
+-----------------------------------------------+-----------------------------------+
|                                               | Sidebar Tabs:                     |
|   Remote Participant Video Feed               | [Chat] [AI Transcript] [Rx/Notes] |
|   (WebRTC RTCPeerConnection / Canvas Fallback)|-----------------------------------|
|                                               | [10:05 Patient]: Mild fever 2d.   |
|                        +-------------------+  | [10:06 Doctor]: Any cough?        |
|                        | Local Self-View   |  | (Web Speech API Live Captions)    |
|                        +-------------------+  |                                   |
|                                               | Doctor Vitals: BP[___] Temp[___]  |
|  Controls: [Mic] [Cam] [Share Screen] [Mute]  | [Type message or transcript...]   |
+-----------------------------------------------+-----------------------------------+
```

### 3.6 Admin, Pharmacy & Floating RAG Chatbot

```text
[Admin Portal /admin]                        [Floating ChatWidget (Bottom-Right)]
+----------------------------------------+   +-----------------------------------+
| Tabs: Overview | Analytics | Doctors   |   | Ask PulseCare AI      [Expand][X] |
|       Appointments | Payments          |   |-----------------------------------|
| [Revenue Bar Chart 6M] [Donut Cancel]  |   | [✓ Verified Data]                 |
| [Export Appointments CSV] [Txns CSV]   |   | Dr. Shah consults 10:00-13:00...  |
| Pending Doctors: [Approve] [Reject]    |   | > Sources (2)    [👍] [👎]        |
+----------------------------------------+   | [Find doctor] [Cancel policy]     |
                                             | [Ask a question...        ] [Send]|
                                             +-----------------------------------+
```

