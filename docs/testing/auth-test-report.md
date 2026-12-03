# Authentication & Security QA Test Report — PulseCare

**Project:** Smart Healthcare Appointment and Triage System (PulseCare)  
**Course:** IT314 Software Engineering · Autumn 2026–27  
**Group:** 6  
**Latest Verified Execution:** December 3, 2026  
**Environment:** Java 21 / Spring Boot 3.3.5 / Spring Security 6 / MockMvc / H2 Test Context  
**Test Suites:**
- Security & RBAC Suite: `apps/backend/src/test/java/com/group6/healthcare/auth/ComprehensiveAuthSecurityTest.java` (**28/28 passed**)
- Defect Regression Suite: `apps/backend/src/test/java/com/group6/healthcare/auth/AuthDefectsAndEdgeCasesTest.java` (**5/5 passed**)  
**API Collection File:** [auth-api-collection.json](auth-api-collection.json)

---

## 1. Executive Summary (33 / 33 Passing — 100.0%)

Originally executed on November 19, 2026, the breaking security suite uncovered five defects (`DEFECT-01` through `DEFECT-05`, initial combined rate `28/33 = 84.8%`). All five defects were subsequently remediated across `AuthService.java`, `RegisterRequest.java`, and `AuthRateLimitService.java`.

Re-execution on **December 3, 2026** via `mvnw.cmd -B -o test -Dtest=ComprehensiveAuthSecurityTest,AuthDefectsAndEdgeCasesTest` confirms **33/33 passing (0 failures, 0 errors, 0 skipped)**:

```text
+-----------------------------------------------------------------------------+
|                        VERIFIED AUTH QA METRICS (Dec 3)                     |
+---------------------------------+----------+--------+--------+--------------+
| Suite Category                  | Executed | Passed | Failed | Pass Rate    |
+---------------------------------+----------+--------+--------+--------------+
| Baseline Security Controls      | 28       | 28     | 0      | 100.0%       |
| Defect Regression Suite         | 5        | 5      | 0      | 100.0%       |
+---------------------------------+----------+--------+--------+--------------+
| OVERALL COMBINED                | 33       | 33     | 0      | 100.0%       |
+---------------------------------+----------+--------+--------+--------------+
```

*(Note: Additional auth test classes in `apps/backend/src/test/java/com/group6/healthcare/auth/` — including `AuthFlowIntegrationTest`, `AuthRateLimitIntegrationTest`, `JwtServiceTest`, `PasswordResetOtpAndInstantTest`, and service unit suites — also run and pass as part of the full `266/266` backend Maven suite.)*

---

## 2. Remediated Security & Validation Defects (`5 / 5` Fixed & Verified)

All five defects identified in the initial November 19 audit are **fixed and passing in CI/Maven**:

| Defect ID | Requirement | Original Failure (Nov 19) | Resolution Implemented | Current Status (Dec 3) |
| :--- | :--- | :--- | :--- | :---: |
| **DEFECT-01** | `FR-01`, `NFR-02` | Public `/api/auth/register` accepted `Role.PHARMACIST` (`201 Created`). | `AuthService.register()` explicitly rejects `Role.PHARMACIST` (`400 Bad Request`). | **PASS** |
| **DEFECT-02** | `FR-01`, `NFR-02` | Public `/api/auth/register` accepted `Role.STAFF` (`201 Created`). | `AuthService.register()` rejects `Role.STAFF`, restricting public signup to `PATIENT` and `DOCTOR`. | **PASS** |
| **DEFECT-03** | `FR-01`, `NFR-01` | Weak passwords like `"12345678"` passed (`201 Created`). | `RegisterRequest.password` enforces `@Pattern` requiring uppercase, lowercase, digit, and special character (`8–100` chars). | **PASS** |
| **DEFECT-04** | `FR-01` | Malformed phone strings (`"NOT_A_PHONE_$$$#@"`) passed (`201 Created`). | `RegisterRequest.phone` enforces `@Pattern` validating 7–15 digits with optional `+` prefix / formatting. | **PASS** |
| **DEFECT-05** | `NFR-01` | Rapid failed logins returned `401` endlessly without throttling. | `AuthRateLimitService` enforces sliding-window & failed-attempt lockout (`429 Too Many Requests` + `Retry-After`) in `AuthService.login()`. | **PASS** |

