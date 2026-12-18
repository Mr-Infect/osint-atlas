# Lesson 10-23: STIX 2.1, TAXII 2.1, MISP, and OpenCTI Integration

**Lesson ID:** `10-23` | **Estimated Study Duration:** 110 minutes | **Prerequisites:** `10-22` | **Classification:** Advanced Engineering Specialization

## Learning Objectives
1. Engineer compliant **OASIS STIX 2.1** JSON bundles uniting **Domain Objects (`SDOs`)**, **Cyber-observable Objects (`SCOs`)**, **Relationship Objects (`SROs`)**, `confidence`, and **Traffic Light Protocol (`TLP`) marking-definitions**.
2. Explain **TAXII 2.1 (`RFC`/OASIS)** REST API transport (**API Roots**, **Collections**, **Pagination**, **`added_after` polling**).
3. Operate both **MISP** (`Events`, `Attributes`, `Galaxies`, `Warninglists`, `Sightings`) and **OpenCTI** (STIX 2.1 Knowledge Graph, Connectors) conceptual models—plus run OSINT-ATLAS's lightweight zero-RAM **SQLite/JSON TIP alternative**.

---

## 1. OASIS STIX 2.1 & TAXII 2.1 Engineering Architecture
**STIX 2.1** standardizes machine-readable CTI exchange as typed JSON graphs wrapped inside a `bundle` container (`spec_version: "2.1"`):

![STIX 2.1 and OpenCTI Graph](../assets/stix21-and-opencti-graph.svg)

| Object Category | Core Types | Required Fields & Graph Semantics |
|---|---|---|
| **STIX Domain Objects (`SDO`)** | `threat-actor`, `intrusion-set`, `campaign`, `malware`, `attack-pattern`, `indicator`, `observed-data`, `report`, `identity` | Deterministic UUIDv4/v5 IDs (`indicator--<uuid>`), `created`, `modified`, `confidence` (`0–100`), `pattern` (`[domain-name:value = 'bad.test']`) |
| **STIX Cyber-observable (`SCO`)** | `ipv4-addr`, `domain-name`, `file` (`hashes`), `email-message`, `x509-certificate` | Raw observed protocol artifacts decoupled cleanly from analytic judgments |
| **Relationship Objects (`SRO`)** | `relationship` (`uses`, `indicates`, `attributed-to`, `targets`), `sighting` | Directed graph edges binding `source_ref` -> `target_ref` cleanly across platforms |
| **Marking Definitions** | `TLP:CLEAR`, `TLP:GREEN`, `TLP:AMBER`, `TLP:RED` | Mandatory data-handling and dissemination boundaries (`object_marking_refs`) |

**TAXII 2.1** exchanges STIX bundles synchronously over HTTPS REST (`Accept: application/taxii+json;version=2.1`) via **Discovery (`/taxii2/`) -> API Roots -> Collections (`/collections/<id>/objects/?added_after=...`)** with explicit cursor pagination!

## 2. MISP vs. OpenCTI & Lightweight Low-RAM Alternative (`4–8 GB RAM`)
- **MISP**: Event-centric sharing (`Event -> Attributes + Objects`) backed by authoritative **Warninglists** (automatically downranking Google DNS `8.8.8.8`, RFC 5737 `198.51.100.0/24`, and CDN domains so false positives don't hit SIEM blocks!), **Galaxies** (`MITRE ATT&CK` tags), and `Sightings` expiration!
- **OpenCTI**: Built natively on a **STIX 2.1 Knowledge Graph** (`entities + relationships + connectors` feeding Elastic/Neo4j/MinIO). Running full Docker OpenCTI stacks demands 8–16+ GB RAM; students on `4–8 GB` hardware execute complete STIX validation and SQLite TIP correlation directly via `.venv/bin/osint-dw-stix`!

```bash
# Local processing: generate & schema-validate STIX 2.1 bundle cleanly in pure Python
.venv/bin/osint-dw-stix validate 10-dark-web-intelligence/datasets/synthetic_stix_bundle.json
```

## 3. References & Next Steps
- OASIS STIX 2.1 ([https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html](https://docs.oasis-open.org/cti/stix/v2.1/stix-v2.1.html)), MISP Docs & OpenCTI Docs (`SOURCES.md`).
- **Next Lesson:** [10-24: Cryptocurrency and Blockchain Fundamentals](10-24-cryptocurrency-and-blockchain-fundamentals.md)
