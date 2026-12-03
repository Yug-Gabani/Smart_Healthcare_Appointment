# Object Design — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Object-Oriented Architecture & Layering

PulseCare enforces a strict four-layer object model in `apps/backend` (`com.group6.healthcare.*`), paired with typed DTO interfaces and resilient client service objects in `apps/frontend/src/`:

1. **Boundary / Controller Layer :** Validates HTTP payloads (`@Valid`), enforces coarse RBAC (`@PreAuthorize`), extracts `AppUserPrincipal` identity from `SecurityContext`, and maps domain responses via immutable Java `record` DTOs.
2. **Application / Service Layer :** Encapsulates `@Transactional` workflows, business invariants, state-machine guards, pessimistic locking, IDOR ownership validation, and external service fallbacks.
3. **Persistence / Repository Layer :** Spring Data JPA interfaces extending `JpaRepository<Entity, UUID>`, defining custom `@Lock(LockModeType.PESSIMISTIC_WRITE)` queries (`findForUpdate`) and SQL projections.
4. **Domain / Entity Layer (`*Entity` & Enums):** 30 JPA `@Entity` classes backed by 23 domain enums and PostgreSQL Flyway schemas (`V1`–`V32`).

---

## 2. Design Patterns Applied

| Pattern | Concrete Implementation | Problem Solved |
|---|---|---|
| **Service Layer & `@Transactional` Boundary** | `AppointmentService`, `PrescriptionService`, `PaymentService`, `RefundService`, `QueueManagerService`, `PharmacyCommerceOrderService` | Ensures atomic multi-table updates (e.g., locking slot + incrementing window + linking payment + inserting outbox row). |
| **Repository Pattern** | 31 Spring Data JPA repositories across `auth`, `user`, `clinic`, `payment`, `pharmacy`, `notification` | Decouples business logic from SQL/PostgreSQL vs. H2 test dialect; isolates `FOR UPDATE` locking queries. |
| **Immutable DTO Boundary (`record`)** | 50+ Java `record` types (`RegisterRequest`, `TriageRequest`, `VerifyPaymentRequest`, `AppointmentResponse`, `PrescriptionResponse`, etc.) | Prevents over-posting and unintended mutation of API contracts across controller-service boundaries. |
| **Transactional Outbox + Relay** | `OutboxEventService` + `PaymentOutbox` + `OutboxPublisherService` | Guarantees payment success events are persisted in the same DB transaction as `PaymentOrder.Status = PAID` and never lost even when Kafka is offline. |
| **State Machine / Lifecycle Guards** | `AppointmentStatus`, `QueueStatus`, `PrescriptionStatus`, `DoctorStatus`, `ConsultationSessionStatus`, `PharmacyOrderStatus`, `CommerceOrderStatus` | Rejects illegal transitions (e.g., editing/deleting `SIGNED` Rx, signing empty Rx, cancelling `COMPLETED` appointments) with `BusinessRuleException` / `ConflictException`. |
| **Factory & Strategy Pattern** | `apps/ai-service/llm_factory.py` (`get_llm()`), `WhatsAppNotificationService` (Meta Cloud API v21 vs. Twilio), `FileStorageService` (Cloudinary vs. local disk) | Swaps LLM providers (Gemini / OpenRouter / None) and notification/storage providers at runtime via configuration without changing callers. |
| **Graceful Degradation / Fallback** | `RedisSlotReservationService` (`ConcurrentHashMap` fallback), `ConsultationService` (in-memory signal queues + deterministic summary), `TriageService` (rule engine + safety floor), `OutboxPublisherService` (direct email call) | Prevents single-component outages (Redis, Kafka, AI service, SMTP, Cloudinary) from breaking core clinical flows. |
| **Single-Flight Promise Deduplication** | `apps/frontend/src/services/api.ts` (`refreshPromise`) | Ensures concurrent `401` API responses trigger only one `POST /api/auth/refresh` call and replay all queued requests with the rotated JWT. |
| **Exception Translation** | `GlobalExceptionHandler` (`@RestControllerAdvice`) | Translates `ResourceNotFoundException` → `404`, `BusinessRuleException`/`IllegalArgumentException` → `400`, `ConflictException` → `409`, `BadCredentialsException` → `401`. |

