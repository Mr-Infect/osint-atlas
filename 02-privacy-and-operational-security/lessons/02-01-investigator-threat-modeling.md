# Lesson 02-01: Investigator Threat Modeling

- **Lesson ID**: `02-01`
- **Estimated Study Duration**: 120 minutes
- **Prerequisites**: [Module 01](../../01-intelligence-fundamentals/README.md)

## 1. What Threat Modeling Is and Why It Exists

Threat modeling is the structured engineering process of asking four fundamental questions before executing an operation:
1. **What are we protecting?** (Critical assets: investigator identity, employer identity, investigative interest/selectors, raw collected evidence, host workstations, and source relationships.)
2. **Who could observe, disrupt, or retaliate against us, and with what capabilities?** (Adversary profiles.)
3. **Where can information leak or controls fail?** (Exposure surfaces and attack vectors.)
4. **Which proportionate countermeasures reduce residual risk to an acceptable threshold?**

Without threat modeling, investigators fall into two opposite failures: **under-protection** (browsing an adversary's site directly from a corporate IP address with personal cookies intact) or **counterproductive paranoia** (attempting to route bulk public API scraping through Tor, triggering constant CAPTCHAs, breaking tooling, and wasting days when a standard cloud research VM or passive cache was appropriate).

## 2. Internal Working Principles & Architecture

Every threat model maps **Assets**, **Adversaries**, **Observables (Telemetry)**, and **Mitigations** into an explicit risk matrix:

```mermaid
flowchart LR
    A["Protected Assets (Identity, Org, Intent, Evidence)"] --> B["Exposure Channels (IP, DNS, HTTP, TLS, Behavior, Host)"]
    C["Adversary Capabilities (Target Server Logs, ISP, Platform Telemetry)"] --> B
    B --> D{"Residual Risk Acceptable?"}
    D -- No --> E["Apply Tiered Countermeasures (Passive Cache / VPN / Tor / VM / Redaction)"]
    D -- Yes --> F["Document Approved Posture & Proceed"]
    E --> D
```
*Caption: Threat-Driven Operational Security Decision Loop (original diagram).*

### Critical Distinction: Privacy vs. Anonymity
A foundational error in OSINT OPSEC is treating **privacy** and **anonymity** as synonyms:
- **Privacy (Confidentiality & Data Minimization)** means hiding *what* you are communicating or storing (e.g., TLS encrypting HTTP payloads, GnuPG encrypting evidence at rest, DoH encrypting DNS payloads). Even under strong TLS, the remote website and your ISP still see *who* is talking to *whom* at the IP/SNI layer.
- **Anonymity (Unlinkability within an Anonymity Set)** means hiding *who* is acting so your activity cannot be linked to your real identity or across unrelated sessions. Even if traffic is unencrypted HTTP, an observer cannot trivially attribute it if it merges into a large, uniform anonymity set—whereas a single distinct browser font list or unique behavioral habit can de-anonymize a user inside a Tor exit session!

**Why No Single Tool Guarantees Complete Anonymity**: A VPN hides your home IP from the destination site, *not* from the VPN provider or browser fingerprinting. Tor hides your IP from both the guard/exit and destination, *not* from account-level correlation if you log into a personal account, nor from timing correlation by a global passive observer. True OPSEC is always **defense in depth aligned to a realistic threat model**.

## 3. Tiered Adversary Capability Profiles in OSINT

| Tier | Typical Adversary | Realistic Observational Capabilities | Proportional OSINT Posture |
|---|---|---|---|
| **Tier 1: Routine / Automated** | Corporate websites, ad-tech trackers, generic SaaS analytics | Standard HTTP access logs, cookies, basic JS fingerprinting, CDN WAF telemetry | Dedicated research browser profile, tracker blocking, passive search caches first |
| **Tier 2: Alert / Technical Target** | Scam operators, cybercriminal infrastructure, activist/counter-intelligence targets | Full origin server logs, canary tokens, TLS JA3/JA4 fingerprints, active phishing/malware payloads, DNS query logs on authoritative NS | Isolated research VM, non-attributable egress (VPN/Tor), `--network=none` document triage, no direct links clicked on host |
| **Tier 3: Institutional / ISP / Nation-State** | Telecom/ISP interceptors, state intelligence services, major platform trust-and-safety teams | NetFlow/BGP telemetry, cross-platform graph correlation, phone/device ID linkage, subpoena/MLAT power | Strict legal authorization, physical/VM hardware separation, Tor Browser (Safer/Safest), zero cross-account contamination, formal legal counsel review |

## 4. Professional Applications & Manual Methodology

Before launching any OSINT collection:
1. **Define the Investigation Asset List**: List *specifically* what must stay secret. In corporate due diligence, disclosing *that your company is researching Acquisition Target X* before closing can move stock prices or violate NDAs even if your personal name is hidden.
2. **Map Target Control Over Sources**: Does the subject control the server you are querying?
   - Querying **WHOIS/RDAP** or **Wayback Machine** touches third-party infrastructure (lower direct target alerting, though third parties log queries).
   - Fetching `https://target-subject.example/report.pdf` hits the target's own HTTP server and authoritative DNS nameservers directly.
3. **Evaluate Passive Alternatives First**: Can the requirement be answered via cached search results, Certificate Transparency mirrors, or archived snapshots before touching target infrastructure?
4. **Select the Minimum Necessary OPSEC Tier** and document it in `00-scope-and-opsec.md`.

## 5. Tool Selection, Commands & Output Interpretation

OSINT-ATLAS includes an offline threat-model and OPSEC checklist generator (`osint-opsec`, backed by `tools/osint_atlas/opsec_checklist.py`) to standardize pre-investigation risk scoring.

```bash
# Label: Local processing | Read-only
# Generates a tailored OPSEC posture checklist for a Tier-2 target investigation
.venv/bin/osint-opsec --case-id "CASE-2026-TM-01" --adversary-tier 2 --collection-mode active-web --handles-untrusted-docs
```

Expected output highlights mandatory controls matched to the inputs:
- Required isolation (`Type-2 VM or ephemeral container`)
- Network posture (`Non-attributable egress + DNS isolation`)
- Document handling (`--network=none static inspection before opening`)
- Prohibited actions (`Do not use corporate IP or personal browser profile`).

## 6. Common Mistakes, Limitations & Troubleshooting

- **Mistake 1: Threat-modeling the wrong adversary.** Journalists researching corporate fraud often obsess over nation-state zero-days while accidentally leaving their real employer's office IP address in a PDF download log or logging into a research account from their home Wi-Fi.
- **Mistake 2: Ignoring "investigative intent" as an asset.** Even with a VPN, querying obscure internal-looking subdomains on an organization's authoritative DNS server reveals *that someone is actively investigating those exact hostnames*.
- **Limitation**: A threat model is a snapshot in time. If you discover mid-case that a seemingly benign vendor domain actually hosts active exploit kits or canary tokens, escalate immediately from Tier 1 to Tier 2/3.

## 7. Ethical & Legal Boundaries

Threat modeling guides **defensive risk reduction** for lawful OSINT—it must never be used to facilitate unlawful intrusion, evade valid legal process, or target private individuals for harassment (`ETHICS.md`).

## 8. Practical Laboratory & Knowledge Checks

Complete [`LAB-02-01`: Investigator Threat Modeling](../labs/lab-02-01-investigator-threat-modeling/README.md) to evaluate a realistic multi-vector scenario and generate a verified threat model.

**Knowledge Check**:
1. Explain the exact technical difference between **privacy** and **anonymity** when visiting an HTTPS website over a direct residential ISP connection.
2. Why does querying an authoritative nameserver directly carry higher exposure than querying a third-party Certificate Transparency log?
3. What asset besides your personal name can leak if you research a company ahead of a confidential M&A deal from a corporate VPN?

## 9. Certification Alignment & References

- **GOSI Alignment**: `GOSI-OBJ-02` (Identify confidentiality and integrity risks while performing OSINT investigations).
- **References**:
  1. NIST SP 800-53 Rev. 5 (<https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final>, accessed 2026-12-16; Risk & security controls; US Government public domain).
  2. Berkeley Protocol on Digital Open Source Investigations (<https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source>, accessed 2026-12-16; Investigator safety & risk assessment; Public institutional publication).

**Next Lesson**: [`02-02`: Operational Security Lifecycle](02-02-operational-security-lifecycle.md)
