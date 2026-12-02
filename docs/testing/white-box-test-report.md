# White-Box Testing Report (Basis-Path, CFG & Branch Coverage) — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Codebase Scope:** `apps/backend/src/main/java/com/group6/healthcare/` & `apps/ai-service/`  

---

## 1. Methodology

White-box test cases in this report are derived directly from source-code control-flow analysis using:
1. **Control-Flow Graphs (CFG):** Nodes represent basic blocks / predicate decisions; edges represent execution branches.
2. **McCabe Cyclomatic Complexity $V(G)$:**
   $$V(G) = E - N + 2 = P + 1$$
   where $E$ = edges, $N$ = nodes, and $P$ = binary predicate conditions.
3. **Basis-Path Set:** $V(G)$ linearly independent execution paths ensuring every branch outcome (`true`/`false`) is traversed at least once.
4. **Condition / Decision Coverage:** Compound boolean predicates (such as the safety-floor red-flag check in `TriageService.computeSafetyFloor`) are decomposed so each atomic condition independently flips the decision outcome (MC/DC-style).

---

## 2. Module 1 — `TriageService.computeSafetyFloor()` & `assess()`

**Source:** `apps/backend/src/main/java/com/group6/healthcare/clinic/service/TriageService.java` (L60–114, L236–248)  
**Verified JUnit Suite:** **`TriageServiceTest` (6 passing tests) + branch sweep suites (`100.0%` line & `100.0%` branch coverage via JaCoCo `0.8.12`).** Uses package-private `setRestClient(...)` + `MockRestServiceServer` to verify all basis paths below.

### 2.1 Control-Flow Graph (`computeSafetyFloor` + `assess`)

```mermaid
flowchart TD
    S(["Entry: assess(patientId, req)"]) --> D1{"1. tryAiAssessment() != null?"}
    D1 -- "Yes" --> J1["Use AI result (aiPowered=true/resp)"]
    D1 -- "No (blank URL / exception / null)" --> J2["classifyWithRules() + suggestSpecialty() (aiPowered=false)"]
    J1 --> D2{"2. chestPain?"}
    J2 --> D2
    D2 -- "True" --> E["Return EMERGENCY"]
    D2 -- "False" --> D3{"3. shortnessOfBreath?"}
    D3 -- "True" --> E
    D3 -- "False" --> D4{"4. painLevel >= 8?"}
    D4 -- "True" --> E
    D4 -- "False" --> D5{"5. containsAny(red-flag keywords)?"}
    D5 -- "True" --> E
    D5 -- "False" --> D6{"6. fever?"}
    D6 -- "True" --> U["Return URGENT"]
    D6 -- "False" --> D7{"7. painLevel >= 5?"}
    D7 -- "True" --> U
    D7 -- "False" --> D8{"8. durationDays >= 3?"}
    D8 -- "True" --> U
    D8 -- "False" --> R["Return ROUTINE"]
    E --> D9{"9. finalUrgency != initialUrgency?"}
    U --> D9
    R --> D9
    D9 -- "True" --> UP["Prefix rationale: Safety upgrade from X to Y"]
    D9 -- "False" --> KEEP["Keep rationale"]
    UP --> RET(["Persist triage_assessments & Return"])
    KEEP --> RET
```

### 2.2 Complexity & Basis Paths
- **Atomic Decision Predicates in `assess` + `computeSafetyFloor`:** 9 binary predicates ($P = 9 \implies V(G) = 10$ independent paths; `computeSafetyFloor` alone has 7 atomic conditions + 1 final default → $V(G) = 8$).

