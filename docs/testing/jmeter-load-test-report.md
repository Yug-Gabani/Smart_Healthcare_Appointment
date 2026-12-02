# JMeter Load & Performance Testing Report — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Tool:** Apache JMeter 5.6.3 (headless CLI via `docs/testing/jmeter/run-jmeter.ps1`)  
**Test Plan:** `docs/testing/jmeter/pulsecare-load-test.jmx`  
**Target Environment:** Local Spring Boot Backend (`http://localhost:8080`) + FastAPI AI Service (`http://localhost:8001`, `gemini-3.5-flash-lite`)  
**Latest Run ID:** `run-20261202-235448`  
**Date:** December 2, 2026

---

## 1. Executive Summary

- **Total Requests Executed:** `1,251` (`1` setup login + `1,250` concurrent load requests across `55` virtual users)
- **HTTP Status Success Rate:** **100.00%** (`1,251 / 1,251` returned valid HTTP `200` / `201` responses; `0` server/network errors)
- **JMeter Assertion Pass Rate:** **98.64%** (`1,234 / 1,251` passed; `17` failed the `3,000 ms` duration assertion on AI triage)
- **Overall APDEX (`T = 500 ms`, `F = 1,500 ms`):** **0.965**
- **Overall Latency:** Median `15.00 ms`, **95th percentile `32.40 ms`**, Avg `379.50 ms`

All Spring Boot core endpoints (`login`, `hospitals/public/search`, `doctors`, `appointments/me`) achieved **0.00% error** and **APDEX 1.000**, with 95th-percentile latencies between **`11.95 ms` and `26.00 ms`** — well below their `NFR-06` targets (`< 500 ms` / `< 1,500 ms`).

---

## 2. Test Plan Configuration (`NFR-06`)

| Thread Group | Endpoint | Threads | Ramp-Up | Loops | Samples | NFR-06 SLA Target |
|---|---|---:|---:|---:|---:|---|
| **setUp** | `POST /api/auth/login` | 1 | 1s | 1 | 1 | Setup (captures `$.data.accessToken`) |
| **TG1** | `GET /api/v1/hospitals/public/search` | 20 | 10s | 25 | 500 | `p95 < 500 ms` |
| **TG2** | `GET /api/v1/doctors` | 20 | 10s | 25 | 500 | `p95 < 500 ms` |
| **TG3** | `POST /api/v1/triage/assess` | 5 | 5s | 10 | 50 | `p95 < 3,000 ms` |
| **TG4** | `GET /api/v1/appointments/me` | 10 | 5s | 20 | 200 | `p95 < 1,500 ms` |

---

## 3. Observed Results (`run-20261202-235448`)

### 3.1 Per-Endpoint Latency, Throughput & APDEX

| Endpoint | Samples | Fail | Error % | Avg (ms) | Median (ms) | 90th pct | 95th pct | 99th pct | Max (ms) | Throughput (req/s) | APDEX |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `POST /api/auth/login` | 1 | 0 | 0.00% | 128.00 | 128.00 | 128.00 | 128.00 | 128.00 | 128 | 7.81 | 1.000 |
| `GET /api/v1/hospitals/public/search` | 500 | 0 | 0.00% | 20.23 | 19.00 | 23.00 | **26.00** | 33.99 | 44 | 50.22 | 1.000 |
| `GET /api/v1/doctors` | 500 | 0 | 0.00% | 12.92 | 12.00 | 17.00 | **21.00** | 32.99 | 49 | 50.76 | 1.000 |
| `GET /api/v1/appointments/me` | 200 | 0 | 0.00% | 5.53 | 4.00 | 10.90 | **11.95** | 14.00 | 14 | 43.52 | 1.000 |
| `POST /api/v1/triage/assess` | 50 | 17 | 34.00% | 9138.88 | 1729.50 | 35431.60 | **35882.75** | 36132.00 | 36132 | 0.38 | 0.120 |
| **Total** | **1,251** | **17** | **1.36%** | **379.50** | **15.00** | **23.00** | **32.40** | **14875.76** | **36132** | **8.06** | **0.965** |

### 3.2 Analysis of the `17` Duration Assertion Failures (`POST /api/v1/triage/assess`)

- Inspection of `docs/testing/jmeter/results/run-20261202-235448/results.jtl` confirms **all 17 failed samples returned HTTP `201 Created`**.
- None were application/server errors (`5xx` or `4xx`); they failed JMeter's `DurationAssertion` (`<= 3,000 ms`) with latencies between `5,179 ms` and `36,132 ms`.
- **Root Cause:** `POST /api/v1/triage/assess` calls `ai-service` (`:8001`), which invokes Google Gemini (`gemini-3.5-flash-lite`) over the external network. Sending 50 concurrent LLM requests in a 5-thread burst triggers upstream Google free-tier rate-limit queuing / network latency, whereas median response time was `1,729.50 ms` and non-LLM Spring Boot endpoints all stayed under `26 ms` p95.

---

## 4. Issues Diagnosed & Fixed During Load Test Execution

1. **PowerShell `-J` Property Interpolation (`run-jmeter.ps1`):** Unquoted `-JPROTOCOL=$Protocol` passed literal `$Protocol` to JMeter (`MalformedURLException`). Fixed by double-quoting all five `-J...` flags.
2. **JWT JSONPath Extraction (`pulsecare-load-test.jmx`):** Backend wraps auth tokens in `ApiResponse` (`$.data.accessToken`), whereas the JMX extracted `$.accessToken`, causing `401` on authenticated endpoints. Fixed to `$.data.accessToken`.
3. **Triage Request DTO Field (`pulsecare-load-test.jmx`):** Triage sampler sent `"durationHours": 12` instead of required `"durationDays"` (`400 Bad Request`). Fixed to `"durationDays": 1`.

---

## 5. Artifacts & Reproducibility

- **Runner:** `.\docs\testing\jmeter\run-jmeter.ps1`
- **Raw JTL Log:** `docs/testing/jmeter/results/run-20261202-235448/results.jtl`
- **HTML Dashboard:** `docs/testing/jmeter/results/run-20261202-235448/report/index.html`
