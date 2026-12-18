# Lesson 05-02: Identity Selectors and Evidence Models

**Lesson ID:** `05-02` | **Estimated Duration:** 75 minutes | **Prerequisites:** `05-01`, `01-03`

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Classify queryable **identity selectors** by namespace scope, entropy, volatility, and pivot yield.
2. Distinguish **direct attribution evidence** from **indirect/circumstantial evidence** in an evidence ledger.
3. Construct a structured **Evidence Provenance Matrix** connecting selectors to raw artifacts, hashes, and verification steps.
4. Identify single-point-of-failure selector traps (e.g., relying solely on an unverified Gmail display name).

---

## 1. What Is an Identity Selector?
An **identity selector** (also called a *pivot token*) is any discrete string, token, or technical value capable of querying an index, registry, API, or local dataset to retrieve records potentially connected to an entity. In automated OSINT platforms such as SpiderFoot and Maltego, transforms operate by taking one selector type as input (`EmailAddress`) and emitting secondary selectors (`Domain`, `Username`, `Organization`).

Effective investigators distinguish between **strong selectors** (globally or namespace-constrained with cryptographic/administrative binding) and **weak selectors** (low entropy, high collision rate, unverified self-assertion).

| Selector Type | Example (Synthetic) | Entropy / Collision Risk | Authoritative Control Check |
|---|---|---|---|
| **Verified Org Email** | `e.vance@northwind-civic.example` | Low collision inside active org | Check domain DNS/MX + public org roster / PGP key |
| **Free Webmail Local-Part** | `alex.smith99@example.com` | Very high collision across services | Cannot assume same operator as `alex.smith99` elsewhere |
| **Handle / Username** | `nwc_audit_bot` | Moderate–High depending on length/uniqueness | Check reciprocal cross-links (verified website linking handle) |
| **E.164 Phone Number** | `+15550104218` | Low at single timestamp; medium across years | Verify carrier/number block vs VoIP virtual range |
| **Domain Name** | `northwind-civic.example` | Unique in DNS at query time | Check RDAP registrar, DNS `TXT`/`SPF`, TLS cert SANs |
| **PGP Key Fingerprint** | `4F8A 9C21 ...` | Negligible collision (`160-bit` SHA-1 / SHA-256 v5) | Verify signatures over canonical identity declarations (`Keybase`-style self-signed proofs) |

---

## 2. Direct vs. Indirect Attribution Evidence

A common courtroom and boardroom failure is conflating **presence of a selector** with **proof of human operation**. We categorize evidence across three tiers:

```
  Tier 1 — Cryptographic / Bidirectional Verification (Direct Technical Link)
     e.g., Official domain hosts /.well-known/security.txt signing Key K,
           and Platform X profile shows cryptographic proof signed by Key K.

  Tier 2 — Bidirectional Organizational Assertion (Direct Administrative Link)
     e.g., Official northwind-civic.example/team page links directly to
           https://code.example/northwind-dev AND profile links back cleanly.

  Tier 3 — Unverified Shared Token / Circumstantial Overlap (Indirect Evidence Only)
     e.g., Same handle string, overlapping city keyword, or recycled avatar image.
           NEVER proves attribution alone; requires independent Tier 1/2 corroboration.
```

*Caption: Only Tier 1 and verified Tier 2 bidirectional assertions resist impersonation and name/handle collision.*

### Why Bidirectional Verification Matters
Consider an attacker who creates a lookalike profile `github.com.example/northwind-exec` and writes `"CEO of northwind-civic.example"` in the bio, linking to `https://northwind-civic.example`. That is a **unidirectional claim**! Anyone can put someone else's website URL in a social bio. Verification becomes **bidirectional** only when `northwind-civic.example`—whose DNS/TLS custody is independently validated—explicitly links back to that profile, or signs an assertion with a verified institutional key.

---

## 3. Formalizing an Evidence Model (JSON Schema)
Professional analytical pipelines separate **raw collected selectors** from **attributed assertions**:

