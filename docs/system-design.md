# System Design (Combined for All Implemented Sprints) — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)

---

## 1. Purpose and Architectural Style

This document presents the **combined system design** across all six implemented sprints (`main_v2`, Flyway `V1`–`V33`). PulseCare follows a **modular-monolith core API + specialized AI microservices + Single-Page Application (SPA)** architecture:

1. **Frontend SPA (`apps/frontend`)**: React 19 + TypeScript + Vite 8 application deployed on Vercel (`https://smart-healthcare-appointment-wheat.vercel.app`).
2. **Core Clinical & Commerce Backend (`apps/backend`)**: Spring Boot 3.3.5 / Java 21 REST API deployed on Render (`https://smart-healthcare-appointment-1-gsjm.onrender.com`), structured cleanly into vertical domain modules (`auth`, `user`, `clinic`, `pharmacy`, `payment`, `notification`, `common`).
3. **Clinical AI & Live-DB Chatbot Service (`apps/ai-service`)**: FastAPI + LangChain + LangGraph microservice deployed on Render (`https://smart-healthcare-appointment-2-hul8.onrender.com`), providing pre-visit triage, consultation summarization, doctor queue advising, pre-visit patient history summarization, and the live-DB-backed `/chatbot/*` SSE assistant.
4. **Standalone Conversational RAG Chatbot (`apps/chatbot`)**: FastAPI + 10-node LangGraph agentic workflow with hybrid retrieval (dense cosine + BM25 + RRF + CRAG grading), SSE streaming, and user-scoped memory.

---

## 2. Combined System & Deployment Architecture

![PulseCare Combined System and Deployment Architecture](diagrams/system-architecture.png)

### Deployment & Proxy Topology

```mermaid
flowchart LR
    User["End User Browser (Patient / Doctor / Admin / Pharmacist)"]
    Vercel["Vercel Edge (smart-healthcare-appointment-wheat.vercel.app)"]
    Backend["Spring Boot API (smart-healthcare-appointment-1-gsjm.onrender.com)"]
    AIService["FastAPI AI + Live Chatbot Service (smart-healthcare-appointment-2-hul8.onrender.com)"]
    Chatbot["Standalone RAG Chatbot (:8000 / VITE_CHATBOT_API_URL)"]
    PG[("PostgreSQL 16 (Flyway V1..V33)")]
    Redis[("Redis 7 (Slot Holds + WebRTC Signals)")]
    Kafka["Kafka (Optional Outbox Bus)"]
    Ext["External Providers (Razorpay / Gemini / OpenRouter / Cloudinary / SMTP / WhatsApp)"]

    User -->|HTTPS + WebRTC P2P Media| Vercel
    Vercel -->|"/api/* rewrite"| Backend
    Vercel -->|"/ai/* (incl. /ai/chatbot/*) rewrite"| AIService
    User -.->|"Optional /api/chatbot/* SSE"| Chatbot
    Backend -->|REST :8001| AIService
    AIService -->|Live DB queries| Backend
    Backend -->|JDBC / JPA| PG
    Backend -->|Lettuce / Lua| Redis
    Backend -.->|Optional Async| Kafka
    Backend -->|SDK / HTTPS| Ext
    AIService -->|LLM HTTPS| Ext
    Chatbot -->|ORM + Hybrid RAG| PG
```

### Environment Routing Matrix

| Environment | Frontend Origin | `/api/*` Target | `/ai/*` Target | `/ai/chatbot/*` / `/api/chatbot/*` Target |
|---|---|---|---|---|
| **Production (Vercel + Render)** | `https://smart-healthcare-appointment-wheat.vercel.app` | `https://smart-healthcare-appointment-1-gsjm.onrender.com/api/:path*` (`vercel.json`) | `https://smart-healthcare-appointment-2-hul8.onrender.com/:path*` (`vercel.json`) | Defaults to `/ai/chatbot` (overridable via `VITE_CHATBOT_API_URL`) |
| **Local Vite Dev (`vite.config.ts`)** | `http://localhost:5173` | `http://127.0.0.1:8080` | `http://127.0.0.1:8001` (strips `/ai` prefix) | `http://127.0.0.1:8001/chatbot` (or `:8000`) |
| **Docker Compose (`docker/docker-compose.yml`)** | `http://localhost:5173` | `http://backend:8080` | `http://ai-service:8001` (`full` profile) | `http://ai-service:8001/chatbot` / local FastAPI |
| **Automated Backend Tests (`application-test.yml`)** | — | H2 PostgreSQL-mode (`jdbc:h2:mem:healthcare_test`) | Unreachable / `MockRestServiceServer` fallback | `TestClient` + SQLite (`apps/chatbot` & `apps/ai-service`) |

