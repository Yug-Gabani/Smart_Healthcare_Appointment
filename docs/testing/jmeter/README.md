# JMeter Load & Performance Tests — PulseCare

Verifies **NFR-06 (Performance)**, **NFR-03 (Concurrency)** and **NFR-07 (Scalability)** from
[`../../requirements.md`](../../requirements.md) with reproducible load scenarios.

---

## 1. Install Apache JMeter (one-time)

JMeter is a Java desktop app. You already have Java 21 (from the Spring Boot backend), so you only need the JMeter binary.

1. Download Apache JMeter **5.6.3** binary from <https://jmeter.apache.org/download_jmeter.cgi>
   (pick `apache-jmeter-5.6.3.zip` under **Binaries**).
2. Extract it to `C:\apache-jmeter-5.6.3`.
3. Set an environment variable so the runner can find it:
   ```powershell
   [Environment]::SetEnvironmentVariable("JMETER_HOME", "C:\apache-jmeter-5.6.3", "User")
   ```
   Open a **new** PowerShell window after this.
4. Verify:
   ```powershell
   & "$env:JMETER_HOME\bin\jmeter.bat" --version
   ```

---

## 2. Prepare the system under test

Pick one target. Local gives you clean numbers; Render shows real-world latency including network + cold start.

### Option A — Local (recommended for the submission numbers)

```powershell
# Terminal 1 — DB and Redis
docker compose up -d db redis

# Terminal 2 — backend
cd apps\backend
.\mvnw spring-boot:run

# Terminal 3 — AI service (only needed for the Triage thread group)
cd apps\ai-service
python -m uvicorn main:app --port 8001
```

Wait until the backend logs `Tomcat started on port(s): 8080`.

### Option B — Render (demo environment)

Nothing to start; just use the Render URLs.

---

## 3. Seed a test patient account

The test plan logs in once as a patient to get a JWT for the authenticated endpoints.
Register the test user before the first run:

```powershell
$body = @{
  firstName = "Load"
  lastName  = "Tester"
  email     = "loadtest.patient@example.com"
  password  = "LoadTest@123"
  role      = "PATIENT"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8080/api/auth/register" `
  -ContentType "application/json" -Body $body
```

(If running against Render, swap the URL.)
If the user already exists you'll get `409 Conflict` — that is fine.

---

## 4. Run the test (headless + HTML report)

```powershell
cd docs\testing\jmeter
.\run-jmeter.ps1
```

Against Render:
```powershell
.\run-jmeter.ps1 -BaseUrl "https://smart-healthcare-appointment-1-gsjm.onrender.com"
```

The runner:

1. Warms up the target with `GET /api/ping` (helps with Render free-tier cold start).
2. Runs JMeter in non-GUI mode.
3. Writes raw results to `results\run-<timestamp>\results.jtl`.
4. Generates the HTML dashboard at `results\run-<timestamp>\report\index.html` and opens it.

Total runtime: ~1–2 min locally, ~3–5 min against Render.

---

## 5. Run from the JMeter GUI (optional, for debugging)

The GUI is handy for inspecting failing samples and tweaking thread counts, but **don't use it to collect the official numbers** (GUI overhead inflates response times).

```powershell
& "$env:JMETER_HOME\bin\jmeter.bat" -t "docs\testing\jmeter\pulsecare-load-test.jmx"
```

Then: **Run → Start**.

---

## 6. What's being tested

| Thread Group | Users | Loops | Endpoint | NFR | Target (p95) |
|---|---:|---:|---|---|---:|
| **setUp** | 1 | 1 | `POST /api/auth/login` (captures JWT) | NFR-01 | — |
| **TG1** | 20 | 25 | `GET /api/v1/hospitals/public/search?city=Ahmedabad` | NFR-06 | < 500 ms |
| **TG2** | 20 | 25 | `GET /api/v1/doctors?specialty=Cardiology` (auth) | NFR-06 | < 500 ms |
| **TG3** | 5 | 10 | `POST /api/v1/triage/assess` (auth) | NFR-06 | < 3000 ms |
| **TG4** | 10 | 20 | `GET /api/v1/appointments/me` (auth) | NFR-06 | < 1500 ms |

Each sampler has a **Duration Assertion** at the NFR-06 target — samples that exceed it are flagged in the dashboard.

Thread groups run **serially** (`TestPlan.serialize_threadgroups = true`) so the metrics for each endpoint are isolated.

---

## 7. Reading the HTML dashboard

Open `report\index.html`. Key tabs:

| Tab | What to look at |
|---|---|
| **APDEX** | Overall health score per request label (1.0 = perfect). |
| **Statistics** | Table with min / avg / median / 90p / 95p / 99p / max / throughput / error %. **Paste the 95p column into `results-template.md`.** |
| **Errors** | Any non-2xx responses, and which assertion failed. |
| **Response Time Over Time** | Spot warm-up / cold-start spikes. |
| **Active Threads Over Time** | Confirm the thread ramp matched the plan. |

---

## 8. Fill in `results-template.md`

Copy `results-template.md` to `results\run-<timestamp>\report.md`, then paste in the numbers from the Statistics tab. Reference that file from `../nfr-test-report.md` under NFR-06.

---

## 9. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `JVM_ARGS: command not found` | Running `.sh` on Windows | Use `jmeter.bat`, not `jmeter`. |
| All TG2/TG3/TG4 samples return `401` | Login failed / JWT not captured | Verify the test user exists (§3). Check the setUp thread group's Response Tree in GUI mode. |
| All samples return `429` on Render | Hit rate limits | Lower `-JTHREADS` or run fewer loops. |
| HTML report is empty | JMX syntax error, no samples recorded | Open `results.jtl` — if size = 0 bytes, re-run in GUI once to see the error. |
| Render samples average > 5 s | Free-tier cold start | Run the warm-up curl first, then rerun. Or report two numbers: cold start + steady state. |
| `Address already in use` port 8080 | Backend already running | Kill the other instance or change port via `-Dserver.port=8081` and `-JBASE_URL`. |

---

## 10. Files in this folder

| File | Purpose |
|---|---|
| `pulsecare-load-test.jmx` | The JMeter test plan (4 thread groups + setUp). |
| `run-jmeter.ps1` | Headless runner that invokes JMeter and builds the HTML report. |
| `triage-payload.json` | Reference triage body (JMX embeds the same payload inline). |
| `results-template.md` | Markdown table to paste real numbers into for the final report. |
| `results/` | Timestamped output folder per run (git-ignored). |