---

## 3. Core Backend Object Specifications

### 3.1 `auth` Package

#### `AuthService` 
- **Collaborators:** `UserRepository`, `DoctorRepository`, `RefreshTokenRepository`, `PasswordEncoder` (BCrypt), `JwtService`, `JwtProperties`.
- **Invariants:**
  - `ADMIN` self-registration is unconditionally rejected (`BusinessRuleException`).
  - `DOCTOR` registration requires non-blank `specialty` and `registrationNumber`, and initializes `Doctor.status = PENDING`.
  - Refresh tokens are 48-byte random opaque hex strings; only their SHA-256 hash is persisted in `refresh_tokens`; rotation revokes the consumed token immediately.
- **Public Contract:**
  - `register(RegisterRequest req): TokenResponse`
  - `login(LoginRequest req): TokenResponse`
  - `refresh(String rawRefreshToken): TokenResponse`
  - `logout(UUID userId): void`
  - `me(UUID userId): MeResponse`

#### `PasswordResetService` 
- **Collaborators:** `UserRepository`, `PasswordResetTokenRepository`, `RefreshTokenRepository`, `PasswordEncoder`, `AuthEmailService`.
- **Invariants:** Anti-enumeration on `requestReset` (unknown/disabled accounts exit silently while returning `200 OK`); tokens expire in 60 minutes, are stored as SHA-256 hashes, and `confirmReset` revokes all active refresh tokens for the user.

---

### 3.2 `clinic` Package

#### `TriageService` 
- **Collaborators:** `TriageAssessmentRepository`, `RestClient` (`app.ai.service-url`), `ObjectMapper`.
- **Invariants:**
  - **Safety Floor Guarantee (`computeSafetyFloor`):** Deterministic evaluation of `chestPain`, `shortnessOfBreath`, `painLevel >= 8`, or red-flag keywords (`"chest pain"`, `"chest tightness"`, `"shortness of breath"`, `"severe bleeding"`, `"unconscious"`) always yields `Urgency.EMERGENCY`; `fever`, `painLevel >= 5`, or `durationDays >= 3` yields at least `Urgency.URGENT`.
  - **Monotonicity:** `finalUrgency = max(aiUrgency, safetyFloor)` where `EMERGENCY < URGENT < ROUTINE` by enum ordinal (`a.ordinal() < b.ordinal() ? a : b`).
  - Any upgrade prepends `"[Safety upgrade from X to Y — red flag detected in intake]. "` to `rationale`.
- **Key Methods:**
  - `assess(UUID patientId, TriageRequest req): TriageResponse`
  - `computeSafetyFloor(TriageRequest req, List<String> symptoms): Urgency` *(package-private / testable)*
  - `tryAiAssessment(TriageRequest req, List<String> symptoms): AiResult`

#### `AppointmentService` 
- **Collaborators:** `AppointmentRepository`, `DoctorRepository`, `DoctorSlotRepository`, `AppointmentWindowRepository`, `TriageAssessmentRepository`, `TriageAttachmentRepository`, `PaymentOrderRepository`, `ConsultationSessionRepository`, `RedisSlotReservationService`, `RefundService`, `UserNotificationService`, `BookingProperties`.
- **Invariants:**
  - When `app.booking.require-paid-order=true`, `verifyPaymentOrderOrThrow` guarantees a `PAID`, unlinked `PaymentOrder` belonging to `patientId`.
  - `book()` acquires pessimistic write locks on `DoctorSlot` and 1-hour `AppointmentWindow`, verifying `bookedCount < capacity` before transitioning `AppointmentWindowStatus` to `FULL` if capacity is reached.
  - `reschedule()` swaps slots atomically (`oldSlot.booked=false`, `newSlot.booked=true`), resets status to `BOOKED`, and increments `rescheduleCount`.
  - `bookFollowUp()` is restricted to `COMPLETED` parent appointments and links `parentAppointmentId`.
