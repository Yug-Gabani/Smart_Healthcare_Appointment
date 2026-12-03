# Sprint Details — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)  
**Repository:** `github.com/Yug-Gabani/Smart_Healthcare_Appointment`

---

## 1. Delivery Timeline Overview

The repository developed across two documented git phases:

1. **Phase 0 — Initial Python/FastAPI Prototype (`origin/main`, Sept 28 – Oct 22, 2026, 47 commits):** Early FastAPI + SQLAlchemy + LangGraph triage prototype (`88a7488`, `537ecd2`, `bba6a97`), later superseded by the production multi-service Java 21 / Spring Boot 3 + React 19 + FastAPI architecture (`main_V2`).
2. **Sprints 1–6 — Production Platform (`main_v2`, Oct 26 – Dec 3, 2026):** Six structured delivery increments mapped to User Stories (`US-1.1` through `US-6.15`) and Flyway migrations (`V1` through `V33`, 36 scripts), followed by post-feature coverage & mutation hardening.

| Sprint       | Focus Area                                     | Commit Window         | Key Migrations                        | User Stories         | Class & Sequence Diagrams                                     |
| ------------ | ---------------------------------------------- | --------------------- | ------------------------------------- | -------------------- | ------------------------------------------------------------- |
| **Sprint 1** | Foundation, JWT Auth & Role Portals            | Oct 26 – Oct 29, 2026 | `V1`–`V2`, `V11`, `V19`               | `US-1.1` – `US-1.4`  | [§2](#-sprint-1--foundation-and-authentication)               |
| **Sprint 2** | Doctors, Hospitals, Schedules & Slots          | Oct 30 – Nov 4, 2026  | `V3`, `V9`–`V10`, `V12`, `V16`, `V28` | `US-2.1` – `US-2.5`  | [§3](#-sprint-2--doctors-hospitals-and-slot-system)           |
| **Sprint 3** | Triage, Appointments, Records & Prescriptions  | Nov 2 – Nov 19, 2026  | `V4`–`V8`, `V13`, `V21`, `V29`        | `US-3.1` – `US-3.7`  | [§4](#-sprint-3--triage-appointments-and-prescriptions)       |
| **Sprint 4** | WebRTC Consultation, Summaries & Pharmacy      | Nov 5 – Nov 18, 2026  | `V14`–`V15`, `V25`–`V27`, `V30_1`     | `US-4.1` – `US-4.6`  | [§5](#-sprint-4--video-consultation-and-pharmacy)             |
| **Sprint 5** | Razorpay Payments, Refunds, Outbox & Admin     | Nov 6 – Nov 28, 2026  | `V16_1`, `V17`–`V18`, `V20`           | `US-5.1` – `US-5.6`  | [§6](#-sprint-5--payments-tiered-refunds-and-admin)           |
| **Sprint 6** | AI Triage, Queue Windows, Chatbot & Continuity | Nov 15 – Dec 3, 2026  | `V22`–`V24`, `V30_2`–`V33`            | `US-6.1` – `US-6.15` | [§7](#-sprint-6--ai-triage-live-queue-chatbot-and-continuity) |

> **Note on Calendar vs. Git Implementation Windows:** The course sprint schedule in [user-stories.md](user-stories.md) reflects planned two-week demo milestones, while several cross-cutting modules (e.g., `V16_1` payments, `V28` leaves, `V31`–`V32` live queue windows, `V30_3` notifications) landed incrementally across overlapping feature branches in `main_V2`.

---

## 2. Sprint 1 — Foundation and Authentication

- **Goal:** Establish the Spring Boot 3.3.5 + React 19 skeleton, role-based access control (`PATIENT`, `DOCTOR`, `PHARMACIST`, `ADMIN`), BCrypt password storage, JWT access tokens, and rotatable SHA-256 refresh tokens.
- **Key Commits / PRs:** `2b7bd7f`, `e5383f7`, PR #40 (`0904939`), `939fe4c`, `034bda2`, `26ec85f`, `8fe03fb`, `3d5e7f5` (strong password & phone constraints).
- **Delivered Stories:** `US-1.1`, `US-1.2`, `US-1.3`, `US-1.4` (`FR-01`, `FR-02`, `NFR-01`, `NFR-02`).
- **Artifacts:** `AuthController`, `AuthService`, `JwtService`, `CustomUserDetailsService`, `JwtAuthenticationFilter`, `SecurityConfig`, `PatientProfileController`, `User`, `RefreshToken`, `AuthPage.tsx`, `ProtectedRoute.tsx`, `PasswordStrengthMeter.tsx`.

### Sprint 1 — Class Diagram

```mermaid
classDiagram
    class AuthController {
        +register(RegisterRequest) TokenResponse
        +login(LoginRequest) TokenResponse
        +refresh(RefreshRequest) TokenResponse
        +logout(AppUserPrincipal) void
        +me(AppUserPrincipal) MeResponse
    }
    class AuthService {
        -UserRepository userRepository
        -DoctorRepository doctorRepository
        -RefreshTokenRepository refreshTokenRepository
        -PasswordEncoder passwordEncoder
        -JwtService jwtService
        +register(RegisterRequest) TokenResponse
        +login(LoginRequest) TokenResponse
        +refresh(String rawToken) TokenResponse
        +logout(UUID userId) void
    }
    class JwtService {
        -JwtProperties props
        +generateAccessToken(User) String
        +parseAndValidate(String token) Claims
    }
    class User {
        +UUID id
        +String email
        +String passwordHash
        +String fullName
        +String phone
        +Role role
        +boolean enabled
        +boolean isDeleted
    }
    class RefreshToken {
        +UUID id
        +UUID userId
        +String tokenHash
        +OffsetDateTime expiresAt
        +boolean revoked
        +isActive() boolean
    }
    class Role {
        <<enumeration>>
        PATIENT
        DOCTOR
        PHARMACIST
        ADMIN
        STAFF
    }

    AuthController --> AuthService
    AuthService --> JwtService
    AuthService --> User
    AuthService --> RefreshToken
    User --> Role
    RefreshToken --> User : userId
```

### Sprint 1 — Sequence Diagram (Registration, Login & Token Rotation)

```mermaid
sequenceDiagram
    actor U as Patient / Doctor
    participant FE as AuthPage (React)
    participant API as AuthController
    participant SVC as AuthService
    participant JWT as JwtService
    participant DB as PostgreSQL (users, refresh_tokens)

    U->>FE: Submit register form (email, password, role)
    FE->>FE: validateStrongPassword() & validatePhoneNumber()
    FE->>API: POST /api/auth/register
    API->>SVC: register(RegisterRequest)
    SVC->>DB: existsByEmailIgnoreCase(email)
    alt Email exists
        DB-->>SVC: true
        SVC-->>API: ConflictException (409)
    else Role is ADMIN
        SVC-->>API: BusinessRuleException (400)
    else Valid PATIENT or DOCTOR
        SVC->>DB: INSERT users (BCrypt hash)
        opt role == DOCTOR
            SVC->>DB: INSERT doctors (status = PENDING)
        end
        SVC->>JWT: generateAccessToken(user, 15m TTL)
        SVC->>DB: INSERT refresh_tokens (SHA-256 hash, 7d TTL)
        SVC-->>API: TokenResponse (accessToken, refreshToken, user)
        API-->>FE: 201 Created
        FE->>FE: Store tokens in localStorage & redirect by role
    end

    Note over FE,DB: Silent Refresh on 401 (api.ts single-flight deduplication)
    FE->>API: POST /api/auth/refresh {refreshToken}
    API->>SVC: refresh(rawToken)
    SVC->>DB: findByTokenHash(sha256(rawToken))
    SVC->>DB: UPDATE refresh_tokens SET revoked = true
    SVC->>JWT: generateAccessToken(user)
    SVC->>DB: INSERT rotated refresh_tokens row
    API-->>FE: 200 OK (new accessToken + refreshToken)
```

---

## 3. Sprint 2 — Doctors, Hospitals, and Slot System

- **Goal:** Enable patients to search affiliated/public hospitals (`hospitals.csv` PMJAY dataset) and approved doctors, and allow doctors to configure weekly availability templates, ad-hoc slots, leave dates, and Redis 2-phase slot soft holds.
- **Key Commits / PRs:** `974d4ff`, `299943f`, PR #41 (`49d8f15`), `5e37fdc`, `467e5d6` (Redis 2-phase lock), `04430e3`, `503c93e`, `9705973` (leaves `V28`).
- **Delivered Stories:** `US-2.1` – `US-2.5` (`FR-03`, `FR-04`, `NFR-03`, `DR-07`).
- **Artifacts:** `DoctorController`, `DoctorProfileController`, `HospitalController`, `SlotController`, `DoctorService`, `DoctorProfileService`, `HospitalService`, `SlotGeneratorService`, `RedisSlotReservationService`, `Doctor`, `Hospital`, `DoctorScheduleTemplate`, `DoctorSlot`, `DoctorLeave`.

### Sprint 2 — Class Diagram

```mermaid
classDiagram
    class DoctorController {
        +searchDoctors(specialty, hospitalId) List~DoctorResponse~
        +getDoctor(UUID id) DoctorResponse
        +getSlots(UUID id, date) List~SlotResponse~
    }
    class DoctorProfileController {
        +getMe(principal) DoctorMeResponse
        +updateProfile(principal, UpdateDoctorProfileRequest) DoctorMeResponse
        +replaceSchedule(principal, ReplaceScheduleRequest) List~ScheduleTemplateDto~
        +addSlot(principal, AddSlotRequest) SlotResponse
        +deleteSlot(principal, UUID slotId) void
        +createLeave(principal, CreateDoctorLeaveRequest) DoctorLeaveResponse
    }
    class SlotController {
        +holdSlot(slotId, principal) SlotHoldResponse
        +releaseHold(slotId, principal) void
        +holdStatus(slotId) SlotHoldResponse
    }
    class SlotGeneratorService {
        +generateForwardSlots(UUID doctorId, int days) void
        +replenishForwardSlots() void
    }
    class RedisSlotReservationService {
        -StringRedisTemplate redisTemplate
        -ConcurrentHashMap localHoldMap
        +acquireHold(slotId, patientId, ttlSeconds) HoldResult
        +isSlotAvailableForPatient(slotId, patientId) boolean
        +releaseHold(slotId, patientId) void
    }
    class Hospital {
        +UUID id
        +String name
        +String city
        +String state
        +String specialties
    }
    class Doctor {
        +UUID id
        +UUID userId
        +UUID hospitalId
        +String specialty
        +String registrationNumber
        +DoctorStatus status
        +Integer consultationFee
    }
    class DoctorScheduleTemplate {
        +UUID id
        +UUID doctorId
        +int dayOfWeek
        +LocalTime startTime
        +LocalTime endTime
        +int slotDurationMinutes
    }
    class DoctorSlot {
        +UUID id
        +UUID doctorId
        +OffsetDateTime slotAt
        +boolean booked
    }
    class DoctorLeave {
        +UUID id
        +UUID doctorId
        +LocalDate startDate
        +LocalDate endDate
        +String reason
    }

    DoctorController --> RedisSlotReservationService
    DoctorProfileController --> SlotGeneratorService
    SlotController --> RedisSlotReservationService
    Hospital "1" <-- "0..*" Doctor : hospitalId
    Doctor "1" <-- "0..*" DoctorScheduleTemplate : doctorId
    Doctor "1" <-- "0..*" DoctorSlot : doctorId
    Doctor "1" <-- "0..*" DoctorLeave : doctorId
```

### Sprint 2 — Sequence Diagram (Schedule Save, Slot Generation & 2-Phase Redis Hold)

```mermaid
sequenceDiagram
    actor D as Doctor
    actor P as Patient
    participant DPC as DoctorProfileController
    participant GEN as SlotGeneratorService
    participant SC as SlotController
    participant REDIS as RedisSlotReservationService
    participant R7 as Redis 7
    participant DB as PostgreSQL

    D->>DPC: PUT /api/v1/doctors/me/schedule (dayOfWeek, start, end, 30m)
    DPC->>DB: Replace doctor_schedule_templates rows
    DPC->>GEN: generateForwardSlots(doctorId, 30 days)
    GEN->>DB: Check doctor_leaves & existing booked slots
    GEN->>DB: Insert unbooked doctor_slots (skipping leave dates)
    DPC-->>D: 200 OK (updated template list)

    P->>SC: POST /api/v1/slots/{slotId}/hold
    SC->>REDIS: acquireHold(slotId, patientId, 600s)
    REDIS->>R7: SET slot:hold:{slotId} {patientId} NX EX 600
    alt Key acquired or held by same patient
        R7-->>REDIS: OK
        REDIS-->>SC: HoldResult(held=true, ttl=600)
        SC-->>P: 200 OK (600s soft hold active)
    else Held by another patient
        R7-->>REDIS: existing holder + TTL
        REDIS-->>SC: HoldResult(held=false, secondsLeft)
        SC-->>P: 409 Conflict
    else Redis unreachable (fallback)
        REDIS->>REDIS: ConcurrentHashMap.putIfAbsent(slotId, LocalHold)
        REDIS-->>SC: HoldResult(held=true, local fallback)
    end
```

---

## 4. Sprint 3 — Triage, Appointments, and Prescriptions

- **Goal:** Implement the core clinical loop: structured symptom triage, attachment uploads (`FileStorageService` with Cloudinary + local disk fallback), medical records vault, atomic slot booking, urgency-ordered doctor queue, and immutable `DRAFT -> SIGNED -> VOIDED` prescriptions with PDF generation.
- **Key Commits / PRs:** `f1bea9a`, `eadff7d`, `185136a`, PR #92 (`7e4b8de`), PR #99 (`0419874`, medical records vault `V29`), `44fae4c` (`V21` expiry).
- **Delivered Stories:** `US-3.1` – `US-3.7` (`FR-05`, `FR-06`, `FR-09`, `FR-16`, `DR-03`, `DR-15`, `NFR-09`).
- **Artifacts:** `TriageController`, `TriageService`, `AppointmentController`, `AppointmentService`, `PrescriptionController`, `PrescriptionService`, `PrescriptionPdfService`, `FileController`, `FileStorageService`, `PatientTriageBooking.tsx`, `PrescriptionEditor.tsx`, `PatientRecordsVault.tsx`.

### Sprint 3 — Class Diagram

```mermaid
classDiagram
    class TriageService {
        +assess(UUID patientId, TriageRequest) TriageResponse
        +computeSafetyFloor(TriageRequest, List~String~) Urgency
        -classifyWithRules(TriageRequest, List~String~) RuleResult
    }
    class AppointmentService {
        +book(UUID patientId, BookAppointmentRequest) AppointmentResponse
        +doctorAction(UUID doctorUserId, UUID id, PatchAppointmentRequest) AppointmentResponse
        +reschedule(UUID patientId, UUID id, UUID newSlotId) AppointmentResponse
        +bookFollowUp(UUID patientId, UUID origId, UUID slotId, ConsultationType) AppointmentResponse
    }
    class PrescriptionService {
        +createDraft(UUID doctorUserId, CreatePrescriptionRequest) PrescriptionResponse
        +updateDraft(UUID doctorUserId, UUID id, UpdatePrescriptionRequest) PrescriptionResponse
        +sign(UUID doctorUserId, UUID id) PrescriptionResponse
        +voidSigned(UUID doctorUserId, UUID id, VoidPrescriptionRequest) PrescriptionResponse
    }
    class PrescriptionPdfService {
        +generatePdf(PrescriptionResponse) byte[]
    }
    class TriageAssessment {
        +UUID id
        +UUID patientId
        +Urgency urgency
        +String suggestedSpecialty
        +boolean aiPowered
        +Double confidence
    }
    class Appointment {
        +UUID id
        +UUID patientId
        +UUID doctorId
        +UUID slotId
        +UUID assessmentId
        +UUID parentAppointmentId
        +AppointmentStatus status
        +Urgency urgency
    }
    class Prescription {
        +UUID id
        +UUID appointmentId
        +UUID patientId
        +UUID doctorId
        +PrescriptionStatus status
        +OffsetDateTime signedAt
        +UUID voidOf
        +String voidReason
        +Integer followUpAfterDays
    }
    class PrescriptionItem {
        +UUID id
        +UUID prescriptionId
        +String drugName
        +String dose
        +String frequency
        +String duration
        +String mealTimingCsv
    }

    TriageService --> TriageAssessment
    AppointmentService --> Appointment
    Appointment --> TriageAssessment : assessmentId
    PrescriptionService --> Prescription
    PrescriptionService --> PrescriptionItem
    PrescriptionService --> PrescriptionPdfService
    Prescription --> Appointment : appointmentId
    Prescription "1" <-- "0..*" PrescriptionItem : prescriptionId
    Prescription --> Prescription : voidOf
```

### Sprint 3 — Sequence Diagram (Prescription DRAFT → SIGNED → VOIDED Lifecycle)

```mermaid
sequenceDiagram
    actor D as Doctor
    actor P as Patient
    participant UI as PrescriptionEditor
    participant API as PrescriptionController
    participant SVC as PrescriptionService
    participant PDF as PrescriptionPdfService
    participant DB as PostgreSQL

    D->>UI: Add medications and click Save Draft
    UI->>API: POST /api/v1/prescriptions
    API->>SVC: createDraft(doctorUserId, req)
    SVC->>DB: Verify no existing DRAFT or unvoided SIGNED prescription
    SVC->>DB: Insert prescription with DRAFT status
    SVC->>DB: Insert prescription items
    API-->>UI: 201 Created

    D->>UI: Click Sign and Issue
    UI->>API: POST /api/v1/prescriptions/id/sign
    API->>SVC: sign(doctorUserId, id)
    SVC->>DB: Assert status is DRAFT and items are non-empty
    SVC->>DB: Update status to SIGNED and set signed_at
    API-->>UI: 200 OK - Prescription is immutable

    P->>API: GET /api/v1/prescriptions/id/pdf
    API->>SVC: getByIdForUser(id, patientPrincipal)
    API->>PDF: generatePdf(rx)
    PDF-->>P: 200 application/pdf

    Note over D,DB: Correction after signing - DR-03 Immutability

    D->>UI: Click Void and enter reason
    UI->>API: POST /api/v1/prescriptions/id/void
    API->>SVC: voidSigned(doctorUserId, id, req)
    SVC->>DB: Insert new Prescription with VOIDED status
    SVC->>DB: Set void_of to original prescription ID
    SVC->>DB: Copy prescription items to voided record
    Note over DB: Original signed prescription remains unchanged
    API-->>UI: 200 OK - Void record created and new DRAFT allowed
```

## 5. Sprint 4 — Video Consultation and Pharmacy

- **Goal:** Deliver peer-to-peer WebRTC telehealth consultations with live speech transcription, LangGraph structured consultation summaries, prescription-to-pharmacy dispatch, and the integrated Pharmacy Store / Cart / Checkout module.
- **Key Commits / PRs:** `b55d7f5`, `6a4f83c`, `da70105`, `f968520`, `366a4e2` (`V25`–`V27`), `fc6c805`, `8fa93f2` (`V30_1`), `011046b`, `02e0bf0` (LangGraph summary).
- **Delivered Stories:** `US-4.1` – `US-4.6` (`FR-10`, `FR-11`, `FR-12`, `DR-15`).
- **Artifacts:** `ConsultationController`, `ConsultationService`, `PharmacyController`, `PatientOrdersController`, `MedicineCatalogController`, `PharmacyCartController`, `PharmacyCheckoutController`, `PharmacyUserOrdersController`, `PharmacyCommerceOrderService`, `PharmacyInvoicePdfService`, `apps/ai-service/graph.py`, `VideoConsultationRoom.tsx`, `PharmacyDashboard.tsx`, `PharmacyStore.tsx`.

### Sprint 4 — Class Diagram

```mermaid
classDiagram
    class ConsultationController {
        +getSession(appointmentId) ConsultationSessionResponse
        +start(appointmentId) ConsultationSessionResponse
        +end(appointmentId, ConsultationEndRequest) ConsultationSessionResponse
        +pushSignal(appointmentId, ConsultationSignalMessage) void
        +pollSignals(appointmentId, sinceEpochMs) List~ConsultationSignalMessage~
    }
    class ConsultationService {
        -ConsultationSessionRepository sessionRepo
        -StringRedisTemplate redisTemplate
        -RestClient aiClient
        +getOrCreateSession(appointmentId, userId) ConsultationSessionResponse
        +startSession(appointmentId, userId) ConsultationSessionResponse
        +endConsultation(appointmentId, doctorUserId, req) ConsultationSessionResponse
        +pushSignal(appointmentId, userId, msg) void
    }
    class ConsultationSession {
        +UUID id
        +UUID appointmentId
        +String roomId
        +ConsultationSessionStatus status
        +String transcript
        +String summaryCommunication
        +String summaryObservations
        +String summaryDoctorAdvice
        +String summaryPrescribedActions
        +String summaryFollowUp
    }
    class PharmacyController {
        +listOrders(status) List~PharmacyOrderResponse~
        +dispense(orderId, principal) PharmacyOrderResponse
        +pickUp(orderId, principal) PharmacyOrderResponse
        +cancel(orderId, CancelOrderRequest) PharmacyOrderResponse
    }
    class PharmacyCommerceOrderService {
        +createOrder(userId, PharmacyCheckoutRequest) PharmacyCheckoutResponse
        +verifyPayment(userId, VerifyPharmacyPaymentRequest) CommerceOrderResponse
    }
    class PharmacyOrder {
        +UUID id
        +UUID prescriptionId
        +UUID patientId
        +PharmacyOrderStatus status
    }
    class PharmacyCommerceOrder {
        +UUID id
        +String orderNumber
        +UUID userId
        +CommerceOrderStatus orderStatus
        +CommercePaymentStatus paymentStatus
        +Long totalPaise
    }

    ConsultationController --> ConsultationService
    ConsultationService --> ConsultationSession
    PharmacyController --> PharmacyOrder
    PharmacyCommerceOrderService --> PharmacyCommerceOrder
```

### Sprint 4 — Sequence Diagram (WebRTC Signaling, Live STT & LangGraph Summary)

```mermaid
sequenceDiagram
    actor D as Doctor Browser
    actor P as Patient Browser
    participant CC as ConsultationController
    participant CS as ConsultationService
    participant R7 as Redis ZSet / Local Queue
    participant AI as FastAPI ai-service (:8001)
    participant DB as PostgreSQL (consultation_sessions)

    D->>CC: POST /api/v1/consultations/appointments/{id}/start
    CC->>CS: startSession(appointmentId, doctorUserId)
    CS->>DB: Confirm appointment & set status = IN_PROGRESS
    P->>CC: POST /api/v1/consultations/appointments/{id}/start

    loop WebRTC Signaling & STT (800ms poll)
        D->>CC: POST /signal (OFFER / ICE / TRANSCRIPT_CHUNK)
        CC->>CS: pushSignal(...)
        CS->>R7: ZADD signal:{roomId} score=timestamp payload (180s TTL)
        P->>CC: GET /signals?since=...
        CC-->>P: SDP / ICE / Chat / Transcript chunks
    end

    Note over D,P: Direct P2P audio/video/screen via RTCPeerConnection (STUN/TURN)

    D->>CC: POST /api/v1/consultations/appointments/{id}/end (notes, observations, transcript)
    CC->>CS: endConsultation(...)
    CS->>AI: POST /summarize-consultation
    AI->>AI: LangGraph 5-node pipeline (clean -> condense/map-reduce -> synthesize -> guardrails)
    alt AI service responds
        AI-->>CS: Structured summary (clinician inputs take precedence)
    else AI service unreachable
        CS->>CS: Deterministic fallback summary builder
    end
    CS->>DB: UPDATE consultation_sessions (status=COMPLETED) & appointments (status=COMPLETED)
    CS-->>D: 200 OK (ConsultationSessionResponse)
```

---

## 6. Sprint 5 — Payments, Tiered Refunds, and Admin

- **Goal:** Integrate Razorpay checkout with HMAC-SHA256 verification and replay protection, Transactional Outbox email/PDF/WhatsApp receipt dispatch (with Kafka + direct fallback), 4-tier cancellation refund computation, and the Admin verification, analytics, and CSV export portal.
- **Key Commits / PRs:** `4cbc59c` (`V16_1`–`V17`), `57418d1` (`V18`), `3f907c3`, `638fcd2`, `19a423e`, `5615a89`, `57e662c`, `f6d9c27` (Admin analytics & CSV exports).
- **Delivered Stories:** `US-5.1` – `US-5.6` (`FR-13`, `FR-14`, `FR-15`, `FR-21`, `FR-22`, `NFR-04`, `DR-11`, `DR-17`).
- **Artifacts:** `PaymentController`, `PaymentService`, `RefundService`, `OutboxEventService`, `OutboxPublisherService`, `PaymentReceiptEmailService`, `PdfReceiptGeneratorService`, `WhatsAppNotificationService`, `AdminDashboardController`, `AdminDoctorController`, `AdminAnalyticsPanel.tsx`, `CancelRefundModal.tsx`.

### Sprint 5 — Class Diagram

```mermaid
classDiagram
    class PaymentController {
        +createOrder(CreatePaymentOrderRequest) CreatePaymentOrderResponse
        +verifyPayment(VerifyPaymentRequest) VerifyPaymentResponse
        +refundPreview(appointmentId, hours) RefundPreviewResponse
        +cancelAndRefund(appointmentId, CancelAndRefundRequest) CancelAndRefundResponse
    }
    class PaymentService {
        -PaymentOrderRepository orderRepo
        -OutboxEventService outboxEventService
        +createOrder(req, authUserId) CreatePaymentOrderResponse
        +verifyPayment(VerifyPaymentRequest) VerifyPaymentResponse
    }
    class RefundService {
        +calculateRefund(DoctorSlot, PaymentOrder, Double hours) RefundCalculationResult
        +processCancelAndRefund(appointmentId, userId, req) CancelAndRefundResponse
    }
    class OutboxPublisherService {
        -PaymentOutboxRepository outboxRepo
        -KafkaTemplate kafkaTemplate
        -PaymentReceiptEmailService emailService
        +publishPending() void
    }
    class AdminDoctorController {
        +listDoctors(status) List~DoctorResponse~
        +approve(doctorId, principal) DoctorResponse
        +reject(doctorId, RejectDoctorRequest, principal) DoctorResponse
        +suspend(doctorId, RejectDoctorRequest, principal) DoctorResponse
        +reinstate(doctorId, principal) DoctorResponse
    }
    class AdminDashboardController {
        +overview() AdminOverviewResponse
        +analytics(months) AdminAnalyticsResponse
        +exportAppointmentsCsv(...) StreamingResponseBody
        +exportTransactionsCsv(...) StreamingResponseBody
    }
    class PaymentOrder {
        +UUID id
        +String razorpayOrderId
        +String razorpayPaymentId
        +Long amountPaise
        +Status status
    }
    class PaymentOutbox {
        +UUID id
        +UUID aggregateId
        +String eventType
        +String payload
        +Status status
        +int retryCount
    }
    class PaymentRefund {
        +UUID id
        +UUID paymentOrderId
        +UUID appointmentId
        +Long refundAmountPaise
        +Integer refundPercentage
        +String tier
        +BigDecimal hoursBeforeSlot
    }

    PaymentController --> PaymentService
    PaymentController --> RefundService
    PaymentService --> PaymentOrder
    PaymentService --> OutboxEventService
    OutboxPublisherService --> PaymentOutbox
    RefundService --> PaymentRefund
    RefundService --> PaymentOrder
```

### Sprint 5 — Sequence Diagram (Razorpay Verify, Transactional Outbox & Tiered Refund)

```mermaid
sequenceDiagram
    actor P as Patient
    participant PC as PaymentController
    participant PS as PaymentService
    participant OB as OutboxPublisherService
    participant MAIL as PaymentReceiptEmailService + WhatsApp
    participant RS as RefundService
    participant RZP as Razorpay API
    participant DB as PostgreSQL

    P->>PC: POST /api/v1/payments/create-order (amountPaise)
    PC->>PS: createOrder(...)
    PS->>RZP: orders.create (or order_sim_ fallback)
    PS->>DB: INSERT payment_orders (status = CREATED)
    PC-->>P: 200 OK (razorpayOrderId)

    P->>PC: POST /api/v1/payments/verify (orderId, paymentId, signature)
    PC->>PS: verifyPayment(req)
    PS->>DB: SELECT payment_orders FOR UPDATE
    PS->>PS: Verify HMAC-SHA256 & replay check (findByRazorpayPaymentId)
    PS->>DB: UPDATE payment_orders status = PAID & INSERT payment_outbox (PENDING)
    PC-->>P: 200 OK (VerifyPaymentResponse)

    OB->>DB: Poll PENDING outbox rows (every 2s)
    alt Kafka enabled & reachable
        OB->>MAIL: Publish PaymentSuccessEvent to payment-receipt-topic
    else Kafka disabled / unavailable
        OB->>MAIL: Direct fallback onPaymentSuccess(event)
    end
    MAIL->>MAIL: Generate OpenPDF receipt, send SMTP / log simulated & WhatsApp
    MAIL->>DB: Append notification_audit_logs

    Note over P,DB: Later Cancellation & Tiered Refund
    P->>PC: POST /api/v1/payments/appointments/{id}/cancel-and-refund
    PC->>RS: processCancelAndRefund(...)
    RS->>RS: calculateRefund (24h+=100%, 12-24h=50%, 6-12h=25%, <6h=0%)
    RS->>RZP: payments.refund (if live) or rfnd_sim_
    RS->>DB: Set appointment CANCELLED, slot booked=false, INSERT payment_refunds
    PC-->>P: 200 OK (CancelAndRefundResponse)
```

---

## 7. Sprint 6 — AI Triage, Live Queue, Chatbot, and Continuity

- **Goal:** Upgrade pre-visit triage to LLM-backed classification with a deterministic safety floor, add self-service password reset (`V22`: link, 6-digit OTP & instant reset) + login/reset rate limiting (`429`), reschedule & follow-up (`V23`), pre-visit AI patient history briefs, 1-hour appointment windows with live waiting-room check-in & early invitations (`V31`–`V32`), clinic-timezone slot sync with `is_active` soft deactivation (`V33`), suspended doctor re-application, searchable hospital dropdown UI, real-time notifications (`V30_3`), live-DB chatbot wiring in `apps/ai-service` alongside the 10-node RAG AI Chatbot, and silent JWT refresh + 24h localStorage draft recovery.
- **Key Commits / PRs:** `07ed852`, `4141ab4` (`V23`–`V24`), `25a338b` (`V22`), `755819c` (pre-visit summary), `005b6d3` (`V30_2`), `430b5cc` (`V30_3`), `03f9824` (PR #63 chatbot widget), `c08dd6c`–`5b262c7` (PR #122 `V31`–`V32`), `8f4cbc7`–`0fea95a` (PR #134/#135 live-DB chatbot in `ai-service`), `a445c4a`–`37839ad` (PR #136/#137 OTP/instant reset & suspended doctor reapply), `d014f81` (PR #139 hospital dropdown), `e044cc8` (PR #140 `V33` slot sync), `3ee35a7`–`075b4bd` (coverage & mutation hardening).
- **Delivered Stories:** `US-6.1` – `US-6.15` (`FR-05`, `FR-07`, `FR-15`, `FR-17`–`FR-20`, `FR-24`, `FR-26`, `NFR-05`, `NFR-08`, `DR-16`).
- **Artifacts:** `TriageService`, `QueueManagerService`, `EarlyInvitationService`, `PatientHistorySummaryService`, `UserNotificationService`, `PasswordResetService`, `AuthRateLimitService`, `SlotGeneratorService`, `apps/ai-service/{triage,history_summary,queue_advisor,chatbot}.py`, `apps/chatbot/backend/app/chatbot/graph/workflow.py`, `api.ts`, `chatbotApi.ts`, `bookingDraft.ts`, `NotificationContext.tsx`, `ChatWidget.tsx`.

### Sprint 6 — Class Diagram

```mermaid
classDiagram
    class TriageService {
        -RestClient aiClient
        +assess(patientId, TriageRequest) TriageResponse
        +computeSafetyFloor(TriageRequest, List~String~) Urgency
    }
    class QueueManagerService {
        +checkIn(patientId, appointmentId) QueueActionResponse
        +claim(doctorUserId, appointmentId) QueueActionResponse
        +release(doctorUserId, appointmentId) QueueActionResponse
        +expireStaleClaims() void
    }
    class EarlyInvitationService {
        +send(doctorUserId, EarlyInvitationRequest) QueueActionResponse
        +respond(patientId, invitationId, boolean accept) QueueActionResponse
    }
    class AppointmentWindow {
        +UUID id
        +UUID doctorId
        +LocalDate windowDate
        +OffsetDateTime windowStart
        +OffsetDateTime windowEnd
        +int capacity
        +int bookedCount
        +AppointmentWindowStatus status
    }
    class EarlyConsultationInvitation {
        +UUID id
        +UUID appointmentId
        +UUID doctorId
        +UUID patientId
        +EarlyInvitationStatus status
        +OffsetDateTime expiresAt
    }
    class QueueAuditEvent {
        +UUID id
        +UUID appointmentId
        +String eventType
        +QueueStatus previousStatus
        +QueueStatus newStatus
    }
    class UserNotification {
        +UUID id
        +UUID userId
        +NotificationType type
        +String title
        +boolean read
    }
    class ChatbotWorkflow {
        <<LangGraph 10-Node>>
        +input_guard()
        +emergency_detector()
        +query_understanding()
        +router()
        +retriever()
        +document_grader()
        +tool_executor()
        +answer_generator()
        +grounding_verifier()
        +safety_postprocessor()
    }

    AppointmentWindow "1" <-- "0..*" Appointment : appointmentWindowId
    QueueManagerService --> QueueAuditEvent
    QueueManagerService --> UserNotification
    EarlyInvitationService --> EarlyConsultationInvitation
    EarlyInvitationService --> UserNotification
```

### Sprint 6 — Sequence Diagram (AI Triage Safety Floor + Live Queue Check-In & Claim)

```mermaid
sequenceDiagram
    actor P as Patient
    actor D as Doctor
    participant TC as TriageController
    participant TS as TriageService
    participant AI as ai-service (/triage-assess)
    participant AC as AppointmentController
    participant QM as QueueManagerService
    participant NOTIF as UserNotificationService
    participant DB as PostgreSQL

    P->>TC: POST /api/v1/triage/assess (symptoms, chestPain, painLevel)
    TC->>TS: assess(patientId, req)
    TS->>AI: POST /triage-assess
    alt AI returns Urgency = ROUTINE
        AI-->>TS: urgency=ROUTINE, rationale="..."
    else AI unavailable
        TS->>TS: classifyWithRules(req, symptoms)
    end
    TS->>TS: safetyFloor = computeSafetyFloor(req, symptoms)
    Note right of TS: chestPain / SOB / pain>=8 / red flags -> EMERGENCY
    TS->>TS: finalUrgency = max(ai.urgency, safetyFloor)
    TS->>TS: Prefix rationale if upgraded
    TS->>DB: INSERT triage_assessments
    TC-->>P: 200 OK (TriageResponse)

    Note over P,DB: Day-of-Visit Waiting Room & Doctor Claim
    P->>AC: POST /api/v1/appointments/{id}/check-in
    AC->>QM: checkIn(patientId, id)
    QM->>DB: Lock appointment, verify check-in window, set queueStatus = WAITING
    QM->>DB: INSERT queue_audit_events

    D->>AC: POST /api/v1/appointments/{id}/claim
    AC->>QM: claim(doctorUserId, id)
    QM->>DB: Verify WAITING, set queueStatus = DOCTOR_READY, joinDeadline = +10m
    QM->>NOTIF: Create CALL_INVITATION notification (8s poll + browser chime)
    AC-->>D: 200 OK (QueueActionResponse)
```
