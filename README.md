<div align="center">

<img src="apps/frontend/public/favicon.svg" alt="PulseCare Logo" width="72" height="72" />

# 🩺 PulseCare — Smart Healthcare Appointment, Triage & Telehealth Platform

**Group 6 · IT314 Software Engineering**

[![React](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-6-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Vite](https://img.shields.io/badge/Vite-8-646CFF?style=for-the-badge&logo=vite&logoColor=white)](https://vite.dev/)
[![Spring Boot](https://img.shields.io/badge/Spring_Boot-3.3.5-6DB33F?style=for-the-badge&logo=springboot&logoColor=white)](https://spring.io/projects/spring-boot)
[![Java](https://img.shields.io/badge/Java-21-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)](https://openjdk.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Python_3.11-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Redis](https://img.shields.io/badge/Redis-7-DC382D?style=for-the-badge&logo=redis&logoColor=white)](https://redis.io/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)

A full-stack digital healthcare platform where patients discover verified doctors, complete AI-assisted symptom triage, book capacity-managed appointment windows, join live waiting queues, attend WebRTC video consultations, manage a dedicated medical records vault, download PDF prescriptions, and order medicines from an integrated pharmacy.

[Architecture](#-architecture) · [Core Features](#-core-capabilities--engineering-design) · [Tech Stack](#-tech-stack) · [Quick Start](#-quick-start) · [API Overview](#-api-surface) · [Testing & CI](#-testing--ci-verification)

</div>

> ⚠️ **Disclaimer:** Academic / portfolio software engineering project. AI triage and consultation summaries are **advisory only**—clinicians review and own all medical decisions. Not a certified medical service.

---

## ✨ Core Capabilities & Engineering Design

### 🔐 1. Authentication, RBAC & Multi-Path Password Recovery
- **Role-Based Portals:** `PATIENT`, `DOCTOR` (admin verification workflow), `PHARMACIST`, and `ADMIN` enforced via Spring Security 6 method/route guards (`@PreAuthorize`) and React `ProtectedRoute`.
- **Token Security:** Stateless JWT access tokens paired with rotating refresh tokens (`RefreshTokenRepository`) and full session revocation on logout or password reset.
- **Password Reset (3 Supported Flows):**
  - **Email OTP (Verified):** Sends a 6-digit OTP (`POST /api/auth/password-reset/otp-request`), validates via `/verify-otp`, and resets via `/confirm-otp`. OTPs are bound to the user (`SHA-256(userId + ":" + otp)`) in `password_reset_tokens`.
  - **Email Reset Link:** Traditional single-use token link (`/auth/reset-password?token=...`).
  - **Instant Reset:** Configurable direct reset endpoint (`/api/auth/password-reset/instant`, controlled by `INSTANT_PASSWORD_RESET_ENABLED`).
- **Strong Password Policy:** Enforced identically on backend DTOs and frontend `PasswordStrengthMeter` (8+ chars, uppercase, lowercase, digit, special character).

### 🗓️ 2. Appointment Windows, Capacity Locking & Live Waiting Queue
- **Concurrency-Safe Window Booking:** Appointments book into configurable 1-hour `appointment_windows` (default capacity `6`, protected by pessimistic DB locks `FOR UPDATE` alongside Redis soft-holds with local fallback). Cancellations atomically release window capacity.
- **Scheduled vs. Live Queue Separation:** Future bookings remain in `SCHEDULED` and do **not** clutter the doctor's live queue. Check-in opens automatically 15 minutes before the window (`CHECK_IN_OPEN`), allowing patients to check into the `WAITING` queue.
- **Atomic Doctor Claim & Release:** Doctors claim waiting patients (`DOCTOR_READY` / `CLAIMED`) with pessimistic locking, return them to queue (`release`), or mark consultations `COMPLETED` / `NO_SHOW` (automatically removing them from the live waiting queue). All transitions are recorded in `queue_audit_events`.
- **Earlier Consultation Invitations:** Doctors can invite scheduled future-window patients earlier (`POST /api/v1/early-invitations`). Accepting moves the patient into `WAITING` while preserving their original booking window on decline or expiry.

### 🗂️ 3. Dedicated Medical Records & Lab Reports Vault
- **Patient Vault (`/patient/records`):** Independent document uploads categorized by `BLOOD_REPORT`, `MRI`, `XRAY`, `PRESCRIPTION`, and `OTHER`, with in-browser PDF/image preview (`MedicalDocumentPreviewModal`).
- **Doctor Access:** Clinicians inspect a patient's historical vault records directly from the `DoctorDashboard` queue drawer (`GET /api/v1/files/patient/{patientId}`), backed by ownership/relationship authorization.
- **Storage Fallback:** Uses Cloudinary when configured, automatically falling back to local disk (`apps/backend/uploads/`) in local/dev environments.

### 🔔 4. In-App, Browser & Email Notifications
- **Persistent Notification Feed:** `user_notifications` table + REST endpoints (`GET /api/v1/notifications`, `PATCH /{id}/read`, `PATCH /read-all`) with unread count badge, slide-over `NotificationDrawer`, clickable in-app toast popups, and audio chime.
- **Browser Native Notifications:** Discreet opt-in prompt (`NotificationOptInPrompt`) triggering OS-level alerts via the browser `Notification` API for backgrounded tabs and urgent call/early-invitation events.
- **Email Delivery (`tempCreds` Graceful Fallback):** `AuthEmailService`, `QueueEmailService`, and `PaymentReceiptEmailService` use `JavaMailSender` (Gmail SMTP when `MAIL_USERNAME` / `MAIL_PASSWORD` are set) and cleanly log links/OTPs/alerts to the server terminal when unconfigured.

### 📹 5. Live WebRTC Video Consultations & AI Triage/Summaries
- **Peer-to-Peer Video & Audio:** Built on `RTCPeerConnection` with Google STUN, backend signaling (`ConsultationService`), screen sharing, in-call chat, Web Speech API live captions, and an automatic animated canvas/audio fallback when no camera/mic is attached.
- **FastAPI + LangGraph AI Service (`apps/ai-service`):** Pre-visit symptom triage (`EMERGENCY`, `URGENT`, `ROUTINE` + deterministic red-flag rules), advisory queue insights, and post-call structured clinical summaries (automatically falls back to deterministic logic if no `GOOGLE_API_KEY` or `OPENROUTER_API_KEY` is provided).

### 💊 6. E-Prescriptions, Pharmacy & Payments
- **Signed E-Prescriptions & PDFs:** Doctors author itemized prescriptions (`PrescriptionEditor`); OpenPDF generates downloadable prescription and receipt PDFs.
- **Pharmacy Module:** Medicine catalog, user-scoped shopping cart, prescription-linked orders, and pharmacist dispatch tracking.
- **Payments & Outbox:** Razorpay order verification (with test-mode fallback when keys are absent), cancellation refunds, and `OutboxEvent` persistence.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    U["🌐 React 19 + Vite Frontend<br/>:5173"] -->|REST / JWT / WebRTC Signaling| B["☕ Spring Boot 3.3.5 Backend<br/>:8080"]
    B -->|JPA / Flyway V1..V32| DB[("🐘 PostgreSQL 16<br/>:5432")]
    B -->|Slot Holds & Signaling| R[("⚡ Redis 7<br/>:6379")]
    B -->|Triage / Queue Advice / Summaries| AI["🤖 FastAPI + LangGraph AI<br/>:8001"]
    B -.->|Optional S3 Receipts| S3[("🪣 MinIO / Silo S3<br/>:9000")]
    B -.->|Optional| EXT["☁️ SMTP · Razorpay · Cloudinary"]
    AI -.->|Optional LLM| LLM["✨ Gemini / OpenRouter"]
```

> **Resilient Local-First Design:** Redis, SMTP, Cloudinary, Razorpay, S3, and external LLM APIs all include automatic local/deterministic fallbacks so every core workflow runs out-of-the-box without paid credentials.

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 19, TypeScript 6, Vite 8, React Router 7, Framer Motion 14, GSAP, Lucide Icons, `oxlint` |
| **Backend** | Java 21, Spring Boot 3.3.5, Spring Security 6 (JJWT), Spring Data JPA, Flyway, OpenPDF, Springdoc OpenAPI |
| **AI Service** | Python 3.11, FastAPI, LangChain, LangGraph (Google Gemini / OpenRouter + deterministic fallback) |
| **Data & Storage** | PostgreSQL 16, Redis 7, H2 (in-memory for test suite), MinIO/S3 (optional profile), Cloudinary / local disk |
| **DevOps & CI** | Docker & Docker Compose, GitHub Actions (`.github/workflows/ci.yml`: Maven, Vite/TS, Python syntax checks) |

---

## 📁 Repository Layout

```text
Smart_Healthcare_Appointment/
├── .github/workflows/
│   └── ci.yml                 # CI pipeline (Backend JDK 21, Frontend Vite/TS, AI Python 3.11)
├── apps/
│   ├── backend/               # Spring Boot REST API (auth, clinic, notification, pharmacy, payment, Flyway V1–V32)
│   ├── frontend/              # React + TypeScript + Vite SPA
│   └── ai-service/            # FastAPI + LangGraph microservice (triage, queue advisor, summaries)
├── docker/
│   └── docker-compose.yml # PostgreSQL, Redis, MinIO (optional), Backend, AI Service, Frontend
├── scripts/               # Helper scripts (config sync)
├── tests/                 # API collections and QA security/test reports
├── run-all.sh             # One-command launcher for macOS/Linux
├── stop-all.sh            # Graceful shutdown script for macOS/Linux
├── start-all.ps1          # One-command launcher for Windows PowerShell
└── stop-all.ps1           # Shutdown script for Windows PowerShell
```

---

## 🔌 API Surface

Interactive Swagger / OpenAPI docs are available at `http://localhost:8080/swagger-ui.html` when the backend is running.

| Domain | Base Path | Key Endpoints |
| :--- | :--- | :--- |
| **Auth & Recovery** | `/api/auth` | `/register`, `/login`, `/refresh`, `/logout`, `/me`, `/password-reset/{request,confirm,otp-request,verify-otp,confirm-otp,instant}` |
| **Appointments & Queue** | `/api/v1/appointments` | `POST /`, `GET /me`, `GET /queue`, `GET /queue/active-waiting-room`, `POST /{id}/check-in`, `POST /{id}/claim`, `POST /{id}/release`, `PATCH /{id}` |
| **Early Invitations** | `/api/v1/early-invitations` | `POST /`, `GET /`, `POST /{id}/accept`, `POST /{id}/decline` |
| **Consultations** | `/api/v1/consultations` | `POST /{id}/start`, `GET /{id}/session`, `POST /{id}/signal`, `GET /{id}/signals`, `POST /{id}/end` |
| **Medical Vault & Files** | `/api/v1/files` | `POST /upload`, `GET /mine`, `GET /patient/{patientId}`, `GET /{id}/download`, `DELETE /{id}` |
| **Notifications** | `/api/v1/notifications` | `GET /`, `PATCH /{id}/read`, `PATCH /read-all` |
| **Pharmacy & Payments** | `/api/v1/pharmacy`, `/api/v1/payments` | Catalog, cart, orders, Razorpay order creation/verification & refunds |

---

## ⚙️ Environment & Configuration

All services work with safe defaults out-of-the-box. Useful overrides in `application.yml` / `.env`:

| Variable | Default | Purpose |
| :--- | :--- | :--- |
| `DB_URL` / `DB_USER` / `DB_PASS` | `localhost:5432/healthcare` | PostgreSQL connection |
| `REDIS_HOST` / `REDIS_PORT` | `localhost` / `6379` | Redis slot holds & signaling (falls back locally if down) |
| `MAIL_USERNAME` / `MAIL_PASSWORD` | *(blank)* | Gmail SMTP credentials (`tempCreds` logs emails to console when blank) |
| `INSTANT_PASSWORD_RESET_ENABLED` | `true` | Enables/disables `/api/auth/password-reset/instant` |
| `APP_REQUIRE_PAID_ORDER` | `true` (`false` in `test`) | Enforces paid Razorpay order gate before appointment booking |
| `GOOGLE_API_KEY` / `OPENROUTER_API_KEY` | *(blank)* | Optional LLM key for `ai-service` (deterministic fallback when blank) |

---

## ⚡ Quick Start

### Prerequisites
- **Docker & Docker Compose**
- **JDK 21** (`java -version`)
- **Node.js 20+** & **npm** (`node -v`) *(required by Vite 8 / Rolldown)*
- **Python 3.11+** (`python3 --version`)

### Option A: One-Command Local Launch (Recommended)

**macOS / Linux:**
```bash
./run-all.sh
```
*(Stop with `./stop-all.sh` or `Ctrl+C`.)*

**Windows (PowerShell):**
```powershell
.\start-all.ps1
```

Once running:
- 🌐 **Frontend:** `http://localhost:5173`
- ⚙️ **Backend Swagger UI:** `http://localhost:8080/swagger-ui.html`
- 🤖 **AI Service Docs:** `http://localhost:8001/docs`

### Option B: Docker Compose Full Stack
```bash
docker compose -f docker/docker-compose.yml --profile full up -d --build
```

### Option C: Manual Service-by-Service Setup

1. **Database & Cache:**
   ```bash
   docker compose -f docker/docker-compose.yml up -d postgres redis
   ```
2. **AI Service (`:8001`):**
   ```bash
   cd apps/ai-service
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   uvicorn main:app --host 0.0.0.0 --port 8001 --reload
   ```
3. **Spring Boot Backend (`:8080`):**
   ```bash
   cd apps/backend
   ./mvnw spring-boot:run
   ```
4. **React Frontend (`:5173`):**
   ```bash
   cd apps/frontend
   npm install
   npm run dev
   ```

---

## 🔑 Seeded Demo Accounts

On startup, the backend seeds sample hospitals, doctors, and staff accounts:

| Role | Email | Password |
| :--- | :--- | :--- |
| 🛡️ **Admin** | `admin@pulsecare.local` | `admin#1234` |
| 💊 **Pharmacist** | `pharmacist@pulsecare.local` | `pharma#1234` |
| 🩺 **Doctor** | Any seeded doctor email (logged at startup) | `Password123!` |
| 🧑‍⚕️ **Patient** | Self-register via `/signup` | Must satisfy strong password rules |

---

## 🧪 Testing & CI Verification

The GitHub Actions workflow (`.github/workflows/ci.yml`) validates all three services on every push and PR:

### Backend (JUnit 5 + H2 In-Memory DB)
```bash
cd apps/backend
./mvnw test
```

### Frontend (TypeScript Check, Lint & Production Build)
```bash
cd apps/frontend
npx tsc -b
npm run lint
npm run build   # requires Node.js 20+
```

### AI Service (Syntax & Import Check)
```bash
cd apps/ai-service
python3 -m compileall -q .
python3 -c "import main; assert main.app is not None"
```

---

## 🤝 Engineering Conventions

- **Database Migrations:** Versioned strictly with Flyway (`V1`–`V32` under `apps/backend/src/main/resources/db/migration/`). Never reuse an existing version number.
- **Branches:** `feat/<area>-<desc>`, `fix/<area>-<desc>`
- **Commits:** Conventional Commits (e.g., `feat(auth): add Email OTP and Instant Reset flows`)
- **Pull Requests:** Ensure all CI checks (`Backend`, `Frontend`, `AI service`) pass before merging.
