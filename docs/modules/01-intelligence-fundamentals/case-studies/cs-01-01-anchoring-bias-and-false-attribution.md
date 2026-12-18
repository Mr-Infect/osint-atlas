# Case Study 01-01: Anchoring Bias and False Infrastructure Attribution (Reconstructed Educational Scenario)

- **Case Study ID**: `cs-01-01`
- **Classification**: Reconstructed educational scenario using synthetic entities (`example.org`, `203.0.113.0/24`)—clearly separated from real-world operational cases.
- **Primary Concept**: How anchoring bias, circular reporting, and ignoring low-diagnosticity indicators produce false attribution.

## 1. Background & Investigation Objective
A regional utility's security team noticed automated login probes originating from `203.0.113.44` (RFC 5737 documentation IP) and tasked a junior analyst with answering: *"Does `203.0.113.44` belong to Threat Group Cobalt-Kite (fictional), or is another explanation more plausible?"*

## 2. Available Information & Evidence
1. **E1 (Community Blog Post — `D4`)**: A 2024 blog post listed `203.0.113.44` in a table of "Cobalt-Kite C2 IPs."
2. **E2 (Three Threat Aggregator Feeds — `C3`)**: Three public IOC feeds also tagged `203.0.113.44` as Cobalt-Kite, all referencing the exact same 2024 blog post timestamp.
3. **E3 (RDAP & ASN Registry — `A1`)**: Official RIR RDAP records show `203.0.113.0/24` was reassigned in June 2025 to **BrightCloud VPS Hosting (fictional)**, an open multi-tenant cloud provider.
4. **E4 (Current Reverse DNS & TLS Cert — `A1`)**: As of December 2026, `203.0.113.44` hosts a newly issued certificate for `mail.greenvalley-bakery.example`, unrelated to Cobalt-Kite's known tooling.

## 3. Methodology Flaw (What Went Wrong Initially)
The junior analyst fell into three traps:
1. **Anchoring Bias**: Saw E1 first and assumed "Cobalt-Kite" was the default identity.
2. **Circular Reporting**: Mistook E2 (three feeds copying E1) for three independent confirmations.
3. **Stale Data Blindness**: Failed to check current RDAP/ASN reassignment (`E3`) and current service banner (`E4`).

## 4. Corrected ACH Analysis
- **H1 (Active Cobalt-Kite C2)**: **Refuted (`I`)** by E3 (IP reassigned in 2025) and E4 (unrelated retail mail server).
- **H2 (Reassigned Multi-Tenant Cloud IP / Unrelated Tenant)**: **Consistent** with E3 and E4; explains E1 as stale historical use prior to IP reallocation.
- **Confidence**: Moderate-to-High that `203.0.113.44` is **not** currently dedicated Cobalt-Kite infrastructure.
- **Intelligence Gap**: Whether the 2026 automated probes came from a compromised bakery mail server or spoofed/proxied traffic requires host-level mail logs (outside OSINT scope).

## 5. Lessons Learned & Related Lab
- Always trace threat feeds back to primary sources to detect circular reporting.
- IP addresses change tenants constantly in cloud/VPS space—timestamped RDAP and current TLS context beat static historical IOC blogs.
- Practice this exact analytical pattern in [`lab-01-01`](../labs/lab-01-01-admiralty-grading-and-ach-triage/README.md).

## 6. References
1. **A Tradecraft Primer: Structured Analytic Techniques** — US Government. URL: <https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf> (Accessed: 2026-12-16). Topic: Anchoring bias & ACH. License: US Government public domain.
2. **RFC 5737** — IETF. URL: <https://www.rfc-editor.org/rfc/rfc5737> (Accessed: 2026-12-16). Topic: Safe documentation IP block. License: IETF Trust.
