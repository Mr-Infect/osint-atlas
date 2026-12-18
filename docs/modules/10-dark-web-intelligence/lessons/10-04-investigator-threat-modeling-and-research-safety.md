# Lesson 10-04: Investigator Threat Modeling and Research Safety

**Lesson ID:** `10-04` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `02-01`, `02-08`, `10-03` | **Classification:** Certification Core (`GOSI-OBJ-02`)

## Learning Objectives
1. Build a structured Dark Web investigator threat model spanning technical, operational, psychological, and legal failure modes (`SOP-DW-01`).
2. Implement hardened VM/disposable container isolation, snapshot hygiene, script-blocking browser profiles, and controlled egress firewalls (`SOP-DW-02`).
3. Apply mandatory **Stop Conditions** and incident-escalation procedures whenever sensitive or potentially unlawful material is encountered.

---

## 1. Threat Matrix Unique to Dark Web Research

| Risk Vector | Specific Mechanism | Mandatory Defensive Control |
|---|---|---|
| **Browser / JS Zero-Days** | Malicious scripts triggering RCE or WebAssembly/SVG parser flaws inside unhardened browsers | Dedicated **Tor Browser** set to **Safest Security Level** (disables JS globally!) inside an isolated non-persistent VM |
| **Weaponized Downloads** | Trojanized PDF/ZIP/"sample dump" archives unpacking info-stealers or beacons | **Never download or open unverified actor files outside isolated REMnux/sandbox analysis (`02-09`)** |
| **Tracking & Correlation** | Cross-tab identity bleed, shared screen resolution, accidental clearnet copy-paste leak | Single-tab-per-investigation New Identity isolation; disable shared host clipboards/folders |
| **Credential Exposure** | Reusing work/personal email, password, or handle inside external portals | Zero real PII; research strictly via allowlisted read-only feeds/local cyber-range (`05-13`) |
| **Psychological & Legal Harm** | Accidental exposure to abusive/unlawful media (`CSAM`, malware payloads, live PII dumps) | **Immediate Stop Condition (`SOP-DW-15`)**: terminate session, preserve snapshot *only* if legally mandated by counsel, escalate immediately |

## 2. Compartmentalized Workspace Architecture
```
[Host OS (Trusted Work)] 
   └── Type-2 Hypervisor / Isolated VM (No Shared Clipboard / Snapshot Clean Before Every Task)
         └── Controlled Egress / Lab Internal Network -> Tor Browser ("Safest") OR Offline CLI Tools
```
- **Revert Snapshots Religiously**: Revert VM snapshots cleanly after every collection sprint so persistent cookies or dormant scripts cannot carry across cases.
- **No Actor Engagement**: OSINT-ATLAS students and analysts *never* chat with threat actors, negotiate ransoms, or join criminal forums (`10-12`, `ETHICS.md`).

## 3. References & Next Steps
- [`SOP-DW-01`](../methodologies/sop-dw-01-pre-investigation-threat-assessment.md) & [`SOP-DW-02`](../methodologies/sop-dw-02-authorized-research-environment-preparation.md).
- **Next Lesson:** [10-05: Tor Network Architecture](10-05-tor-network-architecture.md)
