# Ethical Investigation Policy (`ETHICS.md`)

OSINT-ATLAS enforces strict legal, ethical, and safety boundaries across all lessons, tools, datasets, laboratories, and case studies.

## Core Principles

1. **Lawful Scope & Authorization**: Only examine publicly accessible information or assets for which you hold explicit written authorization (including owned lab environments).
2. **Harm Minimization & Privacy**: Never use OSINT techniques for stalking, harassment, doxxing private individuals, or exposing vulnerable persons.
3. **No Unauthorized Access**: OSINT excludes credential stuffing, brute-forcing, bypassing authentication, exploiting vulnerabilities, or accessing private non-public accounts.
4. **No Real Leaked Credentials or PII**: Educational exercises must never distribute real leaked passwords, stolen breach dumps, or private personal data.
5. **Data Minimization**: Collect only data strictly necessary for the stated intelligence requirement; redact sensitive incidental findings and respect retention limits.
6. **Evidence Integrity & Honesty**: Preserve original artifacts with cryptographic hashes (SHA-256), distinguish observed facts from analytical inferences, and communicate uncertainty transparently.
7. **Safe Documentation Fixtures**: All examples and labs must use:
   - Fictional personas and synthetic organizations.
   - RFC 2606 reserved domains (`example.com`, `example.org`, `*.test`).
   - RFC 5737 / RFC 3849 documentation IP ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`, `2001:db8::/32`).
8. **AI & Data Protection**: Local utilities must never automatically transmit collected evidence to external AI APIs.

## Responsible Disclosure

If a contributor or student accidentally discovers real-world exposed sensitive data during independent research outside OSINT-ATLAS labs, cease collection immediately and follow coordinated vulnerability disclosure practices with the asset owner or appropriate CERT/CSIRT.
