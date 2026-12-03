# Mutation Testing Report — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Report Date:** December 3, 2026  
**Tooling:**
- **Backend (`apps/backend`):** PITest `1.17.3` + `pitest-junit5-plugin` `1.2.1` (`STRONGER` mutator group) + JaCoCo `0.8.12`
- **Frontend (`apps/frontend`):** StrykerJS `@stryker-mutator/core` `10.1.1` + `@stryker-mutator/typescript-checker`
- **AI Service (`apps/ai-service`):** `mutmut` `3.10.0` + `pytest` + `coverage.py`
- **Chatbot (`apps/chatbot`):** `mutmut` (`forkserver` isolation) + `pytest` + `coverage.py`  
**Related Reports:** [unit-test-report.md](unit-test-report.md) · [white-box-test-report.md](white-box-test-report.md) · [known-gaps.md](../known-gaps.md)

---

## 1. Executive Summary

| Subsystem | Mutation Tool | Mutants Evaluated | Killed / Detected | Survived | Mutation Score | Live Suite & Coverage (Verified Dec 3) |
|---|---|---:|---:|---:|---:|---|
| **Backend** (`apps/backend`) | PITest `1.17.3` (`STRONGER`) | **1,901** *(14 classes)* | **1,524** | 377 | **80%** (`80.17%`) | **283 / 283** pass · **100.00%** lines (`7,519/7,519`) & branches (`3,577/3,577`) |
| **Frontend** (`apps/frontend`) | StrykerJS `10.1.1` | **1,224** valid *(+366 CompileError)* | **1,027** *(1,019 Killed + 8 Timeout)* | 197 | **83.91%** *(64.59% incl. CompileError)* | **22 / 22** TS unit + **20 / 20** UI · **100.00%** TS lines (`1,905/1,905`) & branches (`481/481`) |
| **AI Service** (`apps/ai-service`) | `mutmut 3.10.0` | **3,015** *(6 modules, doc run)* | **2,789** | 226 | **92.50%** *(hardening run)* | **26 / 26** pass · **100.00%** stmts (`1,112/1,112`) & branches (`346/346`) |

| **Combined (Backend + Frontend)** | PITest + Stryker | **3,125** valid | **2,551** | 574 | **81.63%** | **617 / 617** live tests pass (`100.00%`) |
| **Combined (+ AI Service Doc)** | PITest + Stryker + `mutmut` | **6,140** | **5,340** | 800 | **86.97%** | **100.00%** line/stmt (`13,252/13,252`) & branch coverage |

---

## 2. What Mutation Testing Measures

Mutation testing introduces small syntactic faults ("mutants") into compiled bytecode or source ASTs — for example, replacing `>=` with `>`, negating conditionals, inverting boolean return values, voiding method calls, or mutating literals — and runs the test suite against each mutant:

- **Killed / Timeout:** At least one test fails (or times out on an infinite loop), proving the suite detects the fault.
- **Survived:** All tests pass despite the injected fault, indicating either an equivalent mutant, an unasserted side effect (such as logging/formatting), or a missing assertion.
- **CompileError (StrykerJS):** TypeScript type checking rejected the mutated code before test execution (excluded from valid mutation score).

---

## 3. Backend Mutation Testing — PITest `1.17.3` (`apps/backend`)

### 3.1 Scoped Configuration (`apps/backend/pom.xml`)

`org.pitest:pitest-maven:1.17.3` with `pitest-junit5-plugin:1.2.1` and the `STRONGER` mutator group (`threads=4`, `timeoutFactor=2.0`, `timeoutConstant=10000`) is configured in `apps/backend/pom.xml`:

```xml
<targetClasses>
    <param>com.group6.healthcare.auth.service.*</param>
    <param>com.group6.healthcare.clinic.service.TriageService</param>
    <param>com.group6.healthcare.clinic.service.AppointmentService</param>
    <param>com.group6.healthcare.clinic.service.PrescriptionService</param>
    <param>com.group6.healthcare.clinic.service.ConsultationService</param>
    <param>com.group6.healthcare.payment.service.PaymentService</param>
    <param>com.group6.healthcare.payment.service.RefundService</param>
    <param>com.group6.healthcare.payment.service.PdfReceiptGeneratorService</param>
</targetClasses>
```

### 3.2 Package & Per-Class Breakdown (`80%` Overall Score)

