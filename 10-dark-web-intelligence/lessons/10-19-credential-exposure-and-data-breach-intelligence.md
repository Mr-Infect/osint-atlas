# Lesson 10-19: Credential Exposure and Data Breach Intelligence

**Lesson ID:** `10-19` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `05-11`, `10-12` | **Classification:** Certification Core (`SEC497-S5-05`, `GOSI-OBJ-06`)

## Learning Objectives
1. Differentiate legacy hashed database breaches (`bcrypt`/`SHA-256` vs unsalted `MD5`), **info-stealer log** session-cookie theft, and **credential stuffing / combo-list** amplification.
2. Evaluate exposure notifications systematically for organizational scope, historical staleness, duplication, and true operational urgency without collecting real leaked passwords (`ETHICS.md`).
3. Execute privacy-preserving Incident Response triage: mandatory credential rotation, active session token revocation, MFA enforcement, and data minimization.

---

## 1. Beyond Passwords: Why Info-Stealer Logs Bypass Traditional MFA
Legacy third-party website breaches exposed email + salted/unsalted password hashes (`05-11`). By contrast, modern **information-stealer logs** (as a defensive threat category documented across `CISA`/`ENISA` telemetry) harvest plaintext browser autocomplete stores alongside **live browser session cookies (`OAuth/SSO tokens`)** from infected personal/contractor laptops—enabling attackers to replay active sessions briefly even after SMS/TOTP authentication occurred (`Session Hijacking`, `T1539`)!

## 2. Five-Point Exposure Claim Evaluation (`LAB-10-09`, `SOP-DW-08`)
When your SOC receives an external or synthetic vendor breach alert (`"5,000 records from portal.org.example leaked"`):
1. **Scope Verification**: Do usernames/hostnames match valid current corporate namespaces (`@org.example` vs defunct `@legacy-acquired.test`)?
2. **Temporal Freshness**: Inspect timestamps/log formats—is a "new" exposure actually a recycled 2019 third-party newsletter dump?
3. **Deduplication**: Aggregate multiple feed alerts touching one root breach event before triggering employee lockouts.
4. **Data Minimization & Zero Credential Testing**: **NEVER** collect plaintext password columns or "test" allegedly exposed passwords against production login portals (`unauthorized authentication / audit skew`).
5. **Defensive Remediation Priority**: Force **session/refresh-token revocation** immediately (not just password reset!), audit anomalous logins, enforce FIDO2 phishing-resistant MFA, and notify impacted teams cleanly.

## 3. References & Next Steps
- [`SOP-DW-08: Organizational Exposure Assessment`](../methodologies/sop-dw-08-organizational-exposure-assessment.md) & NIST SP 800-63B Digital Identity Guidelines.
- **Next Lesson:** [10-20: Malware and Initial Access Ecosystem Analysis](10-20-malware-and-initial-access-ecosystem-analysis.md)