- **Public Contract:**
  - `book(UUID patientId, BookAppointmentRequest req): AppointmentResponse`
  - `listForPatient(UUID patientId): List<AppointmentResponse>`
  - `listForDoctor(UUID doctorUserId, DoctorQueueScope scope): List<AppointmentResponse>`
  - `doctorAction(UUID doctorUserId, UUID appointmentId, PatchAppointmentRequest req): AppointmentResponse`
  - `cancel(UUID patientId, UUID appointmentId): AppointmentResponse`
  - `reschedule(UUID patientId, UUID appointmentId, UUID newSlotId): AppointmentResponse`
  - `bookFollowUp(UUID patientId, UUID originalId, UUID slotId, ConsultationType type): AppointmentResponse`

#### `QueueManagerService` & `EarlyInvitationService` (`clinic/service/`)
- **`QueueManagerService`:** Manages day-of-visit `QueueStatus` (`SCHEDULED → WAITING → DOCTOR_READY → IN_PROGRESS → COMPLETED`) using pessimistic appointment locks, window time bounds (`checkInOpenMinutesBeforeWindow=15`, `doctorClaimTimeoutMinutes=10`), `QueueAuditEvent` append-only records, and `UserNotificationService` alerts.
- **`EarlyInvitationService`:** Allows doctors to invite checked-in/upcoming patients earlier (`EarlyConsultationInvitation`: `PENDING → ACCEPTED | DECLINED | EXPIRED | CANCELLED`) with configurable `earlyInvitationExpiryMinutes=5`.

#### `PrescriptionService` 
- **Collaborators:** `PrescriptionRepository`, `PrescriptionItemRepository`, `DoctorRepository`, `AppointmentRepository`, `UserRepository`.
- **Invariants (`DR-03`):**
  - At most one active `DRAFT` or unvoided `SIGNED` prescription per `appointmentId` (`ConflictException`).
  - Only `DRAFT` prescriptions may be edited (`updateDraft`), deleted (`delete`), or signed (`sign`).
  - Signing an empty prescription (0 items) throws `BusinessRuleException`.
  - `SIGNED` prescriptions are immutable; `voidSigned` inserts a **new** `VOIDED` row linked via `voidOf` and copies all `PrescriptionItem` rows, preserving the original row intact.

#### `ConsultationService` 
- **Collaborators:** `ConsultationSessionRepository`, `AppointmentRepository`, `StringRedisTemplate`, `RestClient` (`ai-service`), `UserNotificationService`.
- **Invariants:**
  - Video-only enforcement (`ConsultationType.VIDEO`); rejects `CANCELLED`, `EXPIRED`, `NO_SHOW`, or `COMPLETED` sessions.
  - Enforces `-15 min` to `+45 min` join window (`auto-expires` stale sessions beyond `+45 min`).
  - Signaling uses Redis sorted sets (`ZSet`, 180s TTL, Lua monotonic timestamp) with transparent fallback to `ConcurrentHashMap<String, Deque<SignalEntry>>`.
  - `endConsultation()` enforces **clinician precedence**: non-blank doctor notes/observations/actions/follow-up always override AI-generated fields from `/summarize-consultation`.

#### `RedisSlotReservationService` 
- **Invariants:** Default soft-hold TTL `600s`; `acquireHold` uses `SET NX EX` when Redis is healthy, or same-holder TTL extension; atomic Lua script ensures only the holding patient can release; transparent `ConcurrentHashMap<UUID, LocalHold>` fallback when Redis fails.

---

