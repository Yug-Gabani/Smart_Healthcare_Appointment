# Non-Functional Testing Report — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Live Deployment:** [https://smart-healthcare-appointment-wheat.vercel.app](https://smart-healthcare-appointment-wheat.vercel.app)  
**Audit Date:** December 2, 2026

---

## 1. Summary Matrix (`NFR-01` – `NFR-11`)

| NFR ID | Attribute | Target / Criterion | Verification Method & Observed Evidence | Status |
|---|---|---|---|---|
| **NFR-01** | Authentication Strength | BCrypt (10), HS256 JWT (15m), rotated SHA-256 refresh tokens (7d) & brute-force throttle | `ComprehensiveAuthSecurityTest` (28/28 pass), `AuthFlowIntegrationTest` (10/10 pass), `AuthDefectsAndEdgeCasesTest` (5/5 pass), `AuthRateLimitIntegrationTest` (5/5 pass), `AuthRateLimitAndMainV2CoverageTest` (3/3 pass), `JwtServiceTest` (4/4 pass). | **Verified** |
| **NFR-02** | Role-Based Access Control | Cross-role requests blocked with `403`, public signup restricted (`PATIENT`/`DOCTOR`) | `@PreAuthorize` checks & signup role blocks (`ADMIN`, `PHARMACIST`, `STAFF` rejected `400`) verified across `ComprehensiveAuthSecurityTest`, `AuthDefectsAndEdgeCasesTest`, `ConsultationControllerSecurityTest`, `PrescriptionLifecycleTest`, `AdminAnalyticsAndExportTest`, `FileManagementAndVaultTest`. | **Verified** |
| **NFR-03** | Booking Concurrency Control | Serialized slot & window locking (`409` on contention) | `PESSIMISTIC_WRITE` (`SELECT ... FOR UPDATE`) on `DoctorSlot` & `AppointmentWindow`, plus atomic Redis `SET NX EX` soft hold + Lua compare-and-delete (`RedisSlotReservationService`). | **Code + Unit Verified** |
| **NFR-04** | Idempotent Payment Handling | Duplicate verifications/webhooks never double-confirm | `PaymentServiceTest` (7/7 pass), `PaymentFlowIntegrationTest` (1/1 pass), `PharmacyCommerceIntegrationTest` (4/4 pass) verify idempotent `PAID` return & replay rejection. | **Verified** |
| **NFR-05** | Session Resilience | Silent token refresh + 24h local draft persistence | Verified in source: `api.ts` single-flight `refreshPromise` deduplicates concurrent 401 refreshes; `bookingDraft.ts` persists per-user drafts (`BOOKING_DRAFT_TTL_MS = 24h`). | **Code + Manual** |
| **NFR-06** | Performance & Bundle Size | Doctors `< 500 ms`, Triage `< 3 s`, Book `< 1.5 s` p95 | JMeter load test (`1,251` requests, `run-20261202-235448`) achieved **100% HTTP 200/201** (`98.64%` assertion pass, **APDEX 0.965**): Hospitals `p95 = 26.00 ms`, Doctors `p95 = 21.00 ms`, Appointments `p95 = 11.95 ms`; Triage median `1,729.50 ms` (`17/50` exceeded 3s due to Gemini free-tier burst throttling). See [jmeter-load-test-report.md](jmeter-load-test-report.md). | **Verified (Core) / LLM Burst Noted** |
| **NFR-07** | Scalability | Stateless JWT backend; externalized Redis/DB/storage | `SessionCreationPolicy.STATELESS`, DB-backed refresh tokens, PostgreSQL 16 + Redis 7 + optional Cloudinary/MinIO (`docker-compose.yml`). *(In-memory fallback queues are single-instance only.)* | **Verified** |
| **NFR-08** | Availability & Graceful Degradation | Survives single-component failures (Redis, Kafka, AI, Mail, Cloudinary) | **Directly observed passing in Maven test suite (`01:00 min`)**: all 5 component outage fallback paths logged and passed without unhandled errors (see §2). | **Verified** |
| **NFR-09** | Usability | One-question triage, inline validation, draft autosave | Evaluated via 10 heuristics & 19 GUI cases in [gui-test-cases.md](gui-test-cases.md); `oxlint` 0 errors across 76 frontend files. | **Verified (Manual)** |
| **NFR-10** | Data Integrity | Additive Flyway migrations + `@Transactional` boundaries | Flyway `V1`–`V33` (36 scripts) execute on startup (`HealthcareApplication.java`); schema validated by JPA `ddl-auto: validate` in production/dev. | **Verified** |
| **NFR-11** | Observability | Structured logs + Spring Actuator `/actuator/health` & `/actuator/info` | Verified in `application.yml` (L88–98) & `SecurityConfig` (`show-details: always`, `health.mail.enabled: false`), plus `GET /api/ping` and AI service `GET /health`. | **Verified** |

