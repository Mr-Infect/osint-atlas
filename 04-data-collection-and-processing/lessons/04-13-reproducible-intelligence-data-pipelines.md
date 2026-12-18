# Lesson 04-13: Reproducible Intelligence Data Pipelines

- **Lesson ID**: `04-13`
- **Estimated Study Duration**: 95 minutes
- **Prerequisites**: [`04-01`](04-01-information-collection-architecture.md)–[`04-12`](04-12-document-metadata-and-evidence-acquisition.md)

## 1. Engineering End-to-End Reproducibility

A reproducible intelligence data pipeline guarantees that any teammate—given the same raw preserved evidence bundle and script version—produces **bit-for-bit or semantically identical** normalized tables, lineage logs, and summary counts, with full auditability back to original source URLs.

## 2. Six-Stage Pipeline Blueprint

```mermaid
flowchart LR
    S1["1. Scope & Config (.env + targets.json)"] --> S2["2. Polite Collect (osint-collect / WARC)"]
    S2 --> S3["3. Preserve Raw + Hash (osint-manifest)"]
    S3 --> S4["4. Extract & Normalize (osint-extract / json-norm / csv-clean / time)"]
    S4 --> S5["5. Analyze (SQLite / DuckDB Parameterized Queries)"]
    S5 --> S6["6. Report with Lineage & Confidence (osint-pipeline)"]
```
*Caption: Six-Stage Reproducible Intelligence Data Pipeline (original diagram).*

## 3. Pipeline Verification Checklist
- [ ] All network steps enforce explicit timeouts, rate limits, and scope allowlists (`--dry-run` tested first).
- [ ] Raw responses (`raw/`) are immutable and covered by `manifest.json` (`osint-manifest verify` passes `0`).
- [ ] Every normalized row retains `source_url`, `source_sha256`, and `collected_utc`.
- [ ] Data-cleaning conflicts and dropped/malformed rows are counted in a structured audit log rather than silently swallowed.

## 4. Knowledge Check & Next Module

- **GOSI Alignment**: `GOSI-OBJ-03`, `GOSI-OBJ-01`, `SEC497-S5-03`.
- **Questions**:
  1. Which three lineage columns should every normalized OSINT record retain to link back to preserved evidence?
  2. Why should pipeline stages communicate via immutable intermediate artifacts (`raw/` -> `normalized/` -> `analytics.sqlite`)?
- **References**:
  1. IIPC WARC 1.1 (<https://iipc.github.io/warc-specifications/specifications/warc-format/warc-1.1/>, accessed 2026-12-17).

**Next Module**: [Module 05: Digital Identity Investigations](../../05-digital-identity-investigations/README.md)
