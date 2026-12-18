# Tool Guide: `OpenCTI` (Open Cyber Threat Intelligence Platform)

- **Official Documentation**: [OpenCTI Official Docs](https://docs.opencti.io/) | **License**: Apache-2.0 | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` / `Enterprise CTI Hub`.

## Architecture & Resource Limits
Built natively over the **OASIS STIX 2.1 Knowledge Graph** backed by GraphQL APIs, Connectors (MITRE ATT&CK, MISP, CISA KEV), ElasticSearch, Redis, and MinIO. Full Docker Compose stacks typically require **8–16+ GB RAM**—use OSINT-ATLAS's lightweight SQLite/STIX inspector `.venv/bin/osint-dw-stix` on `4–8 GB` student laptops cleanly (`10-23`, `LAB-10-12`).
