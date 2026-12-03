# Design Document — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Purpose

This Design Document consolidates the UML behavioral and structural models for PulseCare across all modules:
- **Use-Case Diagram** (system boundary & actors)
- **Domain Class Diagram** (entities, relationships, enums)
- **Sequence Diagrams** (booking + payment, WebRTC consultation, queue check-in, prescription lifecycle)
- **Activity Diagrams** (patient care workflow, triage safety floor, tiered cancellation & refund)
- **State Machine Diagrams** (every stateful entity lifecycle in the backend)

---

## 2. Use-Case Diagram

![PulseCare System Use Case Diagram](diagrams/use-case-diagram.png)

*(Full actor tables, preconditions, main success scenarios, extensions, and FR/NFR traceability are documented in [use-cases.md](use-cases.md).)*

---

## 3. Combined Domain Class Diagram

```mermaid
classDiagram
    class User {
        +UUID id
        +String email
        +Role role
        +String fullName
        +String phone
        +String bloodGroup
        +boolean enabled
        +boolean isDeleted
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
        +BigDecimal rating
    }
    class DoctorSlot {
        +UUID id
        +UUID doctorId
        +OffsetDateTime slotAt
        +boolean booked
        +boolean active
    }
    class AppointmentWindow {
        +UUID id
        +UUID doctorId
        +OffsetDateTime windowStart
        +OffsetDateTime windowEnd
        +int capacity
        +int bookedCount
        +AppointmentWindowStatus status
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
        +UUID appointmentWindowId
        +UUID assessmentId
        +UUID parentAppointmentId
        +UUID paymentOrderId
        +AppointmentStatus status
        +QueueStatus queueStatus
        +ConsultationType consultationType
        +Urgency urgency
        +int rescheduleCount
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
    class PaymentOrder {
        +UUID id
        +String razorpayOrderId
        +String razorpayPaymentId
        +Long amountPaise
        +Status status
    }
    class PaymentRefund {
        +UUID id
        +UUID paymentOrderId
        +UUID appointmentId
        +Long refundAmountPaise
        +Integer refundPercentage
        +String tier
    }
    class PharmacyCommerceOrder {
        +UUID id
        +String orderNumber
        +UUID userId
        +UUID prescriptionId
        +CommerceOrderStatus orderStatus
        +CommercePaymentStatus paymentStatus
        +Long totalPaise
    }

    Hospital "1" <-- "0..*" Doctor
    User "1" <-- "0..1" Doctor
    Doctor "1" <-- "0..*" DoctorSlot
    Doctor "1" <-- "0..*" AppointmentWindow
    DoctorSlot "1" <-- "0..*" Appointment
    AppointmentWindow "1" <-- "0..*" Appointment
    TriageAssessment "0..1" <-- "0..*" Appointment
    PaymentOrder "0..1" <-- "0..1" Appointment
    Appointment "0..1" <-- "0..*" Appointment : followUp
    Appointment "1" <-- "0..1" ConsultationSession
    Appointment "1" <-- "0..*" Prescription
    Prescription "1" <-- "0..*" PrescriptionItem
    Prescription "0..1" <-- "0..1" Prescription : voidOf
    PaymentOrder "1" <-- "0..*" PaymentRefund
    Prescription "0..1" <-- "0..*" PharmacyCommerceOrder
```

---

## 4. Core System Sequence Diagrams

### 4.1 End-to-End Booking, 2-Phase Lock, Payment & Outbox Dispatch