### 3.3 `payment` & `pharmacy` Packages

#### `PaymentService` & `RefundService` (`payment/service/`)
- **`PaymentService`:**
  - `createOrder` builds Razorpay order (`"INR"`) or `"order_sim_"` fallback, storing `PaymentOrder(Status.CREATED)`.
  - `verifyPayment` runs under `@Transactional(noRollbackFor = IllegalArgumentException.class)` so `FAILED` status writes persist on forgery/mismatch; uses `findByRazorpayOrderIdForUpdate`, idempotent early return if `PAID`, cross-order `razorpayPaymentId` replay check, and constant-time HMAC-SHA256 verification (`MessageDigest.isEqual`), followed by `OutboxEventService.recordPaymentSuccess(...)`.
- **`RefundService`:**
  - Pure `calculateRefund(slot, order, simulatedHoursRemaining)` computes `RefundTier` (`FULL_100`, `PARTIAL_50`, `PARTIAL_25`, `NO_REFUND_0`, `FREE_CONSULTATION`) and exact paise split.
  - `processCancelAndRefund` transitions appointment to `CANCELLED`, frees `DoctorSlot`, invokes Razorpay refund API (or `rfnd_sim_`), updates `PaymentOrder`, persists `PaymentRefund`, and logs `NotificationAuditLog(Channel.REFUND)`.

#### `PharmacyCommerceOrderService` (`pharmacy/service/PharmacyCommerceOrderService`)
- **Collaborators:** `PharmacyCartRepository`, `PharmacyCommerceOrderRepository`, `MedicineRepository`, `PrescriptionRepository`, `UserRepository`, `PaymentService`.
- **Invariants:** Checks stock availability and prescription requirement (`requiresPrescription && prescriptionId == null` unless `forceBuy` sandbox flag); deducts medicine `stockQuantity`, clears `PharmacyCart`, and guarantees idempotent `verifyPayment`.

---


## 4. Object Design Class Diagram (Core Services & Entities)

