# Module 08 — Network and Infrastructure OSINT

**Module ID:** `M08` | **License:** CC BY-SA 4.0 (`LICENSE-CONTENT`) | **Estimated Study Time:** 30–38 hours

Network and Infrastructure OSINT examines the technical foundations beneath domains, IP prefixes, Autonomous Systems, TLS certificates, electronic mail routing, cloud hosting, and Content Delivery Networks (CDNs). In inexperienced hands, infrastructure analysis produces high-confidence **false attribution**: concluding that two unrelated organizations share an owner because they sit behind the same CDN anycast IP, share a multi-tenant TLS Subject Alternative Name (SAN) certificate, or rely on the same managed DNS provider.

Module 08 builds rigorous first-principles fluency from OSI/TCP-IP packet layers, binary IPv4/IPv6 CIDR subnetting math, recursive/authoritative DNS and DNSSEC cryptographic validation, RDAP/RIR IP allocations (`ARIN`, `RIPE NCC`, `APNIC`, `LACNIC`, `AFRINIC`), BGP routing (`AS_PATH`, transit vs peering, `RouteViews`, `RIPE RIS`, `RPKI` Route Origin Validation), X.509 chains and Certificate Transparency (`RFC 6962`/`9162` Merkle trees), HTTP/web technology fingerprinting, RFC 5322/6376/7208/7489 email authentication (`SPF`, `DKIM`, `DMARC`, `ARC`), CDN/cloud multi-tenancy architecture, and confidence-calibrated infrastructure graphing.

> **Ethical, Legal & Scope Boundary:** All commands distinguish **Passive collection** (archives, RDAP, CT logs, passive DNS), **Direct network interaction** (live DNS queries, TLS handshakes, HTTP GETs), **Authorized asset assessment**, and **Local laboratory activity**. Examples exclusively use reserved domains (`example.com`, `example.org`, `example.net`, `*.test`) and RFC 5737 / RFC 3849 documentation IP ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/32`). OSINT-ATLAS strictly prohibits port/vulnerability scanning without written scope authorization, origin-bypass techniques against third-party CDNs, stealth reconnaissance, and live BGP manipulation.

## Module Structure

| Component | Target Files | Quick Links |
|---|---|---|
| Core Guides | Objectives, prerequisites, study guide, GOSI alignment, glossary, review | [LEARNING_OBJECTIVES.md](LEARNING_OBJECTIVES.md), [STUDY_GUIDE.md](STUDY_GUIDE.md), [EXAM_ALIGNMENT.md](EXAM_ALIGNMENT.md), [GLOSSARY.md](GLOSSARY.md), [MODULE_REVIEW.md](MODULE_REVIEW.md) |
| Lessons (18) | IP/DNS/Registries (`08-01`–`08-08`), BGP/TLS/CT/Subdomains (`08-09`–`08-12`), HTTP/Email/Cloud/CTI (`08-13`–`08-18`) | [08-01: Infrastructure Fundamentals](lessons/08-01-infrastructure-intelligence-fundamentals.md) |
| Tool Guides (27) | `dig`, `nslookup`, `host`, `whois`, `rdap`, `openssl`, `curl`, `wireshark`, `tcpdump`, `ripestat`, `bgpview`, `routeviews`, `ripe-ris`, `crtsh`, `amass`, `subfinder`, `dnsx`, `shodan`, `censys`, `urlscan`, `virustotal`, `wappalyzer`, `dnspython`, `ipaddress`, `cryptography`, `email`, `networkx` | [tools/dig.md](tools/dig.md) |
| SOPs & Cheat Sheet | 6 reusable SOP decision trees + CIDR/DNS/X.509/SMTP formula reference | [SOPs](methodologies/authorized-infrastructure-inventory.md), [Cheat Sheet](cheat-sheets/network-infra-cheatsheet.md) |
| Laboratories (8) | IP/CIDR, Local DNS, Historical DNS/RDAP, ASN/BGP/RPKI, OpenSSL X.509, CT Log Correlation, `.eml` Forensics, Org Exposure Assessment | [LAB-08-01](labs/lab-08-01-ip-addressing-and-infrastructure-mapping/README.md) .. [LAB-08-08](labs/lab-08-08-authorized-organizational-exposure-assessment/README.md) |
| Case Studies (3) | Shared hosting false attribution, certificate & DNS correlation, email authentication & impersonation | [cs-08-01](case-studies/cs-08-01-shared-hosting-false-attribution.md) |
| Assessment | 60 original M08 questions (`CIDR`, `DNSSEC`, `RDAP`, `BGP/RPKI`, `X.509/CT`, `SPF/DKIM/DMARC`, `Cloud/CDN`) | [module-08-questions.json](assessments/module-08-questions.json) |