```mermaid
sequenceDiagram
    actor P as Patient
    participant FE as PatientTriageBooking (React)
    participant SLOT as SlotController + Redis
    participant PAY as PaymentController + Service
    participant APPT as AppointmentController + Service
    participant OB as OutboxPublisherService
    participant DB as PostgreSQL

    P->>FE: Select doctor & slot
    FE->>SLOT: POST /api/v1/slots/{slotId}/hold
    SLOT->>DB: Redis SET NX EX 600 (or local map fallback)
    SLOT-->>FE: 200 Hold Active (600s)

    P->>FE: Apply coupon & proceed to Razorpay
    FE->>PAY: POST /api/v1/payments/create-order
    PAY->>DB: INSERT payment_orders (CREATED)
    PAY-->>FE: razorpayOrderId

    FE->>FE: Razorpay checkout callback (or Instant Pass)
    FE->>PAY: POST /api/v1/payments/verify
    PAY->>DB: SELECT payment_orders FOR UPDATE
    PAY->>PAY: Check HMAC-SHA256 & replay attack
    PAY->>DB: UPDATE status=PAID + INSERT payment_outbox (PENDING)
    PAY-->>FE: VerifyPaymentResponse (paymentOrderId)

    FE->>APPT: POST /api/v1/appointments (doctorId, slotId, assessmentId, paymentOrderId)
    APPT->>DB: Verify PAID order, lock DoctorSlot & AppointmentWindow FOR UPDATE
    APPT->>DB: Increment window.bookedCount, INSERT appointments (BOOKED)
    APPT->>SLOT: Release Redis soft hold (Lua delete)
    APPT-->>FE: 201 AppointmentResponse

    OB->>DB: Poll PENDING payment_outbox
    OB->>OB: Publish to Kafka (or direct email/PDF + WhatsApp fallback)
    OB->>DB: Append notification_audit_logs
```

### 4.2 Doctor Queue Claim, Early Invitation & WebRTC Video Session

```mermaid
sequenceDiagram
    actor D as Doctor
    actor P as Patient
    participant QM as QueueManagerService
    participant EI as EarlyInvitationService
    participant NOTIF as UserNotificationService
    participant CS as ConsultationService
    participant AI as FastAPI ai-service

    opt Doctor invites checked-in/upcoming patient early
        D->>EI: POST /api/v1/early-invitations
        EI->>NOTIF: Notify patient (EARLY_CONSULTATION_INVITATION)
        P->>EI: POST /api/v1/early-invitations/{id}/accept
        EI->>EI: queueStatus = WAITING, eligibleForWaitingRoom = true
    end

    D->>QM: POST /api/v1/appointments/{id}/claim
    QM->>QM: Verify WAITING, set DOCTOR_READY, joinDeadline = +10m
    QM->>NOTIF: Notify patient (CALL_INVITATION)

    D->>CS: POST /api/v1/consultations/appointments/{id}/start
    P->>CS: POST /api/v1/consultations/appointments/{id}/start
    CS->>CS: status = IN_PROGRESS, P2P WebRTC via /signals (800ms poll)

    D->>CS: POST /api/v1/consultations/appointments/{id}/end
    CS->>AI: POST /summarize-consultation (transcript + clinician notes)
    AI-->>CS: 5-section structured summary (clinician overrides enforced)
    CS-->>D: ConsultationSessionResponse (COMPLETED)
```

---

## 5. Activity Diagrams

### 5.1 End-to-End Patient Care Journey

```mermaid
flowchart TD
    Start(["Patient visits PulseCare"]) --> Auth{"Signed in?"}
    Auth -- "No" --> Login["Register or Login via /login or /signup"]
    Auth -- "Yes" --> Entry{"Entry Path"}
    Login --> Entry

    Entry -- "Interactive Body Map / Full Triage" --> Triage["Complete 6-step Intake & Attach Records"]
    Entry -- "Doctor / Specialty Shortcut" --> Shortcut["Enter 1-line Shortcut Complaint"]
    Entry -- "Ask AI Assistant" --> Chatbot["AI Chatbot (/ai/chatbot/stream or /api/chatbot/stream)"]
    Chatbot -- "Handoff to Triage" --> Triage

    Triage --> Assess["POST /api/v1/triage/assess + Safety Floor"]
    Assess --> Emergency{"Urgency == EMERGENCY?"}
    Emergency -- "Yes" --> Banner["Show Call 108 / 112 Banner + Priority Booking"]
    Emergency -- "No" --> PickDoc["Select Doctor, Window/Slot & Consultation Mode"]
    Banner --> PickDoc
    Shortcut --> PickDoc

    PickDoc --> Hold["Acquire 600s Redis Slot Hold"]
    Hold --> Pay["Create Razorpay Order & Verify HMAC-SHA256"]
    Pay --> Book["Lock Slot & Window -> Create BOOKED Appointment"]
    Book --> Type{"Consultation Type?"}

    Type -- "IN_PERSON" --> Queue["Check-In -> Waiting Room -> Doctor Exam"]
    Type -- "VIDEO" --> Video["Check-In / Claim -> WebRTC Room + Web Speech STT"]
    Video --> Summary["Doctor Ends Call -> LangGraph 5-Node Summary"]
    Queue --> Rx["Doctor Writes DRAFT -> Signs Rx (Immutable)"]
    Summary --> Rx

    Rx --> Post{"Next Action?"}
    Post -- "Download PDF" --> Pdf["GET /api/v1/prescriptions/{id}/pdf"]
    Post -- "Order Medicines" --> Pharm["Pharmacy Store / Cart / Checkout"]
    Post -- "Follow-Up Recommended" --> FollowUp["1-Click Follow-Up Booking"]
    Post -- "Cancel Earlier" --> Refund["Tiered Refund (100% / 50% / 25% / 0%)"]
```

