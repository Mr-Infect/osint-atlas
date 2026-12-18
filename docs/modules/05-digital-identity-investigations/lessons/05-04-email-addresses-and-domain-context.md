# Lesson 05-04: Email Addresses and Domain Context

**Lesson ID:** `05-04` | **Estimated Duration:** 80 minutes | **Prerequisites:** `05-02`, Module 04 (`04-12`), Module 08 concepts overview (`DNS`/`MX`)

---

## Learning Objectives
By the end of this lesson, you will be able to:
1. Decompose an RFC 5322 email address (`display-name`, `local-part`, `domain`) and normalize **sub-addressing (`+` tags)** and provider dot-insensitivity rules accurately.
2. Evaluate **domain context** (`consumer webmail`, `custom corporate domain`, `disposable/throwaway domain`, `role account`) to weight attribution value.
3. Explain why an unauthenticated `From:` header proves zero identity and how `SPF`, `DKIM`, and `DMARC` establish mail provenance in raw `.eml` headers.
4. Distinguish **mailbox technical existence** from **real-world operator ownership** and avoid noisy SMTP probing on external servers.

---

## 1. Anatomy of an Email Address (RFC 5322 & RFC 5321)
An email address consists of:
```
  "Morgan Ellis (Compliance)" <morgan.ellis+vendor2026@northwind-civic.example>
   \________________________/  \__________/ \________/ \______________________/
     Unverified Display Name    Local-Part   Sub-tag       DNS Domain Part
```

- **Display Name (`"Morgan Ellis"`)**: Completely unauthenticated free text chosen by the sender. Impersonators routinely set `"CEO Morgan Ellis <random442@throwaway.example>"` hoping recipients inspect only the display name.
- **Local-Part (`morgan.ellis+vendor2026`)**: Interpreted strictly by the receiving mail domain's server policy:
  - **RFC 5233 Sub-addressing (`+tag`)**: Mail providers supporting Sieve/plus-addressing deliver `user+tag@domain.example` to `user@domain.example`. Analysts strip `+tag` during canonical comparison while *retaining* the exact original tag—tags often document which service originally exposed or leaked the address!
  - **Provider-specific dot-insensitivity**: Some major webmail systems ignore `.` characters in the local-part (`j.doe@` == `jdoe@`), while *other* enterprise servers treat them as two completely distinct employees! Never strip dots blindly across unknown corporate domains without verifying provider behavior.
- **Domain Part (`northwind-civic.example`)**: Resolved via DNS (`MX` records, or `A`/`AAAA` fallback per RFC 5321). Subject to ICANN/registrar ownership, TLS certificate records, and corporate mail authentication policies.

---

## 2. Domain Context Classification Matrix
Before scoring an email address match, classify the **domain tier**:

| Domain Tier | Synthetic Example | Attribution Implications |
|---|---|---|
| **Corporate / Institutional Domain** | `e.vance@northwind-civic.example` | Strong organizational affiliation *at the time emails were sent/received*, assuming domain DNS/MX custody is verified. Reassignable upon employee turnover. |
| **Major Free Webmail Provider** | `e.vance99@example.com` | Anyone worldwide can register free accounts; zero organizational proof even if local-part reads `ceo.northwind@`. |
| **Disposable / Temporary Inbox** | `x9k2p@tempmail.example` | Public shared or ephemeral inboxes often readable by multiple strangers; high impersonation/bot/fraud risk. |
| **Privacy Relay / Alias Service** | `random-7b2f@relay.example` | Generated deliberately to compartmentalize user tracking; correlations across distinct aliases cannot be guessed from the local-part. |
| **Internationalized Domain (IDN / Punycode)** | `xn--nrthwind-civic-s9a.example` | Homograph lookalike risk! Always decode/inspect Punycode (`idna`) to detect Cyrillic/Greek homoglyph impersonation (`а` vs `a`). |

---

## 3. Verifying Mail Provenance via Authentication Headers (Not Blind Probing)
Never attempt raw SMTP `VRFY`/`EXPN`/`RCPT TO` enumeration against third-party mail servers—it is routinely blocked, generates security alerts, can trigger IP blocklisting, and violates non-intrusive collection ethics. Instead, analyze **domain DNS/DMARC posture** and **inbound `.eml` authentication headers**:

