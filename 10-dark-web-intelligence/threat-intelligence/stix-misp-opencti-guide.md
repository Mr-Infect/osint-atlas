# Threat Intelligence Platforms: STIX 2.1, TAXII 2.1, MISP & OpenCTI Engineering

Comprehensive guide supporting Lesson `10-23` and `LAB-10-11` / `LAB-10-12`:

## 1. OASIS STIX 2.1 & TAXII 2.1 Model
- **SDOs**: `threat-actor`, `intrusion-set`, `campaign`, `malware`, `attack-pattern`, `indicator`, `observed-data`, `report`, `identity` (`--<uuid4>`).
- **SROs**: `relationship` (`uses`, `indicates`, `attributed-to`) + `sighting`.
- **TAXII 2.1 REST Flow**: `GET /taxii2/` -> `GET /<api-root>/collections/` -> `GET /<api-root>/collections/<id>/objects/?added_after=...` (`application/taxii+json;version=2.1`).

## 2. MISP vs. OpenCTI Architecture & Lightweight Local SQLite/JSON Mode (`4–8 GB RAM`)
- **MISP** (`GPLv3`/`AGPL`): Structured `Event -> Attribute/Object` sharing platform with **Warninglists**, **Galaxies** (`MITRE ATT&CK`), **Taxonomies** (`tlp`, `admiralty-scale`), and **Correlations**.
- **OpenCTI** (`Apache-2.0`): Knowledge graph built natively atop STIX 2.1 schemas backed by Elasticsearch/Neo4j/Redis workers (**heavy 8–16+ GB RAM** when deployed via full Compose).
- **Lightweight Student Mode (`osint-dw-stix`)**: Imports STIX 2.1 bundles directly into local SQLite (`events`, `sdo_nodes`, `sro_edges`, `ttl_expiry`) cleanly under `20 MB RAM` (`LAB-10-12`).
