# Case Study CS-08-03: Email Header Forensics and Alignment Deception

**Case ID:** `CS-08-03` | **Status:** Educational Synthetic Scenario | **Related Lessons:** `08-02`, `08-14`, `02-09`

## 1. Background & Intelligence Requirements
Two `.eml` files reached `analyst@org.example`: (`A`) a high-urgency credential policy prompt (`notice_impersonation.eml`) showing `"Compliance Office" <compliance@org.example>` and (`B`) a partner mailing-list digest (`legitimate_forwarded.eml`) showing `spf=softfail`.
- **PIR**: Determine whether Message A represents legitimate internal compliance communication, evaluate spoof mechanics, and distinguish why Message B's `spf=softfail` does NOT indicate malicious spoofing.

## 2. Methodology & Offline Tooling (`Local processing`)
- Preserved raw `.eml` hashes (`osint-hash`), never opening HTML/attachments in a browser.
- Evaluated routing hops, timestamps, `From`/`Return-Path`/`Reply-To`, and authentication headers with `.venv/bin/osint-eml`.

## 3. Evidence & Technical Reasoning
- **Message A (`notice_impersonation.eml`)**:
  - Bottom-to-top `Received:` reconstruction terminates external ingress at **`mailer.notice-alerts.test ([192.0.2.77])`**, NOT an internal `org.example` relay.
  - Hop 1 (`10.99.99.5` @ `16:00:00Z`) precedes Hop 2 (`14:05:05Z`), exposing a **6,895-second backward time jump** characteristic of a pre-boundary forged or severely skewed header.
  - Both `spf=pass` (`Return-Path: bounce@notice-alerts.test`) and `dkim=pass` (`d=notice-alerts.test`) pass technically for the sender's infrastructure—yet **neither aligns** with visible `From: compliance@org.example`, causing `DMARC=fail (p=REJECT)` and mismatching `Reply-To: verify-desk@notice-alerts.test`.
- **Message B (`legitimate_forwarded.eml`)**:
  - `spf=softfail` occurred legitimately because mailing-list forwarder `fwd.partner-list.example.net ([203.0.113.25])` lacks authorization in `civic-partner.example`'s original SPF record.
  - However, **`dkim=pass`** (`d=civic-partner.example`) survived intact and **aligns** with `From: updates@civic-partner.example` alongside `arc=pass`, yielding valid **`DMARC=pass`**.

## 4. Findings, Confidence & Limitations
- **Finding 1 (`High Confidence`)**: Message A is domain impersonation exploiting `SPF`/`DKIM` validity on an unrelated domain (`notice-alerts.test`) paired with `Reply-To` redirection and spoofed internal hop headers; enforce boundary `DMARC p=reject`.
- **Finding 2 (`High Confidence`)**: Message B is authentic forwarded list traffic; blocking emails solely on isolated `SPF=softfail` breaks legitimate forwarding.

## 5. Lessons Learned & References
- Never interpret `spf=pass` or `dkim=pass` without checking **identifier alignment** against `RFC 5322 From:`, and always halt trust tracing at your own receiving MTA boundary.
- IETF `RFC 5322`, `RFC 7208` (`SPF`), `RFC 6376` (`DKIM`), `RFC 7489` (`DMARC`), `RFC 8617` (`ARC`).
