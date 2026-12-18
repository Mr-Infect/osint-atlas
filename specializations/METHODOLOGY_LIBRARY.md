# Professional 19-Step Intelligence Methodology Library

Every OSINT-ATLAS specialization (`CTI`, `DARKINT`, `GEOINT`, `FININT`, `DFIR-OSINT`, `CYBER-INT`, `HR-INT`, `AI-INT`, `INFO-INT`, `TECH-INT`) enforces this unified 19-step lifecycle:

1. **Define intelligence requirements** (PIRs / SIRs tied cleanly to stakeholder decisions).
2. **Establish authorized scope** (written authorization, asset allowlists, non-public boundaries).
3. **Assess legal & ethical constraints** (`ETHICS.md`, privacy minimization, harm avoidance).
4. **Develop collection plan** (primary sources prioritized before noisy secondary blogs).
5. **Select appropriate tools** ([TOOL_CATALOG.md](TOOL_CATALOG.md) free/local priority).
6. **Acquire evidence** cleanly with timestamps and zero unauthorized active intrusion.
7. **Preserve original evidence** in immutable SHA-256 storage (`evidence_cas.py`).
8. **Validate provenance** (certificate chains, archive timestamps, registry origins).
9. **Normalize information** (UTC ISO-8601 `osint-time`, defanged IOCs, WGS84 coords).
10. **Correlate observations** across entities, timelines, graphs, and logs (`intel_db.py`).
11. **Evaluate source reliability & credibility** (Admiralty Code + circular origin check).
12. **Identify contradictory evidence** across independent channels.
13. **Develop competing explanations** (ACH Matrix via `osint-ach`).
14. **Assess analytical confidence** separating likelihood from evidence strength (`report_engine.py`).
15. **Identify intelligence gaps** transparently without speculative gap-filling.
16. **Produce findings** citing primary `EV-*` keys per factual sentence (`audit_generated_claims`).
17. **Conduct peer review** (`AnalystApprovalGate`, never automated external publication).
18. **Disseminate approved intelligence** respecting TLP classification and redaction rules.
19. **Preserve or dispose of evidence** according to documented case retention schedules.

## When Automated Methods Must Stop for Human Review

- Shared infrastructure indicators (`ASN`, IP, certificate, NS) suggesting threat-actor or corporate attribution.
- Fuzzy sanctions/PEP or identity collisions (`FININT`, `HR-INT`).
- AI-inferred GraphRAG edges, OCR digit extractions, or circular narrative clusters.
- Any safety risk involving vulnerable sources, witnesses, or suspected malicious payloads.
