# Lesson 05-11: Authorized Breach Exposure Assessment

**Lesson ID:** `05-11` | **Estimated Duration:** 75 minutes | **Prerequisites:** `05-04`, Module 02 (`02-01`, `02-11`), `ETHICS.md`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Define the strict **authorization, legal, and ethical boundaries** governing credential/breach exposure triage.
2. Explain how authorized breach notification services (such as **Have I Been Pwned (HIBP) Domain Search**) work without requiring investigators to possess stolen cleartext passwords.
3. Explain the cryptography and privacy mathematics behind HIBP Pwned Passwords ***k*-anonymity range searching** (`5`-character SHA-1 prefix).
4. Execute an organizational **Exposure Triage & Remediation Prioritization** workflow focused on password rotation, MFA enforcement, and session revocation.

---

## 1. Strict Boundaries: Assessment vs. Exploitation
In professional cybersecurity and OSINT, **authorized breach exposure assessment** helps an organization discover whether corporate email addresses (`@northwind-civic.example`) appeared in historical third-party website compromises so defenders can rotate reused passwords and enforce phishing-resistant MFA *before* credential-stuffing attacks succeed.

**Non-Negotiable Red Lines (`AGENTS.md` / `ETHICS.md`):**
- **NEVER** acquire, store, trade, or crack raw leaked password dumps or stealer-log archives for curiosity, harassment, or third-party targets without explicit legal mandate and strict enterprise security controls.
- **NEVER** test observed passwords against live login portals ("credential stuffing" is unauthorized access, not OSINT!).
- **NEVER** perform breach lookups to embarrass, extort, or dox private individuals outside authorized scope.

---

## 2. How HIBP Authorized Domain Search Works
**Have I Been Pwned (`HIBP` API v3)** provides a sanctioned, privacy-conscious API model:
1. **Domain Control Verification**: Organizations prove DNS (`TXT`), HTML meta tag, or file custody over `northwind-civic.example` before querying domain-wide breached email lists via `GET /api/v3/breacheddomain/{domain}` using an authorized `hibp-api-key`.
2. **Metadata Without Cleartext Secrets**: HIBP returns *which breach incidents* exposed an email (`BreachDate`, `DataClasses` like `["Email addresses", "Passwords"]`, `IsVerified`, `IsSensitive`), allowing risk prioritization **without transferring raw leaked passwords to the analyst**.

### Risk Triage Matrix (Not All Exposures Are Equal!)
| `DataClasses` & Incident Age | Severity & Action Priority | Recommended Remediation |
|---|---|---|
| Recent (`< 12 mo`) + `Passwords` + `Active Employee` | **Critical** | Force immediate corporate + personal-overlap password reset, revoke active SSO tokens, verify MFA hardware token |
| Historical (`> 5 yrs`) + `Passwords` (`SHA-1`/`MD5` weak hash or plaintext) | **High** (Password-reuse risk) | Verify password has changed since breach date; enforce password-manager hygiene & MFA |
| `Email addresses` + `Names` only (e.g., marketing list leak, no credentials) | **Low–Medium** (Phishing/spam vector) | Flag mailbox for elevated spear-phishing filtering & user awareness; no emergency lockout needed |
| Unverified / Scraper-Aggregated Combo List | **Contextual Warning** | Validate whether address corresponds to a real active employee before panicking; prioritize password policy check |

---

## 3. *k*-Anonymity Password Verification (Mathematical Privacy Control)
How can a defender check whether a newly chosen password (or an authorized local dummy check in training) appears in millions of known exposed passwords **without sending the password—or even its full hash—over the network**?

1. **Compute `SHA-1(candidate)` locally**: Yields 40 uppercase hexadecimal characters (e.g., `5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8`).
2. **Split at byte/char 5**:
   - **Prefix (`5` hex chars)**: `5BAA6` ($16^5 = 1,048,576$ buckets total!).
   - **Suffix (`35` hex chars)**: `1E4C9B93F3F0682250B6CF8331B7EE68FD8` (retained strictly in local RAM!).
3. **Query Range Endpoint**: Request `https://api.pwnedpasswords.com/range/5BAA6`. Notice roughly $\frac{1}{1{,}048{,}576}$ of the entire ~800M password corpus matches *any* 5-char prefix—meaning **~700–1,000 unrelated hashes** match `5BAA6`!
4. **Local Suffix Check**: The server logs only `5BAA6` (which provides $k \approx 800$-anonymity across unrelated hashes), while the client scans returned suffixes locally to determine hit count!

```bash
# Command Type: Local processing (offline SHA-1 prefix demonstration using dummy synthetic string)
.venv/bin/python -c '
import hashlib
# Synthetic safe demonstration phrase (NEVER a real password)
digest = hashlib.sha1(b"synthetic-training-example-only").hexdigest().upper()
print("Prefix transmitted (5 hex chars):", digest[:5])
print("Suffix retained locally only    :", digest[5:])
'
```

- **What it does**: Demonstrates splitting a SHA-1 digest into a 5-character range prefix and local-only 35-character verification suffix without making network requests or touching real secrets.

---

## 4. Knowledge Check
1. **In HIBP Pwned Passwords' *k*-anonymity model, why can the remote server not reconstruct the user's password from the API request?**
   - *Answer*: Only the first 5 hex characters (20 bits) of the SHA-1 hash are sent, which collides across hundreds of distinct hashes in the database; the remaining 35 hex characters never leave the local machine.
2. **A historical 2014 marketing newsletter leak exposed `s.jones@northwind-civic.example` with `DataClasses: ["Email addresses", "Job titles"]` (no passwords). How should this be triaged?**
   - *Answer*: **Low–Medium severity (targeted phishing risk)**—route to email security teams for heightened spear-phishing awareness and filtering rather than disruptive emergency account lockouts.

---

## 5. Key Takeaways & References
- Conduct exposure assessment only for owned domains (`TXT`/`API` custody) or authorized incident response.
- Prioritize remediation by `DataClasses`, recency, active employee status, and MFA gap—never test leaked credentials on live systems.
- *k*-Anonymity range lookups prevent disclosing sensitive inputs to third-party APIs.

**References:**
- `M05-REF-08`: Have I Been Pwned API v3 & Pwned Passwords Model (https://haveibeenpwned.com/API/v3)

**Next Recommended Lesson:** [05-12: Confidence Scoring and Evidence Correlation](05-12-confidence-scoring-and-evidence-correlation.md)