---

## 3. Subsystem Decomposition

### 3.1 Spring Boot Backend Modules (`apps/backend`, 244 Java source files, 26 Controllers)

| Package | Responsibility | Controllers | Key Services |
|---|---|---|---|
| **`auth`** | Registration, login, JWT HS256 (15m), SHA-256 refresh rotation (7d), password reset via link / 6-digit OTP / instant reset (`V22`), login & reset rate limiting (`429`), RBAC filter | `AuthController` (`/api/auth`) | `AuthService`, `AuthRateLimitService`, `JwtService`, `PasswordResetService`, `AuthEmailService`, `CustomUserDetailsService` |
| **`user`** | Patient demographics, health profile (`V19`), GDPR/HIPAA export & account soft-deletion | `PatientProfileController` (`/api/v1/users/me/profile`), `ComplianceController` (`/api/v1/compliance`) | `ComplianceService`, `UserRepository` |
| **`clinic`** | Hospitals (`hospitals.csv`), doctors (`REJECTED`/`SUSPENDED` reapply), weekly schedules & leaves (`V28`, `V33` `is_active`), 2-phase slot holds, 1h windows & live queue (`V31`–`V32`), early invitations, AI triage + safety floor, WebRTC signaling & LangGraph summaries, Rx lifecycle + PDF, medical records vault (`V29`), reviews, admin analytics & CSV export | `AdminDashboardController`, `AdminDoctorController`, `AppointmentController`, `ConsultationController`, `DoctorController`, `DoctorProfileController`, `DoctorReviewController`, `EarlyInvitationController`, `FileController`, `HospitalController`, `PatientOrdersController`, `PharmacyController`, `PrescriptionController`, `SlotController`, `TriageController` | `AppointmentService`, `QueueManagerService`, `EarlyInvitationService`, `SlotGeneratorService`, `RedisSlotReservationService`, `TriageService`, `ConsultationService`, `PrescriptionService`, `PrescriptionPdfService`, `FileStorageService`, `PatientHistorySummaryService`, `AdminDashboardService`, `AdminDoctorService`, `AdminExportService`, `AppointmentLifecycleScheduler` |
| **`payment`** | Razorpay orders, HMAC-SHA256 verification & anti-replay, 4-tier + complimentary cancellation refunds, transactional outbox, Kafka/direct email PDF receipt & WhatsApp dispatch, audit logs, testbench | `PaymentController` (`/api/v1/payments`), `PaymentTestbenchController` (`/api/v1/payments/testbench`) | `PaymentService`, `RefundService`, `OutboxEventService`, `OutboxPublisherService`, `PaymentReceiptEmailService`, `PdfReceiptGeneratorService`, `WhatsAppNotificationService`, `NotificationAuditService`, `MinioStorageService` |
| **`pharmacy`** | Medicine catalog (`V25`–`V27`), persistent shopping cart, e-commerce checkout + stock deduction, PDF tax invoices | `MedicineCatalogController`, `PharmacyCartController`, `PharmacyCheckoutController`, `PharmacyUserOrdersController` | `MedicineService`, `PharmacyCartService`, `PharmacyCommerceOrderService`, `PharmacyInvoicePdfService` |
| **`notification`** | In-app notification feed, read state, call/queue alerts (`V30_3`) | `NotificationController` (`/api/v1/notifications`) | `UserNotificationService` |
| **`common`** | Global exception mapping (`400`/`401`/`404`/`409`), standard DTO wrappers, health ping | `PingController` (`/api/ping`) | `GlobalExceptionHandler` |

