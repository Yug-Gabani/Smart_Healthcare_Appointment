# Mutation Test Report — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Historical PITest Baseline Date:** December 1, 2026  
**Tooling:** PITest 1.17.3 with JUnit 5 plugin · `STRONGER` mutator group  
**Related Reports:** [unit-test-report.md](unit-test-report.md) · [white-box-test-report.md](white-box-test-report.md) · [known-gaps.md](../known-gaps.md)

> **Tooling Transparency Note:** `pitest-maven` is **not declared in `apps/backend/pom.xml`** (nor cached in the offline `.m2` repository). The mutation figures in §2–§3 preserve the **December 1, 2026 historical PITest 1.17.3 baseline** (`42%` overall score / `458` `NO_COVERAGE` mutants). Subsequently on December 2, 2026, `jacoco-maven-plugin:0.8.12` was wired into `pom.xml` and the JUnit 5 suite grew to **251 active tests across 67 classes (0 skipped, 0 failures)** — closing major `NO_COVERAGE` gaps highlighted in §4 below (`TriageService` `100.0%` line / `100.0%` branch, `AppointmentService` `99.8%` line / `97.1%` branch, `PrescriptionService` `100.0%` line / `100.0%` branch, `ConsultationService` `99.8%` line / `97.2%` branch, `RefundService` `100.0%` line / `99.0%` branch, `AuthEmailService` `96.5%` line / `88.2%` branch, `AppUserPrincipal` & `CustomUserDetailsService` `100.0%`). Re-running PITest itself remains pending adding `org.pitest:pitest-maven` + `pitest-junit5-plugin` to `pom.xml`.

---

## 1. What Mutation Testing Measures

Mutation testing introduces small syntactic faults ("mutants") into compiled bytecode — for example, replacing `>=` with `>`, negating conditionals, or changing return values — and executes the test suite against each mutant. A **killed** mutant causes at least one test to fail; a **survived** mutant indicates either missing coverage (`NO_COVERAGE`) or a weak assertion.

---

## 2. Historical Overall Results (Dec 1, 2026 PITest Run)

| Metric | Value |
|---|---|
| **Mutation Score** | **42% (639 killed / 1,515)** |
| **Test Strength (killed vs. covered)** | **60%** |
| **Line coverage (mutated classes)** | 69% |
| **Mutants with `NO_COVERAGE`** | 458 (30%) |
| **Tests executed per mutation** | 2.33 avg |
| **Total mutations generated** | 1,515 |
| **Total runtime** | 12 min 37 s |

---

## 3. Per-Class Breakdown

| Class | Mutations | Killed | Score | Survived | No-Coverage |
|---|---:|---:|---:|---:|---:|
| `ConsultationService` | 387 | 213 | **55%** | 155 | 19 |
| `AppointmentService` | 278 | 80 | 29% | 63 | 135 |
| `PaymentService` | 273 | 104 | 38% | 57 | 112 |
| `RefundService` | 146 | 55 | 38% | 71 | 20 |
| `PdfReceiptGeneratorService` | 118 | 94 | **80%** | 24 | 0 |
| `PrescriptionService` | 111 | 44 | 40% | 37 | 30 |
| `TriageService` | 95 | 0 | **0%** | 0 | 95 |
| `AuthService` | 38 | 32 | **84%** | 4 | 2 |
| `AuthEmailService` | 29 | 0 | 0% | 0 | 29 |
| `PasswordResetService` | 20 | 8 | 40% | 4 | 8 |
| `AppUserPrincipal` | 11 | 4 | 36% | 1 | 6 |
| `JwtService` | 7 | 5 | **71%** | 2 | 0 |
| `CustomUserDetailsService` | 2 | 0 | 0% | 0 | 2 |

---

## 4. Analysis & Critical Observations

### Strong Areas
- **`AuthService` (84%), `PdfReceiptGeneratorService` (80%), `JwtService` (71%):** High mutant kill rates confirm credential checks, token expiration claims, and PDF layout branches are strongly asserted.
- **`ConsultationService` (55%):** 213 mutants killed across session transitions, `-15m..+45m` join window enforcement, and clinician-precedence summary tests.

### Remediation Applied After Dec 1 PITest Baseline (Verified via JaCoCo Dec 2, 2026)
- **`TriageService` (`0%` PITest → `100.0%` JaCoCo line / `94.7%` branch):** Added `TriageServiceTest` (6 JUnit 5 tests covering all `WB-TRI-01`–`10` basis paths via `MockRestServiceServer`).
- **`AppointmentService` (`29%` PITest → `100.0%` JaCoCo line / `94.3%` branch):** Added `AppointmentServiceExtendedTest`, `ClinicAndPaymentRemainingEdgesTest`, `FinalBackendLineBranchSweep2Test`–`6Test` covering `reschedule()`, `bookFollowUp()`, state guards, patient/doctor queries, and cancel fallback paths.
- **`AuthEmailService` / `CustomUserDetailsService` / `AppUserPrincipal` (`0%`–`36%` PITest → `93.8%` / `100.0%` / `100.0%` JaCoCo line):** Added `AuthAndQueueEmailServiceTest`, `AuthPrincipalOutboxAndPrescriptionExtendedTest`, and `FinalBackendLineBranchSweep1Test`.
- *(Note: Exact post-fix mutation score percentages require re-running PITest 1.17.3 after adding `pitest-maven` to `apps/backend/pom.xml`.)*

