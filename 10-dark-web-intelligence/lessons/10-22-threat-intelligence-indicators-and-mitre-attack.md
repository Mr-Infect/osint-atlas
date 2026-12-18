# Lesson 10-22: Threat Intelligence Indicators and MITRE ATT&CK

**Lesson ID:** `10-22` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `10-20`, `10-21` | **Classification:** Advanced CTI Specialization

## Learning Objectives
1. Categorize **Tactical**, **Operational**, **Strategic**, and **Technical** threat intelligence across audiences.
2. Contrast fragile atomic **Indicators of Compromise (`IOCs`)** against durable **Indicators of Attack (`IOAs`)** and **Tactics, Techniques, and Procedures (`TTPs`)** along the *Pyramid of Pain*.
3. Map public cybercrime and ransomware advisories cleanly to **MITRE ATT&CK** (`Tactics`, `Techniques`, `Sub-techniques`, `Groups`, `Software`, `Mitigations`) using `osint-dw-ioc`.

---

## 1. Strategic vs. Tactical CTI & the Pyramid of Pain
David Bianco's **Pyramid of Pain** explains why Dark Web OSINT analysts must extract *behaviors (`TTPs`)* alongside bare IPs/hashes:
- **Hashes & Single IP Addresses (`Trivial to Swap`)**: Threat actors recompile binaries or rotate cloud servers in seconds (`08-17`).
- **Domain Names & Infrastructure Patterns (`Moderate`)**: Still rotatable via automated registrars.
- **Tools & Behavioral TTPs (`Hard/Tough to Change`)**: Adversaries rely deeply on habitual initial-access vectors (`T1190` Exploit Public-Facing App), credential abuse (`T1078` Valid Accounts), and encryption impact (`T1486`).

## 2. MITRE ATT&CK Defensive Architecture (`v15` / `v16` Data Model)
Each ATT&CK matrix structures adversary activity into:
- **Tactics (`TAxxxx`)**: *Why* the adversary acts (e.g., `TA0001` Initial Access, `TA0040` Impact).
- **Techniques & Sub-techniques (`Txxxx.xxx`)**: *How* the adversary executes behavior (e.g., `T1566.002` Spearphishing Link, `T1486` Data Encrypted for Impact), linked directly to **Defensive Mitigations (`Mxxxx`)** and **Detection Data Sources**.

## 3. Safe Indicator Extraction & Defanging (`Local processing`)

```bash
# Local processing: extract & defang IPs, domains, hashes & ATT&CK IDs cleanly from text
.venv/bin/osint-dw-ioc 10-dark-web-intelligence/datasets/synthetic_advisories.json
```

*Defanging Discipline:* Always format extracted domains/URLs in human CTI bulletins safely (`hxxps://portal[.]org[.]example`, `198[.]51[.]100[.]42`) so readers never click live malicious endpoints accidentally!

## 4. References & Next Steps
- MITRE ATT&CK Enterprise Matrix & `attack-stix-data` ([https://attack.mitre.org/](https://attack.mitre.org/)).
- **Next Lesson:** [10-23: STIX, TAXII, MISP, and OpenCTI Integration](10-23-stix-taxii-misp-and-opencti-integration.md)
