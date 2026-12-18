# Lesson 10-17: Cybercrime Ecosystem and Economic Models

**Lesson ID:** `10-17` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `10-02`, `10-11` | **Classification:** Advanced CTI Specialization

## Learning Objectives
1. Analyze modern cybercrime labor specialization across **Cybercrime-as-a-Service (`CaaS`)**, **Initial Access Brokers (`IABs`)**, **Malware-as-a-Service (`MaaS`)**, **Ransomware-as-a-Service (`RaaS`)**, bullet-proof hosters, and cash-out mules from a purely defensive risk perspective.
2. Explain how economic division of labor fragments technical attribution across distinct groups.
3. Translate ecosystem insights into concrete organizational defense prioritization (edge VPN patching, MFA enforcement, behavioral EDR).

---

## 1. Economic Specialization in Modern Cybercrime (`Europol IOCTA`, `ENISA`)
Modern intrusion operations rarely rely on lone generalist attackers. Instead, underground markets mirror specialized software supply chains:

![Cybercrime and RaaS Ecosystem](../assets/cybercrime-and-ransomware-ecosystem.svg)

- **Initial Access Brokers (`IABs`)**: Specialize solely in discovering and monetizing unpatched perimeter appliances (`VPNs`, `Citrix`, `Exchange`), weak exposed RDP credentials, or corporate cookies harvested via commodity info-stealers—selling validated entry upstream (`no ransomware deployment required`).
- **Malware-as-a-Service (`MaaS`) & Loaders**: Subscription commodity loaders and info-stealers rented monthly to hundreds of unrelated buyers simultaneously.
- **Ransomware-as-a-Service (`RaaS`) Core vs. Affiliates**: Core developers maintain encryption tooling, negotiation portals, and leak infrastructure while recruiting independent **affiliates** (often taking 70–85% revenue splits) who execute actual intrusions—frequently working for *two or three competing RaaS brands concurrently*!

## 2. Defensive Implications for Threat Modeling
Because IABs sell access weeks before encryption occurs, defenders prioritize **choking the IAB supply chain**: enforcing phishing-resistant `MFA`, eliminating exposed edge management ports (`08-16`), monitoring vendor/partner breach disclosures (`10-19`), and rotating stale session tokens aggressively.

## 3. References & Next Steps
- Europol IOCTA & ENISA Threat Landscape Public Reports (`SOURCES.md`).
- **Next Lesson:** [10-18: Ransomware Intelligence and Extortion Ecosystems](10-18-ransomware-intelligence-and-extortion-ecosystems.md)
