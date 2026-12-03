# JMeter Load Test Results — PulseCare

**Run date:** YYYY-MM-DD
**Target:** _(local `http://localhost:8080` / Render `https://...onrender.com`)_
**JMeter version:** 5.6.3
**Tester:** _(your name, roll number)_

---

## 1. Test Configuration

| Thread Group | Virtual Users | Loops | Total Requests | Ramp-up |
|---|---:|---:|---:|---:|
| TG1 — Hospital search (public, no auth) | 20 | 25 | 500 | 10 s |
| TG2 — Doctor search (authenticated) | 20 | 25 | 500 | 10 s |
| TG3 — Triage assess (AI-backed) | 5 | 10 | 50 | 5 s |
| TG4 — My appointments | 10 | 20 | 200 | 5 s |

---

## 2. Results vs NFR-06 Targets

_Fill the "Observed" and "Verdict" columns from `report\index.html` → "Statistics" tab._

| Endpoint | NFR-06 Target (p95) | Observed p95 | Throughput (req/s) | Error % | Verdict |
|---|---:|---:|---:|---:|:---:|
| `GET /api/v1/hospitals/public/search` | — | — ms | — | — % | — |
| `GET /api/v1/doctors?specialty=Cardiology` | **< 500 ms** | — ms | — | — % | PASS / FAIL |
| `POST /api/v1/triage/assess` | **< 3000 ms** | — ms | — | — % | PASS / FAIL |
| `GET /api/v1/appointments/me` | **< 1500 ms** | — ms | — | — % | PASS / FAIL |

---

## 3. Aggregate Summary

_From the Summary Report / APDEX section of the HTML dashboard._

| Metric | Value |
|---|---|
| Total samples | — |
| Avg response time | — ms |
| Min / Max | — / — ms |
| 90th / 95th / 99th percentile | — / — / — ms |
| Throughput | — req/s |
| Error rate | — % |
| APDEX (overall) | — |

---

## 4. Observations

- _E.g. "TG3 shows high variance (p95 ~ 2.4 s, p99 ~ 4.8 s) due to AI service cold start on first batch."_
- _E.g. "TG2 saturates at ~85 req/s on Render free tier."_
- _E.g. "No 5xx errors across 1250 requests — graceful fallback kept the endpoints up when Redis was down."_

---

## 5. Artefacts

- Raw JTL log: `results/run-<timestamp>/results.jtl`
- HTML dashboard: `results/run-<timestamp>/report/index.html`
- JMeter plan: `pulsecare-load-test.jmx`
