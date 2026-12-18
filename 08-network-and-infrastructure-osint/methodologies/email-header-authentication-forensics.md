# SOP 08-05 — Email Header & Authentication Forensics

**Purpose:** Safely analyze exported `.eml` MIME files offline (`Local processing`) to trace physical SMTP routing hops, evaluate `SPF`/`DKIM`/`DMARC`/`ARC` cryptography, and identify impersonation or header tampering without opening unsafe HTML attachments.

```mermaid
flowchart TD
    EML["Preserve Raw .eml Bytes + SHA-256"] --> RH["Extract & Reverse Received: Headers (Bottom -> Top)"]
    RH --> TB["Mark Trust Boundary (Own Receiving MTA)"]
    TB --> AUTH["Audit Authentication-Results: SPF, DKIM (d=/s=), DMARC Alignment"]
    AUTH --> SKEW["Check Timestamp Jumps, Spoofed Reply-To / Lookalike From Domains"]
    SKEW --> RPT["Assign Confidence & Preserve Unmodified .eml"]
```

## Decision Rules

1. **Never Trust Above the Boundary**: Any `Received:` or `Authentication-Results:` header appearing *below* (earlier than) the boundary of an external untrusted MTA could have been fabricated prior to handoff.
2. **Alignment Over Isolated Pass**: `SPF=pass` + `DKIM=pass` still indicates spoofing risk if the aligned domain (`bounce.attacker.test`) does not match the visible `From:` (`security@org.example`).
3. **Check Timezone & Message-ID Artifacts**: Evaluate UTC normalized hop deltas, internal private relay IPs (`10.x` / `192.168.x`), and `Reply-To` mismatches carefully.