| Path / Case ID | Input Conditions (Delta from Baseline) | Expected Execution Path | Expected Result | Status in Repo |
|---|---|---|---|---|
| **WB-TRI-01** | AI returns `ROUTINE`, `chestPain=true`, `shortnessOfBreath=false`, `painLevel=2`, `fever=false`, `durationDays=1`, `symptoms=[]` | `D1(T) -> D2(T) -> E -> D9(T) -> UP` | `finalUrgency = EMERGENCY`; rationale prefixed `[Safety upgrade from ROUTINE to EMERGENCY...]` | **Verified** (`TriageServiceTest`) |
| **WB-TRI-02** | AI returns `ROUTINE`, `chestPain=false`, `shortnessOfBreath=true`, `painLevel=1` | `D1(T) -> D2(F) -> D3(T) -> E -> D9(T)` | `finalUrgency = EMERGENCY`; upgrade prefix applied | **Verified** (`TriageServiceTest`) |
| **WB-TRI-03** | AI returns `URGENT`, `chestPain=false`, `shortnessOfBreath=false`, `painLevel=8` (boundary `== 8`) | `D1(T) -> D2(F) -> D3(F) -> D4(T) -> E -> D9(T)` | `finalUrgency = EMERGENCY`; upgraded from `URGENT` | **Verified** (`TriageServiceTest`) |
| **WB-TRI-04** | AI returns `ROUTINE`, `painLevel=7`, `symptoms=["unconscious"]` | `D1(T) -> D2..D4(F) -> D5(T) -> E -> D9(T)` | `finalUrgency = EMERGENCY` via keyword floor | **Verified** (`TriageServiceTest`) |
| **WB-TRI-05** | AI returns `ROUTINE`, `chestPain=false`, `shortnessOfBreath=false`, `painLevel=3`, `symptoms=[]`, `fever=true` | `D1(T) -> D2..D5(F) -> D6(T) -> U -> D9(T)` | `finalUrgency = URGENT` | **Verified** (`TriageServiceTest`) |
| **WB-TRI-06** | AI returns `ROUTINE`, `fever=false`, `painLevel=5` (boundary `== 5`), `durationDays=1` | `D1(T) -> D2..D6(F) -> D7(T) -> U -> D9(T)` | `finalUrgency = URGENT` | **Verified** (`TriageServiceTest`) |
| **WB-TRI-07** | AI returns `ROUTINE`, `fever=false`, `painLevel=4`, `durationDays=3` (boundary `== 3`) | `D1(T) -> D2..D7(F) -> D8(T) -> U -> D9(T)` | `finalUrgency = URGENT` | **Verified** (`TriageServiceTest`) |
| **WB-TRI-08** | AI returns `ROUTINE`, all flags `false`, `painLevel=2`, `durationDays=1`, `symptoms=["mild headache"]` | `D1(T) -> D2..D8(F) -> R -> D9(F)` | `finalUrgency = ROUTINE`; no upgrade prefix | **Verified** (`TriageServiceTest`) |
| **WB-TRI-09** | AI returns `EMERGENCY`, all flags `false`, `painLevel=1` | `D1(T) -> D2..D8(F) -> R -> D9(F)` | `finalUrgency = EMERGENCY` (floor never downgrades AI) | **Verified** (`TriageServiceTest`) |
| **WB-TRI-10** | `aiServiceUrl=""` (or AI throws timeout), `chestPain=false`, `fever=true` | `D1(F) -> J2 -> D2..D5(F) -> D6(T) -> U -> D9(F)` | `aiPowered=false`, `confidence=0.70`, `urgency=URGENT` | **Verified** (`TriageServiceTest`) |

---

## 3. Module 2 — `RefundService.calculateRefund()` & `processCancelAndRefund()`

**Source:** `apps/backend/src/main/java/com/group6/healthcare/payment/service/RefundService.java` (L81–169, L229–400)  
**Verified JUnit Suite:** `RefundServiceTest` (7 passing tests).

### 3.1 Control-Flow Graph (`calculateRefund`)

