# Lesson 10-13: Dark Web Search and Source Discovery Methodology

**Lesson ID:** `10-13` | **Estimated Study Duration:** 75 minutes | **Prerequisites:** `03-01`, `10-08`, `10-12` | **Classification:** Certification-Supporting

## Learning Objectives
1. Explain why conventional search-engine crawling breaks across `.onion` / `.i2p` services (**link decay**, ephemeral uptime, DNS-free discovery, anti-crawler CAPTCHAs).
2. Cross-reference historical snapshots, duplicate mirrors, and PGP keys to detect phishing clones masquerading as authentic public-interest endpoints.
3. Conduct structured synthetic discovery inside OSINT-ATLAS's isolated Cyber Range search index (`LAB-10-04`).

---

## 1. Why Darknet Search Indexes Fail Compared to Surface Engines
- **No Global DNS Zone Discovery**: Crawlers cannot inspect `.onion` CT logs or TLD zone files because Ed25519 onion keys require prior link discovery.
- **Extreme Link Decay (`Half-Life Measured in Weeks`)**: Relocated services, law-enforcement disruptions, and intermittent server downtime cause 50–80% of listed onion links in static directories to time out cleanly.
- **Mirror Phishing & Impersonation**: Clone operators duplicate popular search indexes and swap PGP blocks or Bitcoin addresses silently—making cryptographic verification (`10-16`) against trusted historical anchors vital before trusting *any* mirror URL!

## 2. Local Cyber Range Discovery (`Local processing`)

```bash
# Local processing: search simulated dark web index offline via safe collector CLI
.venv/bin/osint-dw-collect --source 10-dark-web-intelligence/cyber-range/datasets/search_index.json --query "riverwatch"
```

## 3. References & Next Steps
- [`10-dark-web-intelligence/cyber-range/`](../cyber-range/README.md) (`Service 2 — Fictional Search Index`).
- **Next Lesson:** [10-14: Forum and Ecosystem Intelligence Analysis](10-14-forum-and-ecosystem-intelligence-analysis.md)