### 5.2 Deterministic Triage Safety Floor & AI Fallback (`TriageService.java`)

```mermaid
flowchart TD
    In(["TriageRequest + Patient ID"]) --> CallAI{"aiServiceUrl configured?"}
    CallAI -- "Yes" --> PostAI["POST /triage-assess (ai-service)"]
    CallAI -- "No" --> RuleFallback["classifyWithRules() + suggestSpecialty() (aiPowered=false)"]
    PostAI --> AIOK{"Valid AI response?"}
    AIOK -- "Yes" --> AIRes["Use AI urgency, rationale, red flags, confidence"]
    AIOK -- "No / Exception" --> RuleFallback

    AIRes --> Floor["computeSafetyFloor(req, symptoms)"]
    RuleFallback --> Floor

    Floor --> Emg{"chestPain OR SOB OR pain >= 8 OR red-flag keyword?"}
    Emg -- "Yes" --> FloorEmg["safetyFloor = EMERGENCY"]
    Emg -- "No" --> Urg{"fever OR pain >= 5 OR durationDays >= 3?"}
    Urg -- "Yes" --> FloorUrg["safetyFloor = URGENT"]
    Urg -- "No" --> FloorRtn["safetyFloor = ROUTINE"]

    FloorEmg --> Compare["finalUrgency = max(initialUrgency, safetyFloor)"]
    FloorUrg --> Compare
    FloorRtn --> Compare

    Compare --> Upgraded{"finalUrgency != initialUrgency?"}
    Upgraded -- "Yes" --> Prefix["Prefix rationale: Safety upgrade from X to Y"]
    Upgraded -- "No" --> Keep["Keep rationale unchanged"]
    Prefix --> Save["Persist triage_assessments & return TriageResponse"]
    Keep --> Save
```

---

## 6. State Machine Diagrams

### 6.1 Appointment Lifecycle (`AppointmentStatus`)

```mermaid
stateDiagram-v2
    [*] --> BOOKED : "Slot & window locked after payment"
    BOOKED --> CONFIRMED : "Doctor ACCEPT / START or Consultation start"
    BOOKED --> CANCELLED : "Patient cancels (tiered refund)"
    BOOKED --> NO_SHOW : "Doctor marks NO_SHOW"
    BOOKED --> EXPIRED : "AppointmentLifecycleScheduler (>45m past slot)"
    CONFIRMED --> COMPLETED : "Doctor COMPLETE or Video session end"
    CONFIRMED --> CANCELLED : "Patient cancels (tiered refund)"
    CONFIRMED --> NO_SHOW : "Doctor marks NO_SHOW"
    CONFIRMED --> EXPIRED : "Consultation session window >45m expired"
    COMPLETED --> [*]
    CANCELLED --> [*]
    NO_SHOW --> [*]
    EXPIRED --> [*]
```

### 6.2 Live Waiting Queue Lifecycle (`QueueStatus`)