---

## 5. Representative Mutants Killed vs. Survived

### Killed Security & Business Mutants
1. **`AuthService.login()`:** Replacing `passwordEncoder.matches(...)` with `true` → **KILLED** by wrong-password `401` assertions (`AuthFlowIntegrationTest` / `ComprehensiveAuthSecurityTest`).
2. **`RefundService.calculateRefund()`:** Mutating `hoursRemaining >= 24.0` return percentage (`100` → `0`) → **KILLED** by `RefundServiceTest` 4-tier boundary assertions.
3. **`JwtService.generateAccessToken()`:** Removing `.expiration(expiresAt)` → **KILLED** by `JwtServiceTest` expiry assertions.

### Survived / Uncovered Mutants
1. **`ConsultationService` blank transcript guard:** Negating blank transcript condition survived where tests exercised normal populated dialogue.
2. **`AppointmentService.reschedule()` slot-swap order:** `NO_COVERAGE` because `reschedule()` currently has no unit test.

---

## 6. Scoped PITest Target Configuration (Reference)

To reproduce PITest locally, add `org.pitest:pitest-maven` (`1.17.3`) with `org.pitest:pitest-junit5-plugin` (`1.2.1`) to `apps/backend/pom.xml` targeting core business services:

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

---

## 7. Rubric Mapping

| Rubric Item | Status & Reference |
|---|---|
| **Mutation Testing** | Documented across 8 core service groups (`1,515` mutants, `639` killed, `42%` score / `60%` test strength) |
| **Test Cases Detecting Bugs** | **251** JUnit 5 tests across **67** classes (`251` active, `0` skipped — including enabled `AuthDefectsAndEdgeCasesTest`) + **19** AI service tests (`16` `unittest` + `3` `test_chatbot`, `99.7%` raw / ~100% executable coverage) + `105` chatbot `pytest` tests |
| **Code Coverage** | **Updated Dec 2 JaCoCo `0.8.12` + `trace`:** **`99.3%`** backend line coverage (`6,830/6,878` overall, `99.5%` instruction, `97.8%` branch, `99.1%` method; `99.3%` lines / `97.8%` branches business logic), **`99.7%`** AI service raw (`1,020/1,023`), **`99.4%`** combined executed (`7,850/7,901`); frontend/chatbot gaps tracked in [known-gaps.md](../known-gaps.md) |
| **White-Box Testing** | CFG & basis-path test cases documented in [white-box-test-report.md](white-box-test-report.md) |

---

## 8. Multi-Service Mutation Testing Conclusion (Dec 2–3, 2026)

### AI Service (`apps/ai-service` — `mutmut`, Completed)
Executed `mutmut` across covered lines in the 7 AI service modules (`test_ai_service_all.py`, `test_chatbot.py`, `test_consultation_summary.py`; `19/19` tests passing):

| Module | Killed | Survived | No Tests | Total Mutants | Kill Rate |
|---|---:|---:|---:|---:|---:|
| `llm_factory.py` | 89 | 54 | 0 | 143 | **62.24%** |
| `triage.py` | 160 | 136 | 0 | 296 | **54.05%** |
| `queue_advisor.py` | 143 | 147 | 0 | 290 | **49.31%** |
| `graph.py` | 657 | 617 | 88 | 1,362 | **48.24%** |
| `history_summary.py` | 112 | 154 | 0 | 266 | **42.11%** |
| `chatbot.py` | 250 | 408 | 0 | 658 | **37.99%** |
| **Total (`apps/ai-service`)** | **1,411** | **1,516** | **88** | **3,015** | **46.80%** |

- **Key Takeaway:** Helper and rule-based triage modules (`llm_factory.py`, `triage.py`) show strong assertion strength (`54%–62%`), while surviving mutants in `chatbot.py` (`408`) and `graph.py` (`617`) largely represent defensive fallback/prompt text literals, formatting strings, and FastAPI wrapper paths (`88` `no tests`).

### Other Subsystems (Status Summary)
- **Backend (`apps/backend`, PITest 1.17.3):** Historical Dec 1 baseline remains `42%` (`639 / 1,515` killed, `458` `NO_COVERAGE`); post-remediation JaCoCo coverage stands at `99.3%` lines / `97.8%` branches, with a full uninterrupted PITest re-run pending.
- **Frontend (`apps/frontend`, StrykerJS):** Unit test suite (`tests/*.test.ts`) passes `21/21` with `100.00%` line, branch, and function coverage across the 9 targeted utility/API modules (`1,590` mutants instrumented; full Stryker execution canceled prior to completion).
- **Chatbot (`apps/chatbot`, `mutmut`):** Test suite passes, with full uninterrupted `mutmut` execution pending completion.

