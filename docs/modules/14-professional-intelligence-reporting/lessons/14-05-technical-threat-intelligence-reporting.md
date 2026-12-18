# Chapter 14-05: Technical Threat Intelligence & STIX Delivery

- **Alignment**: `GOSI-OBJ-06` | **Execution Mode**: `Local processing`

![Diagram](../assets/intelligence-dissemination.svg)

Technical reports deliver SOC-ready MITRE ATT&CK technique tables (`T1486`, mitigations `M1053`), explicitly defanged IOC summaries alongside expiration `valid_until` dates (`suppressing 8.8.8.8`), campaign timelines, and validated machine-readable `STIX 2.1` bundles (`osint-report-gen --format stix`).

## References
- [Module 14 Sources](../references/SOURCES.md)