```mermaid
stateDiagram-v2
    [*] --> SCHEDULED : "Appointment booked"
    SCHEDULED --> CHECK_IN_OPEN : "Window opens (-15m)"
    SCHEDULED --> WAITING : "Early invitation accepted"
    CHECK_IN_OPEN --> WAITING : "Patient checks in"
    WAITING --> CLAIMED : "Queue claim started"
    WAITING --> DOCTOR_READY : "Doctor claims patient (10m deadline)"
    CLAIMED --> DOCTOR_READY : "Ready for room"
    DOCTOR_READY --> WAITING : "Doctor releases / claim timeout expires"
    DOCTOR_READY --> IN_PROGRESS : "Consultation started"
    IN_PROGRESS --> COMPLETED : "Consultation completed"
    SCHEDULED --> CANCELLED : "Appointment cancelled"
    WAITING --> CANCELLED : "Appointment cancelled"
    WAITING --> NO_SHOW : "Doctor marks NO_SHOW"
    DOCTOR_READY --> NO_SHOW : "Doctor marks NO_SHOW"
    COMPLETED --> [*]
    CANCELLED --> [*]
    NO_SHOW --> [*]
```

### 6.3 Prescription Lifecycle (`PrescriptionStatus` — Enforces DR-03)

```mermaid
stateDiagram-v2
    [*] --> DRAFT : "Doctor creates draft"
    DRAFT --> DRAFT : "Doctor edits notes / medications / follow-up"
    DRAFT --> [*] : "Doctor deletes draft"
    DRAFT --> SIGNED : "Doctor signs (requires >= 1 medication)"
    SIGNED --> VOIDED : "Doctor voids (creates NEW VOIDED row via void_of; original stays SIGNED)"
    VOIDED --> [*]
```

### 6.4 Doctor Onboarding, Consultation Session, Payment & Pharmacy Lifecycles

```mermaid
stateDiagram-v2
    [*] --> PENDING : "Doctor registers"
    PENDING --> APPROVED : "Admin approves"
    PENDING --> REJECTED : "Admin rejects (reason required)"
    REJECTED --> PENDING : "Doctor edits & resubmits profile"
    APPROVED --> SUSPENDED : "Admin suspends (reason required)"
    SUSPENDED --> PENDING : "Suspended doctor re-applies (notifies admins)"
    SUSPENDED --> APPROVED : "Admin reinstates"
```

```mermaid
stateDiagram-v2
    [*] --> SCHEDULED : "getOrCreateSession (VIDEO appt)"
    SCHEDULED --> WAITING : "First participant opens room"
    WAITING --> IN_PROGRESS : "Doctor/Patient calls /start within -15m..+45m"
    SCHEDULED --> IN_PROGRESS : "Direct /start"
    IN_PROGRESS --> COMPLETED : "Doctor calls /end -> LangGraph summary stored"
    COMPLETED --> [*]
```

```mermaid
stateDiagram-v2
    [*] --> CREATED : "Razorpay /create-order"
    CREATED --> PAID : "HMAC-SHA256 verified"
    CREATED --> FAILED : "Signature mismatch / replay detected"
    PAID --> REFUNDED : "100% refund processed"
    PAID --> PARTIALLY_REFUNDED : "50% or 25% refund processed"
    FAILED --> [*]
    REFUNDED --> [*]
    PARTIALLY_REFUNDED --> [*]
```

```mermaid
stateDiagram-v2
    [*] --> NEW : "Patient creates legacy Rx pharmacy order"
    NEW --> DISPENSED : "Pharmacist dispenses"
    DISPENSED --> PICKED_UP : "Pharmacist marks picked up"
    NEW --> CANCELLED : "Patient or Pharmacist cancels"
    DISPENSED --> CANCELLED : "Pharmacist cancels with reason"
    PICKED_UP --> [*]
    CANCELLED --> [*]
```

```mermaid
stateDiagram-v2
    [*] --> PENDING_PAYMENT : "Pharmacy checkout order created"
    PENDING_PAYMENT --> PLACED : "Payment verified & stock deducted"
    PLACED --> CONFIRMED : "Order confirmed"
    CONFIRMED --> PROCESSING : "Packing"
    PROCESSING --> SHIPPED : "Dispatched"
    SHIPPED --> DELIVERED : "Completed"
    PENDING_PAYMENT --> CANCELLED : "Abandoned / cancelled"
    PLACED --> REFUNDED : "Refunded"
```