### 3.2 Frontend SPA (`apps/frontend`, 75 TypeScript/TSX modules)
- **Routing & Guards (`App.tsx`, `ProtectedRoute.tsx`)**: Role-gated routes for `PATIENT`, `DOCTOR`, `ADMIN`, `PHARMACIST`, and shared telehealth (`PATIENT` / `DOCTOR`), plus public landing, doctor directory, pharmacy store, cart, and auth/password-reset pages.
- **Resilience Services (`services/api.ts`, `services/bookingDraft.ts`)**: Single-flight promise deduplication for silent `401` token refresh; per-user 24-hour `localStorage` booking draft persistence excluding payment secrets.
- **Realtime & Telehealth (`NotificationContext.tsx`, `VideoConsultationRoom.tsx`)**: 8s notification polling + Web Audio chime + native browser notifications; native `RTCPeerConnection` (Google STUN + optional TURN) with 800ms signaling bus polling, canvas/audio fallback stream, and Web Speech API (`SpeechRecognition`) live dialogue capture.
- **Embedded AI Assistant (`features/chatbot/*`)**: Global floating widget (hidden during active `/consultation/*`) communicating via SSE with per-user scoped history (`pulsecare_chat_history:<sub|guest>`).

### 3.3 AI Microservice (`apps/ai-service`) & Chatbot (`apps/chatbot`)
- **`apps/ai-service` Endpoints (`main.py`)**:
  - `GET /health`
  - `POST /triage-assess` (`triage.py`)
  - `POST /summarize-consultation` (`graph.py` 5-node LangGraph: `clean_and_normalize_transcript` → `condense_transcript` / `map_reduce_condense_transcript` → `synthesize_clinical_summary` → `verify_and_enforce_guardrails`)
  - `POST /queue-advisor` (`queue_advisor.py`)
  - `POST /summarize-patient-history` (`history_summary.py`)
  - `POST /chatbot/message`, `POST /chatbot/stream`, `POST /chatbot/feedback`, `DELETE /chatbot/sessions/{session_id}` (`chatbot.py` — live backend DB queries for doctors, hospitals, pharmacy, and authenticated appointments)
- **`apps/chatbot/backend` Endpoints**: `/api/chatbot/{message,stream,sessions,feedback,admin/ingest}`, `/api/memory/*`, `/api/documents/*`, plus 10-node LangGraph (`input_guard` → `emergency_detector` → `query_understanding` → `router` → `retriever` ⇄ `document_grader` → `tool_executor` → `answer_generator` → `grounding_verifier` → `safety_postprocessor`).

---

## 4. Combined Database Design (30 JPA Entities · Flyway `V1`–`V33`)

All schema changes are additive, versioned PostgreSQL migrations managed by Flyway (`V1__baseline.sql` through `V33__doctor_slot_active_flag.sql`, 36 scripts). Core clinical tables link via scalar `UUID` foreign keys, while `pharmacy` commerce entities use JPA `@ManyToOne` / `@OneToMany` associations.

```mermaid
erDiagram
    users ||--o{ refresh_tokens : "has"
    users ||--o{ password_reset_tokens : "requests"
    users ||--o| doctors : "profile_for"
    users ||--o{ user_notifications : "receives"
    users ||--o{ triage_assessments : "submits"
    users ||--o{ triage_attachments : "uploads"
    users ||--o| pharmacy_carts : "owns"
    users ||--o{ pharmacy_commerce_orders : "places"

    hospitals ||--o{ doctors : "affiliates"
    doctors ||--o{ doctor_schedule_templates : "defines"
    doctors ||--o{ doctor_leaves : "schedules"
    doctors ||--o{ doctor_slots : "generates"
    doctors ||--o{ appointment_windows : "opens"

    doctor_slots ||--o{ appointments : "books"
    appointment_windows ||--o{ appointments : "groups"
    triage_assessments ||--o{ appointments : "informs"
    appointments ||--o| appointments : "parent_follow_up"
    appointments ||--o| consultation_sessions : "conducts"
    appointments ||--o| doctor_reviews : "rated_by"
    appointments ||--o{ prescriptions : "produces"
    appointments ||--o{ early_consultation_invitations : "invites"
    appointments ||--o{ queue_audit_events : "audits"

    prescriptions ||--o{ prescription_items : "contains"
    prescriptions ||--o| prescriptions : "void_of"
    prescriptions ||--o{ pharmacy_orders : "fulfilled_by"

    payment_orders ||--o| appointments : "pays_for"
    payment_orders ||--o{ payment_refunds : "refunded_by"
    payment_orders ||--o{ notification_audit_logs : "logs"
    payment_orders ||--o{ payment_outbox : "emits"

    medicine_categories ||--o{ medicines : "categorizes"
    pharmacy_carts ||--o{ pharmacy_cart_items : "contains"
    medicines ||--o{ pharmacy_cart_items : "referenced_in"
    pharmacy_commerce_orders ||--o{ pharmacy_commerce_order_items : "contains"
    medicines ||--o{ pharmacy_commerce_order_items : "sold_in"
```

