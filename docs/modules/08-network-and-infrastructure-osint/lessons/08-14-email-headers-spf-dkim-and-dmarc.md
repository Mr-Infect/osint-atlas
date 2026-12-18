# Lesson 08-14: Email Headers, SPF, DKIM, and DMARC

**Lesson ID:** `08-14` | **Estimated Study Duration:** 120 minutes | **Prerequisites:** `08-02`, `08-05` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Reconstruct physical SMTP delivery routes bottom-to-top from `RFC 5322` `.eml` `Received:` headers while isolating untrusted spoofable hops.
2. Distinguish envelope `MAIL FROM` (`Return-Path`), header `From:`, and `Reply-To` fields and diagnose display/identity impersonation cues.
3. Evaluate `SPF` (`RFC 7208`), `DKIM` (`RFC 6376`), `DMARC` (`RFC 7489`), and `ARC` (`RFC 8617`) authentication and domain alignment rules accurately.

---

## 1. SMTP Architecture & Why Header Trust Boundaries Matter
Simple Mail Transfer Protocol (`SMTP`, `RFC 5321`) predates cryptographic sender verification. Just like writing any arbitrary return address on a paper envelope, an unauthenticated SMTP client can declare any visible `From: director@org.example` string inside message headers (`RFC 5322`) unless verified by receiving Mail Transfer Agents (`MTAs`).

![SMTP SPF DKIM DMARC Flow](../assets/smtp-spf-dkim-dmarc-flow.svg)

### Core `.eml` Headers & Trust Rules
- **`Received:` Chain (Read BOTTOM to TOP!)**: Each MTA handling a message **prepends** a new `Received: from <ehlo_claim> (<real_ip>) by <receiving_mta> with ESMTPS id ...; <timestamp>` line at the **top** of the file. Therefore, the topmost hops written by *your own trusted organization's MTAs* are authentic; everything below the entry point of an untrusted external relay could have been forged before delivery!
- **Envelope `MAIL FROM` (`Return-Path`)**: Used for bounce notifications and checked by **SPF**. Hidden from casual email readers!
- **Header `From:`**: Displayed to recipients (`"Support Desk" <alerts@lookalike.test>`), evaluated by **DMARC alignment**.
- **`Reply-To:` & `Message-ID:`**: `Reply-To` redirects human replies silently; `Message-ID` embeds sender MTA domain/timestamps (helpful anomaly check when domain differs unexpectedly).

## 2. SPF, DKIM, DMARC, and ARC Mechanics
1. **SPF (`RFC 7208`)**: Domain publishes DNS `TXT` (`v=spf1 ip4:203.0.113.0/24 include:mail.example -all`). Receiving MTA validates whether the connecting TCP IP matches authorized subnets for the **envelope `MAIL FROM` domain**. *Catch:* Forwarding breaks SPF because the forwarding server's IP isn't listed on the original sender's SPF record!
2. **DKIM (`RFC 6376`)**: Sending MTA computes a SHA-256 hash of body + selected headers (`h=from:to:subject:date`) and signs it cryptographically (`DKIM-Signature: d=org.example; s=s1; b=...`). Receiver verifies the signature using the public key published at `s1._domainkey.org.example TXT`. Survives forwarding intact unless a mailing list alters message text/subjects!
3. **DMARC (`RFC 7489`)**: Bridges the visual gap! DMARC passes ONLY when **either `SPF` OR `DKIM` passes AND its domain aligns** (relaxed = shares organizational domain, e.g., `mail.org.example` matches `org.example`; strict `adkim=s`/`aspf=s` = exact match) with the visible **`From:`** domain! Without DMARC, an attacker sends `MAIL FROM: admin@attacker.test` (`SPF=pass`), signs `DKIM d=attacker.test` (`DKIM=pass`), and still sets visible `From: payroll@org.example`!
4. **ARC (`Authenticated Received Chain`, `RFC 8617`)**: Lets legitimate mailing lists and forwarders chain cryptographic authentication seals preserving initial pre-forwarding SPF/DKIM verdicts for downstream inspection.

## 3. Safe Offline `.eml` Forensics (`Local processing`)

```bash
# Local processing: parse raw .eml routing hops, timestamps & SPF/DKIM/DMARC alignment safely offline
.venv/bin/osint-eml 08-network-and-infrastructure-osint/datasets/synthetic_emails/notice_impersonation.eml
```

**Expected Output Summary:** Prints ordered bottom-to-top hop chain, pinpoints the external ingress IP (`198.51.100.77`), parses `Authentication-Results` (`spf=pass` for `notice-alerts.test` vs `From: admin@org.example -> dmarc=fail`), flags UTC clock skew or `Reply-To` mismatch, and never executes attachments or HTML scripts!

## 4. Limitations & Common Mistakes
- **Never Open Untrusted HTML/Attachments in Browser**: Analyze `.eml` files exclusively as raw text / MIME parse trees (`02-09`) inside isolated terminals.
- **Misreading `Authentication-Results:` Forgery**: An attacker can inject fake `Authentication-Results:` headers before handoff; rely only on the `Authentication-Results` block written by your **trusted receiving boundary MTA** (`authserv-id`).

## 5. Key Takeaways & References
- Trace `Received:` headers **bottom-to-top** up to your trusted perimeter, recognize why unaligned `SPF=pass`/`DKIM=pass` fails DMARC, and verify mailing-list breakage via `ARC` seals.
- IETF `RFC 5322`, `RFC 7208` (`SPF`), `RFC 6376` (`DKIM`), `RFC 7489` (`DMARC`, [https://datatracker.ietf.org/doc/html/rfc7489](https://datatracker.ietf.org/doc/html/rfc7489))
- **Next Lesson:** [08-15: Cloud Infrastructure and CDN Architecture](08-15-cloud-infrastructure-and-cdn-architecture.md)