```mermaid
flowchart TD
    S(["Entry: calculateRefund(slot, order, simHours)"]) --> H1{"1. simHours != null?"}
    H1 -- "Yes" --> HSet1["hours = max(0.0, simHours)"]
    H1 -- "No" --> H2{"2. slot != null and slotAt != null?"}
    H2 -- "Yes" --> HSet2["hours = max(0.0, Duration / 3600)"]
    H2 -- "No" --> HSet3["hours = 0.0"]
    HSet1 --> P1{"3. originalAmountPaise <= 0?"}
    HSet2 --> P1
    HSet3 --> P1
    P1 -- "Yes" --> Free["Return FREE_CONSULTATION (0%, 0p, eligible=false)"]
    P1 -- "No" --> T1{"4. hours >= 24.0?"}
    T1 -- "Yes" --> F100["Return FULL_100 (100%, eligible=true)"]
    T1 -- "No" --> T2{"5. hours >= 12.0?"}
    T2 -- "Yes" --> P50["Return PARTIAL_50 (50%, eligible=true)"]
    T2 -- "No" --> T3{"6. hours >= 6.0?"}
    T3 -- "Yes" --> P25["Return PARTIAL_25 (25%, eligible=true)"]
    T3 -- "No" --> N0["Return NO_REFUND_0 (0%, eligible=false)"]
```

### 3.2 Complexity & Basis Paths ($P = 6 \implies V(G) = 7$)

| Path ID | Branch Traversal | Test Scenario & Boundary | Mapped JUnit Test |
|---|---|---|---|
| **WB-REF-01** | `H1(T) -> P1(T) -> Free` | `order = null` or `amountPaise = 0` | `RefundServiceTest` (complimentary `₹0` booking test) |
| **WB-REF-02** | `H1(T) -> P1(F) -> T1(T) -> F100` | `amountPaise = 50000`, `simHours = 24.0` or `30.0` | `RefundServiceTest` (100% tier) |
| **WB-REF-03** | `H1(T) -> P1(F) -> T1(F) -> T2(T) -> P50` | `amountPaise = 50000`, `simHours = 12.0` / `18.0` | `RefundServiceTest` (50% tier) |
| **WB-REF-04** | `H1(T) -> P1(F) -> T1(F) -> T2(F) -> T3(T) -> P25` | `amountPaise = 50000`, `simHours = 6.0` / `8.0` | `RefundServiceTest` (25% tier) |
| **WB-REF-05** | `H1(T) -> P1(F) -> T1(F) -> T2(F) -> T3(F) -> N0` | `amountPaise = 50000`, `simHours = 2.0` or `-1.0` (clamped `0.0`) | `RefundServiceTest` (0% tier) |
| **WB-REF-06** | `H1(F) -> H2(T) -> ...` | Real `DoctorSlot.slotAt` duration calculation (`simHours = null`) | `RefundServiceTest` (`processCancelAndRefund`) |
| **WB-REF-07** | `H1(F) -> H2(F) -> P1(F)` | Null slot defaults `hours = 0.0` → `NO_REFUND_0` | Edge path in `calculateRefund` |

**Additional `processCancelAndRefund()` Guard Branches (L234–339):**
- Wrong `userId` (`!appt.getPatientId().equals(userId)`) → `BusinessRuleException`
- `status == CANCELLED` → `BusinessRuleException("Appointment is already cancelled")`
- `status == COMPLETED` → `BusinessRuleException("Cannot cancel a completed appointment")`
- `isLiveRazorpay && activeClient != null` vs. simulated `rfnd_sim_` / Razorpay catch fallback `rfnd_test_`

---

## 4. Module 3 — `PrescriptionService.sign()` & `voidSigned()` (DR-03)

**Source:** `apps/backend/src/main/java/com/group6/healthcare/clinic/service/PrescriptionService.java` (L122–186)  
**Verified JUnit Suite:** `PrescriptionLifecycleTest` (12 passing tests).