```json
{
  "observation_id": "OBS-2026-0041",
  "selector_type": "email",
  "selector_value_norm": "e.vance@northwind-civic.example",
  "source_uri": "http://127.0.0.1:8080/org",
  "collected_utc": "2026-12-17T09:15:00Z",
  "raw_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "evidence_tier": "tier2_bidirectional",
  "admiralty_grade": "B2",
  "ambiguity_notes": "Corporate domain verified via local fixture; confirm employee status currency."
}
```

Storing `raw_sha256`, `collected_utc`, `evidence_tier`, and `ambiguity_notes` ensures downstream entity resolution scripts cannot silently upgrade a low-grade `E4` forum assertion into hard fact.

---

## 4. Methodology: Selector Pivoting Without Tunnel Vision
1. **Normalize before searching**: Strip invisible Unicode characters (`ZWSP`), normalize case cleanly per protocol (`domains` are case-insensitive; email local-parts are technically case-sensitive per RFC 5321 though providers usually fold case), format phones to E.164.
2. **Score pivot safety *before* automating**: Never trigger blind recursive pivots on common surnames (`James Brown`) or generic email prefixes (`info@`, `admin@`, `support@`)—these explode graph edges into noise ("supernode explosion").
3. **Log dead ends and negative controls**: Documenting that an email selector returned *zero* verified domain records or an expired domain is critical counter-evidence when testing $H_0$.
4. **Maintain provenance per hop**: Every hop in a selector chain (`Phone -> Domain -> Org -> Officer`) degrades cumulative confidence unless independently corroborated at the destination.

```bash
# Command Type: Local processing
# Normalize and inspect candidate selectors from synthetic JSON dataset cleanly
.venv/bin/python -c '
import json, pathlib
rows = json.loads(pathlib.Path("05-digital-identity-investigations/datasets/synthetic-identities-small/identities.json").read_text())
print("Total synthetic records:", len(rows["records"]))
domains = {}
for r in rows["records"]:
    dom = r["email"].split("@")[1]
    domains[dom] = domains.get(dom, 0) + 1
print("Top domains:", sorted(domains.items(), key=lambda kv: -kv[1])[:5])
'
```

- **What it does**: Counts selector frequency across a synthetic identity file to spot high-collision domain or selector hubs before pivoting.
- **Expected output**: Record count and frequency histogram of synthetic `.example` domains.
- **Next step**: Flag high-frequency generic webmail domains (`example.com`, `example.org`) as low discrimination weight compared to boutique corporate `.example` domains.

---

## 5. Common Mistakes & Limitations
- **Trap 1 — Unidirectional Bio Trust**: Treating a link *from* an unverified social profile *to* a real company website as proof of employment.
- **Trap 2 — Supernode Collapse**: Linking two individuals because both follow or mention the same major tech brand or share a generic `@example.com` domain.
- **Trap 3 — Immutable Snapshot Fallacy**: Treating a cached 2019 corporate directory listing as proof of 2026 employment without fresh validation.

---

## 6. Knowledge Check
1. **Why does bidirectional verification prevent impersonation false positives?**
   - *Answer*: Any attacker can create a profile pointing *to* a target domain, but only someone controlling the target domain (or its verified publishing pipeline) can place an authenticated outbound link *from* the domain back to the profile.
2. **Why should generic role accounts (`admin@`, `contact@`) be excluded from automated individual entity merging?**
   - *Answer*: Role addresses are shared across teams and transferred across personnel changes over years, causing false merges ("supernode explosion") of unrelated operators.

---

## 7. Key Takeaways & References
- Classify selectors by entropy, namespace scope, and volatility before running pivots.
- Enforce bidirectional verification or cryptographic anchoring before claiming identity attribution.
- Preserve `raw_sha256`, timestamps, and Admiralty grades per evidence observation.

**References:**
- `M05-REF-01`: RFC 5322 Internet Message Format (https://datatracker.ietf.org/doc/html/rfc5322)
- `M05-REF-10`: Maltego Entity-Transform Graph Concepts (https://docs.maltego.com/)

**Next Recommended Lesson:** [05-03: Username Correlation Principles](05-03-username-correlation-principles.md)