---

## 3. Verified Baseline Test Matrix (`ComprehensiveAuthSecurityTest` — 28/28 Passed)

### Group 1: Registration & Bean Validation
| Test ID | Scenario | Input / Request Payload | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-AUTH-01** | Valid Patient registration | Email, password (`Password@123`), full name, role `PATIENT` | `201 Created`, Bearer token issued, user row in DB | `201 Created`, token pair returned, role confirmed | **PASS** |
| **TC-AUTH-02** | Valid Doctor registration | Email, password, name, specialty (`Cardiology`), license (`MCI-45892`), role `DOCTOR` | `201 Created`, doctor status set to `PENDING` | `201 Created`, doctor created in `PENDING` review status | **PASS** |
| **TC-AUTH-03** | Privilege Escalation: Admin self-registration | Request with role `ADMIN` | `400 Bad Request`, `"Admin accounts cannot self-register"` | `400 Bad Request`, escalation blocked | **PASS** |
| **TC-AUTH-04** | Missing required Doctor specialty | Doctor sign-up with whitespace specialty `"   "` | `400 Bad Request`, `"Specialty is required for doctor sign-up"` | `400 Bad Request`, custom exception handled | **PASS** |
| **TC-AUTH-05** | Missing Medical Registration Number | Doctor sign-up with empty license `""` | `400 Bad Request`, `"Medical registration number is required for doctor sign-up"` | `400 Bad Request`, license mandatory check passed | **PASS** |
| **TC-AUTH-06** | Case-insensitive duplicate email | Register `unique.patient@example.com`, then attempt `UNIQUE.PATIENT@EXAMPLE.COM` | `409 Conflict`, `"Email already registered: ..."` | `409 Conflict`, duplicate collision prevented | **PASS** |
| **TC-AUTH-07** | Malformed email string | Invalid string `not-a-valid-email-string` | `400 Bad Request`, Spring `@Email` field validation error | `400 Bad Request`, bean validation caught input | **PASS** |
| **TC-AUTH-08** | Short password violation | Password with length < 8 chars (`"12345"`) | `400 Bad Request`, `@Size(min=8)` constraint error | `400 Bad Request`, field validation triggered | **PASS** |

### Group 2: Login & Credential Verification
| Test ID | Scenario | Input / Request Payload | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-AUTH-09** | Valid credential login | Existing user email + valid BCrypt password | `200 OK`, valid access + refresh JWTs, user DTO | `200 OK`, tokens returned, session active | **PASS** |
| **TC-AUTH-10** | Incorrect password | Valid registered email + incorrect password | `401 Unauthorized` | `401 Unauthorized`, bad credentials handled | **PASS** |
| **TC-AUTH-11** | Non-existent user login | Unregistered email address | `401 Unauthorized` | `401 Unauthorized`, user not found | **PASS** |
| **TC-AUTH-12A** | Raw SQL Injection string in login | Email: `' OR '1'='1` | `400 Bad Request` via `@Email` bean validation | `400 Bad Request`, stopped before DB query | **PASS** |
| **TC-AUTH-12B** | SQL Injection formatted as email | Email: `admin'--@example.com` | `401 Unauthorized` via JPA parameterized query (no 500) | `401 Unauthorized`, parameter binding protected DB | **PASS** |
| **TC-AUTH-13** | Deactivated account login | Account with `enabled = false` | `401 Unauthorized` (disabled account blocked) | `401 Unauthorized`, Spring Security disabled check | **PASS** |

### Group 3: Token Lifecycle & Tampering
| Test ID | Scenario | Input / Request Payload | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-AUTH-14** | Valid JWT to `/api/auth/me` | Bearer token signed with system secret | `200 OK`, returns user principal DTO | `200 OK`, authenticated identity returned | **PASS** |
| **TC-AUTH-15** | Anonymous access to `/api/auth/me` | No Authorization header | `401 Unauthorized` | `401 Unauthorized`, anonymous access denied | **PASS** |
| **TC-AUTH-16** | Tampered JWT payload / signature | Valid token with modified payload chars (`parts[1] + "X"`) | `401 Unauthorized` (HMAC signature verification failure) | `401 Unauthorized`, signature mismatch detected | **PASS** |
| **TC-AUTH-17** | Garbage / malformed Bearer header | Header: `Bearer garbage.invalid.token` | `401 Unauthorized` | `401 Unauthorized`, token parser caught syntax | **PASS** |