```mermaid
flowchart TD
    S(["sign(doctorUserId, rxId)"]) --> D1{"1. Doctor profile & ownership valid?"}
    D1 -- "No" --> ERR1["Throw ResourceNotFound / BusinessRuleException"]
    D1 -- "Yes" --> D2{"2. rx.status == DRAFT?"}
    D2 -- "No" --> ERR2["Throw BusinessRuleException (Only DRAFT can be signed)"]
    D2 -- "Yes" --> D3{"3. items.isEmpty()?"}
    D3 -- "Yes" --> ERR3["Throw BusinessRuleException (Cannot sign empty Rx)"]
    D3 -- "No" --> OK["Set SIGNED + signedAt = now(), save & return"]
```

- **Cyclomatic Complexity:** `sign()` has 4 guard/predicate checks (`requireDoctor`, `requireOwnedBy` not-found/owner, `status != DRAFT`, `items.isEmpty()`) → $V(G) = 6$.
- **Basis Paths Verified in `PrescriptionLifecycleTest`:**
  - `WB-RX-01`: Valid `DRAFT` with `>=1` item → `SIGNED` (`signedAt != null`).
  - `WB-RX-02`: `status == SIGNED` on `updateDraft` / `sign` / `delete` → throws `BusinessRuleException`.
  - `WB-RX-03`: Empty medication items on `sign` → throws `BusinessRuleException`.
  - `WB-RX-04`: `voidSigned` on `SIGNED` → inserts new `VOIDED` row (`voidOf = original.id`), copies items, preserves original `SIGNED` row; `voidSigned` on `DRAFT` → throws `BusinessRuleException`.
  - `WB-RX-05`: Cross-doctor edit/sign/void → throws `BusinessRuleException("Prescription belongs to a different doctor")`.

---

## 5. Module 4 — `PaymentService.verifyPayment()`

**Source:** `apps/backend/src/main/java/com/group6/healthcare/payment/service/PaymentService.java` (L346–464)  
**Verified JUnit Suite:** `PaymentServiceTest` (7 passing tests) + `PaymentFlowIntegrationTest` (1 passing test).

```mermaid
flowchart TD
    S(["Entry: verifyPayment(req)"]) --> D1{"1. req/orderId blank?"}
    D1 -- "Yes" --> EX1["Throw IllegalArgumentException"]
    D1 -- "No" --> D2{"2. PaymentOrder exists?"}
    D2 -- "No" --> D3{"3. isTestOrderId?"}
    D3 -- "Yes" --> AUTO["Auto-create PAID order + emit outbox"]
    D3 -- "No" --> EX2["Throw IllegalArgumentException (Not found)"]
    D2 -- "Yes" --> D4{"4. status == PAID?"}
    D4 -- "Yes" --> IDEM["Return idempotent PAID response"]
    D4 -- "No" --> D5{"5. paymentId used by another order?"}
    D5 -- "Yes" --> FAIL1["Mark FAILED + Throw Security Replay Exception"]
    D5 -- "No" --> D6{"6. isTestOrderId?"}
    D6 -- "Yes" --> PASS["Mark PAID + emit outbox"]
    D6 -- "No" --> D7{"7. paymentId or signature blank?"}
    D7 -- "Yes" --> FAIL2["Mark FAILED + Throw Missing Fields"]
    D7 -- "No" --> D8{"8. isTestSignature?"}
    D8 -- "Yes" --> D9{"9. isTestMode allowed?"}
    D9 -- "Yes" --> PASS
    D9 -- "No" --> FAIL3["Mark FAILED + Throw Forgery Exception"]
    D8 -- "No" --> D10{"10. HMAC-SHA256 MessageDigest.isEqual?"}
    D10 -- "Yes" --> PASS
    D10 -- "No" --> FAIL4["Mark FAILED + Throw Signature Mismatch"]
```

- **Cyclomatic Complexity:** $P = 10 \implies V(G) = 11$.
- **Security-Critical Basis Paths Verified in `PaymentServiceTest`:**
  - `verifyPayment_rejectsStolenPaymentId` covers `D5(T)` (persists `FAILED` because `@Transactional(noRollbackFor = IllegalArgumentException.class)`).
  - `verifyPayment_rejectsForgedSignature` covers `D10(F)`.
  - `verifyPayment_rejectsSandboxBypassOnProductionOrder` covers `D8(T) -> D9(F)`.
  - `verifyPayment_isIdempotentWhenAlreadyPaid` covers `D4(T)`.
  - `verifyPayment_succeedsWithValidHmac` covers `D10(T) -> PASS`.

