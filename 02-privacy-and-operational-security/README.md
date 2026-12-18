# Module 02: Privacy and Operational Security

**Module ID**: `02`  
**Estimated Study Time**: 24–30 hours (including 6 reproducible laboratories and case studies)  
**Primary GOSI Alignment**: `GOSI-OBJ-02` (Privacy and Operational Security Fundamentals), `GOSI-OBJ-01` (OSINT Methodology)  
**Primary SEC497 Alignment**: Section 1 (Managing Your Attribution, Dealing with Potential Malware, Canary Tokens, Evidence Capture)

## Module Purpose

Every query an OSINT investigator sends—whether an HTTP request, a DNS lookup, a WebRTC ICE probe, or opening a downloaded PDF—can leak identity, location, tooling, and investigative intent. Module 02 explains the internal network, browser, cryptographic, and host mechanisms behind digital exposure and teaches rigorous, threat-modeled operational security (OPSEC) without relying on "magic invisibility" myths.

## Contents

- [Learning Objectives](LEARNING_OBJECTIVES.md)
- [Prerequisites](PREREQUISITES.md)
- [Study Guide](STUDY_GUIDE.md)
- [Exam Alignment](EXAM_ALIGNMENT.md)
- [Glossary](GLOSSARY.md)
- [Module Review](MODULE_REVIEW.md)

### Lessons
1. [`02-01`: Investigator Threat Modeling](lessons/02-01-investigator-threat-modeling.md)
2. [`02-02`: Operational Security Lifecycle](lessons/02-02-operational-security-lifecycle.md)
3. [`02-03`: Digital Attribution and Exposure](lessons/02-03-digital-attribution-and-exposure.md)
4. [`02-04`: Browser Architecture and Fingerprinting](lessons/02-04-browser-architecture-and-fingerprinting.md)
5. [`02-05`: Cookies, Browser Storage, and Tracking](lessons/02-05-cookies-storage-and-tracking.md)
6. [`02-06`: DNS, IP, and WebRTC Exposure](lessons/02-06-dns-ip-and-webrtc-exposure.md)
7. [`02-07`: VPN, Proxy, and Tor Architecture](lessons/02-07-vpn-proxy-and-tor-architecture.md)
8. [`02-08`: Research Environment Isolation](lessons/02-08-research-environment-isolation.md)
9. [`02-09`: Safe Document Handling and Metadata](lessons/02-09-safe-document-handling-and-metadata.md)
10. [`02-10`: Canary Tokens and Tracking Mechanisms](lessons/02-10-canary-tokens-and-tracking-mechanisms.md)
11. [`02-11`: Encryption and Secure Evidence Storage](lessons/02-11-encryption-and-secure-evidence-storage.md)
12. [`02-12`: Research Account and Data Management](lessons/02-12-research-account-and-data-management.md)
13. [`02-13`: Professional OPSEC Workflow](lessons/02-13-professional-opsec-workflow.md)

### Hands-On Laboratories
- [`LAB-02-01`: Investigator Threat Modeling](labs/lab-02-01-investigator-threat-modeling/README.md)
- [`LAB-02-02`: Browser Exposure and Fingerprint Analysis](labs/lab-02-02-browser-exposure-and-fingerprint-analysis/README.md)
- [`LAB-02-03`: Cookies and Tracking Analysis](labs/lab-02-03-cookies-and-tracking-analysis/README.md)
- [`LAB-02-04`: DNS and WebRTC Exposure Analysis](labs/lab-02-04-dns-and-webrtc-exposure-analysis/README.md)
- [`LAB-02-05`: Document Metadata and Safe Handling](labs/lab-02-05-document-metadata-and-safe-handling/README.md)
- [`LAB-02-06`: Encrypted Evidence Management](labs/lab-02-06-encrypted-evidence-management/README.md)

### Supporting Resources
- Tool Guides (`tools/`): Firefox DevTools, Chromium DevTools, Wireshark, tcpdump, curl, dig, ExifTool, GnuPG, KeePassXC, Tor Browser, ArchiveBox, REMnux, VirtualBox, Docker
- Methodologies (`methodologies/`): Pre-Investigation OPSEC Assessment, Research Environment Preparation, Browser Exposure Assessment, Evidence Security Management
- Case Studies (`case-studies/`): `cs-02-01` (Browser Metadata Exposure), `cs-02-02` (Public Document Metadata Leakage)
- Cheat Sheets (`cheat-sheets/`): OPSEC & Exposure Mitigation Quick Reference
- Assessments: [Module 02 Question Bank](assessments/module-02-questions.json) (40+ original questions)
- References: [Module 02 Authoritative References](references/SOURCES.md)
