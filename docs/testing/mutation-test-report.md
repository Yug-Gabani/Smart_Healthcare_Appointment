# Mutation Test Report — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Historical PITest Baseline Date:** December 1, 2026  
**Tooling:** PITest 1.17.3 with JUnit 5 plugin · `STRONGER` mutator group  
**Related Reports:** [unit-test-report.md](unit-test-report.md) · [white-box-test-report.md](white-box-test-report.md) · [known-gaps.md](../known-gaps.md)

> **Tooling Transparency Note:** `pitest-maven` is **not currently declared in `apps/backend/pom.xml`** (nor cached in the local `.m2` repository inspected on Dec 2, 2026). The mutation figures below preserve the December 1, 2026 PITest 1.17.3 evaluation run; re-running PITest locally requires adding the `org.pitest:pitest-maven` + `pitest-junit5-plugin` configuration to `pom.xml`. Meanwhile, the full backend JUnit 5 suite was re-verified on Dec 2, 2026 (`156` tests across `29` classes: `151` passed, `5` `@Disabled`, `0` failed).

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

### Weak / Action-Required Areas
- **`TriageService` (`0%`, 95 `NO_COVERAGE` mutants):** Still has **0 dedicated unit tests** in `apps/backend/src/test/`. Implementing the 10 white-box basis-path test cases in [white-box-test-report.md](white-box-test-report.md) (`WB-TRI-01`–`10`) is the highest-priority improvement.
- **`AppointmentService` (`29%`, 135 `NO_COVERAGE` mutants):** Sprint 6 paths (`reschedule()`, `bookFollowUp()`, and queue/window interactions) require dedicated unit tests.
- **`AuthEmailService` (`0%`, 29 `NO_COVERAGE` mutants):** HTML reset email template formatting has no unit test assertions.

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
| **Test Cases Detecting Bugs** | `156` JUnit tests (`151` active, `5` `@Disabled` security defect tests) + `5` AI service `unittest` cases + `105` chatbot `pytest` tests |
| **Code Coverage** | Historical JaCoCo `65.4%` line (`69%` on mutated classes); 100% gap tracked in [known-gaps.md](../known-gaps.md) |
| **White-Box Testing** | CFG & basis-path test cases documented in [white-box-test-report.md](white-box-test-report.md) |
