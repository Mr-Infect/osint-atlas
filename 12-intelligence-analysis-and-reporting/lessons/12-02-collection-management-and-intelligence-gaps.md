# Chapter 12-02: Collection Management and Intelligence Gaps

- **Alignment**: `GOSI-OBJ-01` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/requirements-hierarchy.svg)



Effective Collection Management translates abstract executive `PIRs` down into testable **Essential Elements of Information (`EEIs`)** and granular **Specific Information Requirements (`SIRs`)** matched against realistic legal, OPSEC, and feasibility constraints.

### Diagnosing Intelligence Gaps vs Negative Results
An **intelligence gap** exists when telemetry required to distinguish competing hypotheses is uncollected, expired (e.g., 14-day firewall log rotation), inaccessible behind lawful boundaries (closed forums or encrypted KYC ledgers), or ambiguous. Analysts NEVER assume `"no log hit found"` proves `"zero incident occurred"` when retention covers only 2 weeks of a 6-month window! Always separate:
1. **Verified Absence**: Checked authoritative complete logs for dates `T1..T2` -> zero hits.
2. **Collection Blind Spot**: Unobserved channel/period -> state explicitly as a gap reducing overall confidence.

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
