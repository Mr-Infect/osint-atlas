# Chapter 12-12: Integrated All-Source Intelligence Tradecraft

- **Alignment**: `GOSI-OBJ-01` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/intelligence-knowledge-graph.svg)



All-source OSINT combines corporate registries (M09), DNS/CT/BGP (M08), multimedia/geospatial verification (M07), and dark web CTI (M10) inside a single disciplined workflow:
1. Lock **PIRs + Scope + Legal Boundaries**.
2. Acquire raw artifacts into immutable SHA-256 stores.
3. Collapse circular echoes with `osint-source-eval`.
4. Normalize entities (`osint-resolve`), map provenance graphs (`osint-intel-graph`), and align timelines (`osint-timeline`).
5. Pit competing narratives head-to-head via `osint-ach` + `osint-bayes` sensitivity tests.
6. Communicate clearly via ICD 203 confidence judgments, explicit intelligence gaps, and TLP-compliant reporting covered in Module 14.

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