1. **SPF (`Sender Policy Framework`)**: Lists authorized sending IP ranges for the `MAIL FROM` (envelope sender) domain.
2. **DKIM (`DomainKeys Identified Mail`)**: Cryptographic signature binding selected headers and body to a signing domain's public key in DNS (`selector._domainkey.domain`). Crucial fact: an attacker cannot forge a passing DKIM signature for `northwind-civic.example` without its private key.
3. **DMARC (`Domain-based Message Authentication, Reporting, and Conformance`)**: Enforces **alignment** between the visible `From:` domain and the authenticated SPF/DKIM domain (`p=reject` / `p=quarantine` / `p=none`). Lookalike phishing domains can pass SPF/DKIM for *their own* fraudulent domain while visually mimicking a target company!

```bash
# Command Type: Local processing
# Safely parse raw local .eml headers with Python's standard email package
.venv/bin/python -c '
import email, email.utils
from email import policy

raw = b"""From: "Billing Desk" <spoof@lookalike-northwind.example>
Reply-To: attacker-box@tempmail.example
Authentication-Results: mx.defender.example;
       dkim=pass header.d=lookalike-northwind.example;
       spf=pass smtp.mailfrom=lookalike-northwind.example;
       dmarc=fail (p=NONE) header.from=northwind-civic.example
Subject: Urgent Invoice
"""
msg = email.message_from_bytes(raw, policy=policy.default)
name, addr = email.utils.parseaddr(msg["From"])
print("Display Name:", repr(name))
print("Envelope/Header Email:", addr)
print("Reply-To:", msg["Reply-To"])
print("Auth Results:", " ".join(msg["Authentication-Results"].split()))
'
```

- **What it does**: Parses `From`, `Reply-To`, and `Authentication-Results` cleanly without executing HTML or triggering external images.
- **Expected output**: Shows lookalike DKIM domain (`lookalike-northwind.example`), misaligned Reply-To (`tempmail.example`), and `dmarc=fail` against the claimed brand.

---

## 4. Email Canonicalization Pitfalls in Entity Resolution
When matching two email strings in Python or SQL:
1. Parse with `email.utils.parseaddr()` first to discard untrusted display names.
2. Lowercase the domain part unconditionally and convert IDNs to normalized ASCII Punycode (`domain.encode("idna").decode("ascii")`).
3. Normalize sub-address tags (`local.split("+", 1)[0]`) into a *separate* column `email_canonical`, keeping `email_raw` untouched for forensic auditability.
4. Compute **Gravatar/Avatar MD5 or SHA-256 hash notes cautiously**: Older services exposed `MD5(lowercase(email))` in public URLs, allowing offline check against a known candidate list (`O(N)` locally), though many modern systems now salt or disable email-derived hashes for privacy.

---

## 5. Knowledge Check
1. **Why can a phishing email show `spf=pass` and `dkim=pass` yet still be an impersonation attack?**
   - *Answer*: Attackers register a lookalike domain (`lookalike-brand.example`), publish valid SPF and DKIM keys for *their own* lookalike domain, and set a misleading display name—so authentication passes technically for the lookalike domain, not the real target domain.
2. **Why should `+tag` stripping create a derived column rather than overwriting the raw email field?**
   - *Answer*: Overwriting destroys forensic provenance (`+vendor2026` proves *which* source disclosed the address), and not every local server implements `+` as a sub-address delimiter.

---

## 6. Key Takeaways & References
- Separate untrusted display names from authenticated domains (`SPF`/`DKIM`/`DMARC` + Punycode inspection).
- Weight organizational domains above free webmail or disposable domains in attribution models.
- Never run unauthorized SMTP enumeration against external third-party mail infrastructure.

**References:**
- `M05-REF-01`: RFC 5322 Internet Message Format (https://datatracker.ietf.org/doc/html/rfc5322)
- `M05-REF-02`: RFC 5233 Sieve Subaddress Extension (https://datatracker.ietf.org/doc/html/rfc5233)

**Next Recommended Lesson:** [05-05: Telephone Numbering and Verification](05-05-telephone-numbering-and-verification.md)