### Group 4: Refresh Token Mechanics & Replay Attack Prevention
| Test ID | Scenario | Input / Request Payload | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-AUTH-18A** | Refresh token rotation | Post valid refresh token to `/api/auth/refresh` | `200 OK`, new access token & new refresh token issued | `200 OK`, new token pair generated | **PASS** |
| **TC-AUTH-18B** | Refresh token replay attack | Post previous refresh token already consumed in 18A | `401 Unauthorized` (single-use token already revoked) | `401 Unauthorized`, token reuse blocked | **PASS** |
| **TC-AUTH-19** | Logout revokes active session | Call `POST /api/auth/logout`, then attempt refresh | `204 No Content` on logout, `401 Unauthorized` on refresh | `204` on logout; subsequent refresh rejected with `401` | **PASS** |

### Group 5: Self-Service Password Reset
| Test ID | Scenario | Input / Request Payload | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-AUTH-20** | Anti-enumeration on unknown email | Request reset for unregistered email | `200 OK` generic message, 0 tokens generated in DB | `200 OK`, no information leaked to attacker | **PASS** |
| **TC-AUTH-21A** | Valid password reset completion | Valid SHA-256 hashed token + new password | `200 OK`, password updated in DB | `200 OK`, password changed successfully | **PASS** |
| **TC-AUTH-21B** | Invalidation of old password | Login with old password after reset | `401 Unauthorized` | `401 Unauthorized`, old password no longer works | **PASS** |
| **TC-AUTH-21C** | Authentication with new password | Login with newly reset password | `200 OK`, Bearer token issued | `200 OK`, login successful | **PASS** |
| **TC-AUTH-22** | Invalid / fabricated reset token | Confirm with unknown token `"fake_token_not_in_db"` | `400 Bad Request`, `"Invalid or expired reset link"` | `400 Bad Request`, rejected cleanly | **PASS** |
| **TC-AUTH-23** | Expired reset token rejection | Token with `expiresAt` in the past | `400 Bad Request`, `"Invalid or expired reset link"` | `400 Bad Request`, expired token rejected | **PASS** |
| **TC-AUTH-24** | Replay of already used reset token | Re-submit token where `usedAt` is not null | `400 Bad Request`, `"Invalid or expired reset link"` | `400 Bad Request`, replay attempt stopped | **PASS** |

### Group 6: Role-Based Access Control (RBAC) & Privilege Boundaries
| Test ID | Scenario | Input / Request Payload | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **TC-AUTH-25** | Patient blocked from Admin Overview | `GET /api/v1/admin/overview` with `PATIENT` Bearer token | `403 Forbidden` (`hasRole('ADMIN')` enforcement) | `403 Forbidden`, privilege boundary held | **PASS** |
| **TC-AUTH-26** | Patient blocked from Doctor Portal | `GET /api/v1/doctors/me` with `PATIENT` Bearer token | `403 Forbidden` (`hasRole('DOCTOR')` enforcement) | `403 Forbidden`, privilege boundary held | **PASS** |
| **TC-AUTH-27** | Doctor blocked from Admin verification | `GET /api/v1/admin/doctors` with `DOCTOR` Bearer token | `403 Forbidden` (`hasRole('ADMIN')` enforcement) | `403 Forbidden`, privilege boundary held | **PASS** |
| **TC-AUTH-28** | Authorized Admin access | `GET /api/v1/admin/overview` with `ADMIN` Bearer token | `200 OK`, admin telemetry payload returned | `200 OK`, authorized access granted | **PASS** |

---

## 4. How to Run These Tests

```powershell
cd apps/backend
.\mvnw.cmd -B -o test -Dtest=ComprehensiveAuthSecurityTest,AuthDefectsAndEdgeCasesTest
```
