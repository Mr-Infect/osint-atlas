# OSINT-ATLAS Documentation Portal

**Advanced Training, Learning, and Analysis System for Open-Source Intelligence**

OSINT-ATLAS is a free, self-paced, open-source OSINT curriculum, Python toolkit, and reproducible laboratory suite built so students without commercial training budgets can develop professional investigative skills and prepare independently for the **GIAC Open Source Intelligence (GOSI)** certification.

> **Independence Notice**: OSINT-ATLAS is an independent community project and is **not** affiliated with, sponsored by, or endorsed by SANS Institute or GIAC.

## Modules Available (Phases 1–2)

- **[Module 00: Course Orientation](modules/00-course-orientation/README.md)** — Scope, ethics, low-RAM environment setup (Ubuntu, Kali, WSL2, macOS Apple Silicon, Docker), Linux/Git/Python, notebooks, and exam indexing (`4` lessons, `2` labs).
- **[Module 01: Intelligence Fundamentals](modules/01-intelligence-fundamentals/README.md)** — DIKI pyramid, intelligence lifecycle, PIRs, INT disciplines, Admiralty Code, cognitive biases, and ACH (`4` lessons, `1` lab, `1` case study).
- **[Module 02: Privacy and Operational Security](modules/02-privacy-and-operational-security/README.md)** — Threat modeling, 5-step OPSEC lifecycle, browser/cookie/DNS/WebRTC exposure, VPN/Proxy/Tor, VM/container isolation, document metadata/redaction, canary tokens, and GnuPG/KeePassXC (`13` lessons, `14` tool guides, `6` labs, `2` case studies).
- **[Module 03: Advanced Search and Discovery](modules/03-advanced-search-and-discovery/README.md)** — Search architecture, crawling/indexing, operator reference, Boolean queries, multi-engine comparison, Wayback CDX / Common Crawl WARC reconstruction, multilingual verification, RSS monitoring, and circular-reporting defense (`13` lessons, `10` tool guides, `6` labs, `2` case studies).

## Quick Verification Workflow

```bash
.venv/bin/pytest
.venv/bin/osint-validate --repo-root .
.venv/bin/osint-exam --list-stats
```