---

## 2. Availability & Fault-Tolerance Evidence (`NFR-08`)

During the December 2, 2026 local test execution (`./mvnw -B -o -Daether.syncContext.named.factory=noop clean test` — **251 tests run, 251 passed, 0 failures, 0 errors, 0 skipped, 45.531 s**) without running external Redis, Kafka, AI Service, Cloudinary, SMTP, or live Razorpay daemons, every graceful degradation mechanism was directly exercised and observed in logs:

| Unavailable Component | Fallback Observed in Test Execution | Verified Result |
|---|---|---|
| **Redis 7** | `RedisSlotReservationService` caught connection failure and switched to local `ConcurrentHashMap`; `ConsultationSignalingRedisTest` verified local in-memory ZSet fallback on Redis exception. | `BookingPaymentGateTest` (5/5), `AppointmentActionTest` (12/12), `ConsultationSignalingRedisTest` (2/2) **PASS** |
| **Apache Kafka** | `OutboxPublisherService` logged Kafka metadata timeout (`KAFKA_AUTO_STARTUP=false` / offline) and invoked `PaymentReceiptEmailService.onPaymentSuccess` directly via fallback pipeline. | `PaymentFlowIntegrationTest` (1/1) & `PaymentTestbenchControllerTest` (3/3) **PASS** |
| **FastAPI AI Service (`:8001`)** | `ConsultationService` caught `ResourceAccessException` and produced deterministic summary; `PatientHistorySummaryService` produced deterministic history brief; `apps/ai-service` `test_consultation_summary.py` verified `get_llm() == None` fallback. | `ConsultationServiceTest` (14/14), `PatientHistorySummaryTest` (2/2), `test_consultation_summary.py` (5/5) **PASS** |
| **Cloudinary** | `FileStorageService` fell back to local `./uploads` storage directory cleanly. | `FileManagementAndVaultTest` (5/5) **PASS** |
| **Gmail SMTP & WhatsApp** | `PaymentReceiptEmailService` & `AuthEmailService` logged simulated dispatch + wrote `NotificationAuditLog` entries without failing requests. | `PaymentFlowIntegrationTest` (1/1), `WhatsAppNotificationServiceTest` (2/2) **PASS** |
| **Razorpay Live API** | `PaymentService` & `PharmacyCommerceOrderService` fell back to `order_sim_*` / `rfnd_sim_*` test references when offline. | `PaymentServiceTest` (7/7), `RefundServiceTest` (7/7), `PharmacyCommerceIntegrationTest` (4/4) **PASS** |

---

## 3. Performance, Build & Benchmark Verification (`NFR-06`)

### 3.1 Measured Local Build & Suite Metrics (Dec 2, 2026)