| Package / Class | Line Coverage (PIT) | Killed / Total | Mutation Score | Test Strength |
|---|---:|---:|---:|---:|
| **`com.group6.healthcare.auth.service` (7 classes)** | **99%** (`512/513`) | **271 / 334** | **81%** | **81%** |
| ↳ `CustomUserDetailsService` | `100%` (`6/6`) | `2 / 2` | **100%** | 100% |
| ↳ `AuthService` | `100%` (`92/92`) | `47 / 50` | **94%** | 94% |
| ↳ `AppUserPrincipal` | `100%` (`22/22`) | `10 / 11` | **91%** | 91% |
| ↳ `PasswordResetService` | `100%` (`187/187`) | `105 / 123` | **85%** | 85% |
| ↳ `AuthRateLimitService` | `99%` (`120/121`) | `72 / 96` | **75%** | 75% |
| ↳ `JwtService` | `100%` (`28/28`) | `5 / 7` | **71%** | 71% |
| ↳ `AuthEmailService` | `100%` (`57/57`) | `30 / 45` | **67%** | 67% |
| **`com.group6.healthcare.clinic.service` (4 classes)** | **99%** (`1,214/1,217`) | **795 / 976** | **81%** | **81%** |
| ↳ `TriageService` | `100%` (`133/133`) | `83 / 95` | **87%** | 87% |
| ↳ `PrescriptionService` | `100%` (`186/186`) | `95 / 111` | **86%** | 86% |
| ↳ `ConsultationService` | `99%` (`484/487`) | `310 / 383` | **81%** | 81% |
| ↳ `AppointmentService` | `100%` (`411/411`) | `307 / 387` | **79%** | 79% |
| **`com.group6.healthcare.payment.service` (3 classes)** | **100%** (`809/809`) | **458 / 591** | **77%** | **77%** |
| ↳ `PdfReceiptGeneratorService` | `100%` (`262/262`) | `159 / 168` | **95%** | 95% |
| ↳ `RefundService` | `100%` (`198/198`) | `116 / 144` | **81%** | 81% |
| ↳ `PaymentService` | `100%` (`349/349`) | `183 / 279` | **66%** | 66% |
| **Total (14 Classes)** | **99%** (`2,535/2,539`) | **1,524 / 1,901** | **80%** | **80%** |

### 3.3 Historical Progression & Post-Run Hardening

- **Dec 1 Baseline → Dec 3 PITest Run:** Overall backend mutation coverage improved from **42%** (`639 / 1,515`, `458` `NO_COVERAGE`) to **80%** (`1,524 / 1,901`), including `TriageService` (`0%` → `87%`), `AppointmentService` (`29%` → `79%`), `PrescriptionService` (`40%` → `86%`), `ConsultationService` (`55%` → `81%`), `RefundService` (`38%` → `81%`), `PaymentService` (`38%` → `66%`), `AuthEmailService` (`0%` → `67%`), and `CustomUserDetailsService` (`0%` → `100%`).
- **Representative Killed Security & Business Mutants:**
  1. `AuthService.login()`: Replacing `passwordEncoder.matches(...)` with `true` → **KILLED** by wrong-password `401` assertions (`AuthFlowIntegrationTest` / `ComprehensiveAuthSecurityTest`).
  2. `RefundService.calculateRefund()`: Mutating `hoursRemaining >= 24.0` tier percentage (`100` → `0`) → **KILLED** by `RefundServiceTest` 4-tier boundary assertions.
  3. `JwtService.generateAccessToken()`: Removing `.expiration(expiresAt)` → **KILLED** by `JwtServiceTest` expiry assertions.
- **Post-Run Coverage Closure:** Adding `HttpsEmailServiceTest` expansions and `FinalGapClosure100PercentTest` brought the full **257-class** backend suite (`283 / 283` passing tests) to **100.00%** JaCoCo line (`7,519/7,519`), branch (`3,577/3,577`), instruction (`39,499/39,499`), and method (`1,072/1,072`) coverage.

---

## 4. Frontend Mutation Testing — StrykerJS (`apps/frontend`)

### 4.1 Configuration (`apps/frontend/stryker.config.json`)

- **Test Runner:** `node --import ./tests/vite-env-register.mjs --test tests/*.test.ts`
- **Checker:** `@stryker-mutator/typescript-checker` (`tsconfig.app.json`, `concurrency: 8`)
- **Output Report:** `apps/frontend/reports/mutation/mutation.json`

### 4.2 Per-File Mutation Results (`83.91%` Valid Score)