```mermaid
classDiagram
    class AuthService {
        -PasswordEncoder passwordEncoder
        -JwtService jwtService
        -JwtProperties jwtProperties
        +register(RegisterRequest) TokenResponse
        +login(LoginRequest) TokenResponse
        +refresh(String) TokenResponse
        +logout(UUID) void
        +me(UUID) MeResponse
    }

    class TriageService {
        -RestClient restClient
        -ObjectMapper objectMapper
        +assess(UUID, TriageRequest) TriageResponse
        +computeSafetyFloor(TriageRequest, List~String~) Urgency
        +tryAiAssessment(TriageRequest, List~String~) AiResult
    }

    class RedisSlotReservationService {
        +acquireHold(UUID, UUID, Integer) HoldResult
        +isSlotAvailableForPatient(UUID, UUID) boolean
        +releaseHold(UUID, UUID) void
    }

    class AppointmentService {
        -RedisSlotReservationService reservationService
        -RefundService refundService
        -BookingProperties bookingProperties
        -UserNotificationService notificationService
        +book(UUID, BookAppointmentRequest) AppointmentResponse
        +reschedule(UUID, UUID, UUID) AppointmentResponse
        +bookFollowUp(UUID, UUID, UUID, ConsultationType) AppointmentResponse
        +doctorAction(UUID, UUID, PatchAppointmentRequest) AppointmentResponse
        +cancel(UUID, UUID) AppointmentResponse
    }

    class QueueManagerService {
        -UserNotificationService notificationService
        +checkIn(UUID, UUID) QueueActionResponse
        +claim(UUID, UUID) QueueActionResponse
        +release(UUID, UUID) QueueActionResponse
    }

    class ConsultationService {
        -StringRedisTemplate redisTemplate
        -RestClient restClient
        -UserNotificationService notificationService
        +getOrCreateSession(UUID, UUID) ConsultationSessionResponse
        +startSession(UUID, UUID) ConsultationSessionResponse
        +endConsultation(UUID, UUID, ConsultationEndRequest) ConsultationSessionResponse
        +pushSignal(UUID, UUID, ConsultationSignalMessage) void
    }

    class PrescriptionService {
        +createDraft(UUID, CreatePrescriptionRequest) PrescriptionResponse
        +updateDraft(UUID, UUID, UpdatePrescriptionRequest) PrescriptionResponse
        +sign(UUID, UUID) PrescriptionResponse
        +voidSigned(UUID, UUID, VoidPrescriptionRequest) PrescriptionResponse
    }

    class PaymentService {
        +createOrder(CreatePaymentOrderRequest, UUID) CreatePaymentOrderResponse
        +verifyPayment(VerifyPaymentRequest) VerifyPaymentResponse
    }

    class RefundService {
        +calculateRefund(DoctorSlot, PaymentOrder, Double) RefundCalculationResult
        +processCancelAndRefund(UUID, UUID, CancelAndRefundRequest) CancelAndRefundResponse
    }

    class OutboxEventService {
        +recordPaymentSuccess(UUID) void
    }

    class OutboxPublisherService {
        +publishPending() void
    }

    class PharmacyCommerceOrderService {
        -PaymentService paymentService
        +createOrder(UUID, PharmacyCheckoutRequest) PharmacyCheckoutResponse
        +verifyPayment(UUID, VerifyPharmacyPaymentRequest) CommerceOrderResponse
    }

    class UserNotificationService {
    <<service>>
    }

    AppointmentService --> RedisSlotReservationService : reserves slots
    AppointmentService --> RefundService : processes refunds
    AppointmentService --> PaymentService : reads payment information
    PaymentService --> OutboxEventService : records payment success
    PharmacyCommerceOrderService --> PaymentService : processes payments
    AppointmentService --> UserNotificationService : sends notifications
    QueueManagerService --> UserNotificationService : sends notifications
    ConsultationService --> UserNotificationService : sends notifications
```

## 5. Frontend Service Object Specifications (`apps/frontend/src/`)

| Module | Object / Export | Responsibilities & State Contract |
|---|---|---|
| `services/api.ts` | `request<T>()`, domain API clients (`authApi`, `triageApi`, `appointmentsApi`, `consultationsApi`, `prescriptionsApi`, `paymentsApi`, `pharmacyCommerceApi`, `notificationsApi`, `adminApi`) | Attaches `Bearer` JWT from `localStorage`; catches `401` and shares single in-flight `refreshPromise` across concurrent callers; wipes `pulsecare_token`, `pulsecare_refresh`, `pulsecare_user` if refresh fails. |
| `services/bookingDraft.ts` | `saveBookingDraft`, `loadBookingDraft`, `clearBookingDraft` | Scopes key as `pulsecare_booking_draft:<userId>`, enforces `24h` TTL (`BOOKING_DRAFT_TTL_MS`), and intentionally strips all payment credentials. |
| `context/NotificationContext.tsx` | `NotificationProvider`, `useNotifications()` | Polls `/api/v1/notifications` every `8000ms` + on window focus/visibility; tracks `seenIdsRef` to prevent initial mount alert storms; fires Web Audio chime and `new Notification(...)` for background tabs or `CALL_INVITATION` / `EARLY_CONSULTATION_INVITATION`. |
| `features/chatbot/hooks/useChatbot.ts` | `useChatbot()` | Scopes `localStorage` keys per JWT `sub` or `'guest'`; parses SSE stream (`metadata`, `token`, `citations`, `done`); manages loading, error, session reset, and feedback submission. |
| `utils/passwordValidator.ts` & `phoneValidator.ts` | `validateStrongPassword`, `getPasswordStrength`, `validatePhoneNumber` | Mirrors backend DTO validation rules (8+ chars, upper, lower, digit, symbol; optional phone with 7–15 digits). |