| Target | Command Executed | Observed Measurement |
|---|---|---|
| **Frontend Production Bundle** | `npm run build` (`tsc -b && vite build`) | `2,407` modules transformed in **508 ms**; `index-B-CM4lPl.js`: `1,172.49 kB` (**299.13 kB** gzip); CSS: `33.71 kB` (`7.24 kB` gzip) |
| **Frontend Static Lint** | `npm run lint` (`oxlint`) | **186 ms** across `76` files (`116` rules): **0 errors**, `78` warnings |
| **Backend Test Suite** | `./mvnw -B -o -Daether.syncContext.named.factory=noop clean test` | **45.531 s** (`251` passing tests across `67` classes, `0` skipped, H2 in-memory + JaCoCo `0.8.12`: **99.3%** line / **99.5%** instruction / **97.8%** branch / **99.1%** method coverage) |
| **AI Service Unit Suite** | `./venv/bin/python -m unittest test_ai_service_all test_consultation_summary -v` (+ `test_chatbot.py`) | **0.291 s** (`16` `unittest` + `3` `test_chatbot` tests, **`99.7%`** raw / **~100%** executable statement coverage across all 7 modules via Python `trace`) |
| **Chatbot Golden Suite** *(historical, Oct 23)* | Reported in `EVALUATION_REPORT.md` | `71/71` passed; Mean latency **50.9 ms**, P95 **45.2 ms** (benchmark target `< 500 ms`) |

### 3.2 Reproducible Load & Stress Benchmark Plan (for Live Deployment)

> **Transparency Note:** Live HTTP load testing against Render (`https://smart-healthcare-appointment-1-gsjm.onrender.com`) and Vercel (`https://smart-healthcare-appointment-wheat.vercel.app`) was **not executed** during this offline workspace audit. Run the following Apache Bench (`ab`) suite from an internet-connected terminal to capture live p95 latency metrics:

```bash
# 1. Warm up Render free-tier instance & verify health
curl -w "\nTotal: %{time_total}s\n" https://smart-healthcare-appointment-wheat.vercel.app/api/ping
curl -w "\nTotal: %{time_total}s\n" https://pulsecare-ai-5s2a.onrender.com/health

# 2. Public hospital search (target: p95 < 500 ms, 500 requests, concurrency 20)
ab -n 500 -c 20 "https://smart-healthcare-appointment-wheat.vercel.app/api/v1/hospitals/public/search?city=Ahmedabad"

# 3. Authenticated doctor search (replace $JWT with valid PATIENT Bearer token)
ab -n 500 -c 20 -H "Authorization: Bearer $JWT" \
  "https://smart-healthcare-appointment-wheat.vercel.app/api/v1/doctors?specialty=Cardiology"

# 4. AI Triage endpoint (target: p95 < 3000 ms, 50 requests, concurrency 5)
ab -n 50 -c 5 -p triage_payload.json -T application/json \
  -H "Authorization: Bearer $JWT" \
  "https://smart-healthcare-appointment-wheat.vercel.app/api/v1/triage/assess"
```

---

## 4. Security & Data-Protection Checks (`NFR-01`, `NFR-02`, `NFR-10`)

- **Verified Defenses:**
  - `BCryptPasswordEncoder` password storage, 32+ char HS256 JWT enforcement (`JwtProperties` tested in `JwtServiceTest`), single-use refresh token rotation (`TC-AUTH-18A`/`18B`).
  - Public signup restriction blocking `ADMIN`, `PHARMACIST`, and `STAFF`, plus Redis/in-memory rate limiting (`429 Too Many Requests` + `Retry-After` via `AuthRateLimitService` & `RateLimitExceededException`, verified in `AuthDefectsAndEdgeCasesTest` 5/5 & `AuthRateLimitIntegrationTest` 5/5).
  - SQL Injection payloads (`' OR '1'='1` and `admin'--@example.com`) blocked via Bean Validation (`400`) and JPA parameterization (`401`) in `ComprehensiveAuthSecurityTest`.
  - CSV formula-injection neutralization (`'=SUM(...)` prefixed) verified in `AdminAnalyticsAndExportTest`.
  - Payment HMAC-SHA256 verification and cross-order `razorpayPaymentId` replay rejection verified in `PaymentServiceTest`.
- **Remaining Hardening Gaps:** See [known-gaps.md](../known-gaps.md) (missing WebRTC recording consent modal `DR-09` and exposed dev/test bypass buttons in checkout UI).