| Module | Killed | Timeout | Survived | Valid Total | CompileError | Valid Mutation Score |
|---|---:|---:|---:|---:|---:|---:|
| `src/motion/presets.ts` | 38 | 0 | 0 | **38** | 0 | **100.00%** |
| `src/utils/passwordValidator.ts` | 82 | 0 | 0 | **82** | 26 | **100.00%** |
| `src/utils/pharmacyCartUtils.ts` | 45 | 0 | 2 | **47** | 5 | **95.74%** |
| `src/animations.ts` | 33 | 0 | 2 | **35** | 1 | **94.29%** |
| `src/services/bookingDraft.ts` | 27 | 0 | 2 | **29** | 11 | **93.10%** |
| `src/features/chatbot/api/chatbotApi.ts` | 105 | 2 | 10 | **117** | 29 | **91.45%** |
| `src/utils/phoneValidator.ts` | 23 | 0 | 3 | **26** | 5 | **88.46%** |
| `src/utils/appointmentStatus.ts` | 199 | 1 | 37 | **237** | 63 | **84.39%** |
| `src/services/api.ts` | 467 | 5 | 141 | **613** | 226 | **77.00%** |
| **Total (`apps/frontend`)** | **1,019** | **8** | **197** | **1,224** | **366** | **83.91%** |

- **Top Surviving Mutator Categories (`197` total):** `StringLiteral` (`69`), `ConditionalExpression` (`50`), `ObjectLiteral` (`29`), `BlockStatement` (`16`), `CallExpression` (`8`), `MethodExpression` (`5`) — primarily diagnostic/error message strings, CSS animation literals in `animations.ts`, and display copy in `appointmentStatus.ts`.
- **Current Live Frontend Verification:** `npm test` passes **22 / 22** with **100.00%** line (`1,905/1,905`), branch (`481/481`), and function (`175/175`) coverage across all 10 tested TS modules (including `doctorInitials.ts`), and `npm run test:ui` (Vitest) passes **20 / 20** across 4 UI test files.

---

## 5. AI Service Mutation Testing — `mutmut 3.10.0` (`apps/ai-service`)

### 5.1 Configuration (`apps/ai-service/pyproject.toml`)

Targets all 7 production modules: `chatbot.py`, `graph.py`, `history_summary.py`, `llm_factory.py`, `main.py`, `queue_advisor.py`, `triage.py`.

### 5.2 Module Results (`92.50%` Kill Rate)

| Module | Killed | Survived | No Tests | Total Mutants | Kill Rate |
|---|---:|---:|---:|---:|---:|
| `llm_factory.py` | 141 | 2 | 0 | 143 | **98.60%** |
| `history_summary.py` | 261 | 5 | 0 | 266 | **98.12%** |
| `chatbot.py` | 625 | 33 | 0 | 658 | **94.98%** |
| `triage.py` | 281 | 15 | 0 | 296 | **94.93%** |
| `queue_advisor.py` | 263 | 27 | 0 | 290 | **90.69%** |
| `graph.py` | 1,218 | 144 | 0 | 1,362 | **89.43%** |
| **Total (`apps/ai-service`)** | **2,789** | **226** | **0** | **3,015** | **92.50%** |

- **Score Progression:** `46.80%` (`1,411 / 3,015`, `88` `no tests`) → `58.04%` (`1,750 / 3,015`) → `78.54%` (`2,368 / 3,015`) → **`92.50%`** (`2,789 / 3,015`).
- **Remaining Survivors (`226`):** Largely equivalent mutants (`OrderedDict.popitem(last=False)` vs `last=None`, `builder.add_node("name", fn)` vs `builder.add_node(fn)`, `getattr(None, "content", "")` fallback equivalence) and static prompt/log phrasing.
- **Branch Alignment Note:** The `92.50%` `mutmut` run reflects the 56-test hardening suite (`test_mutation_hardening*.py`). On the current `main_v2` working tree, `apps/ai-service` runs **26 / 26** passing tests with **100.00%** statement (`1,112/1,112`) and **100.00%** branch (`346/346`) coverage across all 7 production modules.

---

## 6. Chatbot Mutation Testing — `mutmut` (`apps/chatbot`)

### 6.1 Configuration (`apps/chatbot/pyproject.toml`)

- **Scope:** `backend/app` (`mutate_only_covered_lines = true`, excluding `alembic/*` and `chatbot/eval/*`)
- **Runner:** `process_isolation = "forkserver"`, `pytest_add_cli_args_test_selection = ["backend/tests", "test_history_summary.py"]`

### 6.2 Current Status

- **Partial `mutmut` Cache (`apps/chatbot/mutants`):** `238` survived, `160` suspicious, `5,007` not checked (full uninterrupted run pending).
- **Hardening & Coverage Suites:** Includes `test_mutation_hardening_80_plus.py`, `test_mutation_hardening_exhaustive.py`, `test_mutation_hardening_final_sweep.py`, `test_mutation_hardening_graph_llm.py`, `test_mutation_hardening_nodes_rag.py`, `test_mutation_hardening_sources_tools_history.py`, and `test_remaining_100_coverage.py`.
- **Live Suite & Coverage:** **266 / 266** passing tests with **100.00%** statement (`2,716/2,716`) and **100.00%** branch (`822/822`) coverage across all 57 modules.

---