---

## 5. Security, Concurrency, and Resilience Architecture

### 5.1 Authentication & RBAC (`SecurityConfig.java`, `JwtAuthenticationFilter.java`)
- **Stateless Sessions:** `SessionCreationPolicy.STATELESS`; BCrypt (10 rounds) password hashing; HS256 JWT (15-min TTL) + 48-byte random opaque refresh token stored as SHA-256 hash (7-day TTL, rotated on single use).
- **Method-Level Enforcement:** `@EnableMethodSecurity` with `@PreAuthorize("hasRole(...)")` across `ADMIN`, `DOCTOR`, `PATIENT`, and `PHARMACIST` endpoints, plus IDOR ownership checks inside `AppointmentService`, `PrescriptionService`, `ConsultationService`, `FileController`, `RefundService`, `NotificationController`, and `PharmacyCommerceOrderService`.
- **Input & CSV Hardening:** Strong password regex (`RegisterRequest.java`, `passwordValidator.ts`), E.164 phone regex (`phoneValidator.ts`), JPA parameterized queries, and CSV formula-injection escaping (`AdminExportService`).

### 5.2 Double-Booking & Concurrency Control
1. **Pre-Checkout Soft Hold (Redis 7):** `RedisSlotReservationService.acquireHold` executes atomic `SET slot:hold:<id> <patientId> NX EX 600` and releases via atomic Lua compare-and-delete (`get == ARGV[1] then del`).
2. **Checkout Booking Lock (PostgreSQL):** `AppointmentService.book` enforces `require-paid-order=true`, locks the `DoctorSlot` and 1-hour `AppointmentWindow` with `@Lock(LockModeType.PESSIMISTIC_WRITE)` (`SELECT ... FOR UPDATE`), verifies capacity (`bookedCount < capacity`), and links the `PaymentOrder` atomically.
3. **Payment Idempotency & Anti-Replay (`PaymentService`):** Locks `PaymentOrder` via `findByRazorpayOrderIdForUpdate`, returns immediately if already `PAID`, verifies HMAC-SHA256 using constant-time `MessageDigest.isEqual`, and rejects any `razorpayPaymentId` previously bound to a different order.

### 5.3 Cross-Cutting Graceful Degradation Matrix

| Component | Primary Mechanism | Verified Fallback Behavior |
|---|---|---|
| **Redis 7** | Slot soft-hold (`SET NX EX`) & WebRTC ZSet signals | In-memory `ConcurrentHashMap` / local room signal queues |
| **Apache Kafka** | `OutboxPublisherService` → `payment-receipt-topic` | `KAFKA_AUTO_STARTUP=false` default; invokes `PaymentReceiptEmailService.onPaymentSuccess` directly |
| **AI Service / LLM** | FastAPI + Gemini / OpenRouter (`:8001`) | Deterministic rule classifier (`ai_powered=false`), queue priority sort, template summary + `TriageService.computeSafetyFloor()` |
| **Cloudinary** | Remote attachment & medical record uploads | Local filesystem fallback (`./uploads`) |
| **Gmail SMTP** | `JavaMailSender` HTML + PDF dispatch | Logs simulated email / reset URL & records audit entry |
| **Razorpay Gateway** | Live order & refund APIs | Simulated `order_sim_*` / `rfnd_sim_*` in test/dev mode when unconfigured |
| **Camera / Mic** | `navigator.mediaDevices.getUserMedia` | Animated HTML5 Canvas + silent `AudioContext` fallback stream |