---

## 6. Module 5 — `AuthService.register()` & `refresh()`

**Source:** `apps/backend/src/main/java/com/group6/healthcare/auth/service/AuthService.java`  
**Verified JUnit Suites:** `ComprehensiveAuthSecurityTest` (28 tests), `AuthFlowIntegrationTest` (10 tests), `AuthDefectsAndEdgeCasesTest` (5 active tests), `AuthRateLimitIntegrationTest` (5 tests), `AuthRateLimitAndMainV2CoverageTest` (3 tests), `PasswordResetOtpAndInstantTest` (2 tests), `JwtServiceTest` (4 tests).

| Method | $V(G)$ | Basis Paths Verified |
|---|---|---|
| `register()` | **7** (`existsByEmail`, `role in {ADMIN,PHARMACIST,STAFF}`, `role==DOCTOR`, `isBlank(specialty)`, `isBlank(regNumber)`) | Duplicate email `409`, `ADMIN`/`PHARMACIST`/`STAFF` blocked `400`, `DOCTOR` missing specialty/regNumber `400`, `PATIENT` success `201`, `DOCTOR` `PENDING` success `201` (`ComprehensiveAuthSecurityTest` TC-AUTH-01–06 + `AuthDefectsAndEdgeCasesTest`). |
| `login()` | **6** (`authRateLimitService.checkLoginAllowed`, `user found`, `enabled && !deleted`, `passwordEncoder.matches`) | Valid `200`, wrong password `401`, unknown email `401`, disabled user `401`, `>=5` rapid failures or IP cap locked with `429 Too Many Requests` + `Retry-After` (`RateLimitExceededException` in `AuthDefectsAndEdgeCasesTest`, `AuthRateLimitIntegrationTest` & `AuthRateLimitAndMainV2CoverageTest`). |
| `refresh()` | **4** (`tokenHash found`, `rt.isActive()`, `user found`) | Valid rotation `200`, replay of revoked token `401`, expired/unknown token `401` (TC-AUTH-18A/18B/19). |

---

## 7. Module 6 — `AppointmentService.book()` & `RedisSlotReservationService.acquireHold()`

**Source:** `AppointmentService.java` (L97–199), `RedisSlotReservationService.java` (L54–113)  
**Verified JUnit Suites:** `BookingPaymentGateTest` (5 tests), `AppointmentActionTest` (12 tests), `CancelAndRebookSlotTest` (1 test), `ConsultationSignalingRedisTest` (2 tests).

- **`AppointmentService.book()` Predicates ($V(G) \approx 11$):**
  1. `doctorRepository.findById` missing → `404`
  2. `verifyPaymentOrderOrThrow`: `requirePaidOrder` (`true`/`false`), `paymentOrderId == null`, order missing (`404`), `status != PAID` (`400`), wrong patient (`400`), already linked (`409`) — all 5 verified in `BookingPaymentGateTest`
  3. `slotRepository.findForUpdate` missing (`404`) or wrong doctor (`400`)
  4. `redisSlotReservationService.isSlotAvailableForPatient` false → `409`
  5. `assessmentId != null` missing (`404`) or wrong patient (`400`)
  6. `appointmentWindowRepository` `bookedCount >= capacity` → `409`, else increments & sets `FULL` at capacity
- **`RedisSlotReservationService.acquireHold()` Predicates ($V(G) = 7$):**
  - Null inputs → failure; `redisTemplate != null` `SET NX EX` succeeds vs existing same-patient TTL extend vs other-patient conflict; Redis exception catch → local `ConcurrentHashMap` fallback mirroring identical ownership/TTL checks.

