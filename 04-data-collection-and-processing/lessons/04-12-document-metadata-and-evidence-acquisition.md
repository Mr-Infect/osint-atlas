# Lesson 04-12: Document Metadata and Evidence Acquisition

- **Lesson ID**: `04-12`
- **Estimated Study Duration**: 105 minutes
- **Prerequisites**: [`04-11`](04-11-sqlite-duckdb-and-data-analysis.md)

## 1. Closing the Chain Between Automated Collection and Forensic Provenance

Collecting 500 PDFs or API pages without recording **when** each file was retrieved, **what HTTP headers** accompanied it, **its SHA-256 hash**, and **embedded file metadata** (`/Author`, `/Producer`, `/CreationDate`) turns high-effort data collection into uncorroborated hearsay.

## 2. Internal Working Principles: Atomic Evidence Bundles

Every acquired artifact should land alongside a structured provenance sidecar or manifest entry containing:
1. **Raw Payload (`raw/`)**: Unmodified bytes exactly as received (or `.warc` capture via `wget --warc-file` / ArchiveBox).
2. **Transport Metadata**: Canonical URL (`osint-url`), HTTP status, `Content-Type`, `ETag`, `Last-Modified`, and UTC acquisition timestamp.
3. **Cryptographic Integrity**: `SHA-256` digest computed immediately upon disk write (`osint-manifest create`).
4. **Static Metadata Audit**: Passive structural inspection (`osint-meta` / `ExifTool` inside `--network=none`) surfacing `/Author`, `/Creator`, PNG `tEXt` keys, or extension mismatches before analysis.

## 3. Practical Commands (`Local processing`)

Run OSINT-ATLAS's end-to-end evidence collection & provenance pipeline (`osint-pipeline`, `tools/osint_atlas/evidence_pipeline.py`) against `LAB-04-06`'s local organization site and API:

```bash
# Label: Local processing | Read-only (inspect help)
.venv/bin/osint-pipeline --help
```

## 4. Practical Lab, Knowledge Check & References

Complete [`LAB-04-06`: Evidence Collection Pipeline](../labs/lab-04-06-evidence-collection-pipeline/README.md).
- **GOSI Alignment**: `GOSI-OBJ-03`, `GOSI-OBJ-01`, `SEC497-S2-03`, `SEC497-S1-04`.
- **Questions**:
  1. Why must raw collected payloads be hashed *before* running normalization or CSV cleaning scripts?
  2. Which HTTP response headers help corroborate when a public document was last modified on the server?
- **References**:
  1. NIST SP 800-86 (<https://csrc.nist.gov/pubs/sp/800/86/final>, accessed 2026-12-17).
  2. Berkeley Protocol on Digital Open Source Investigations (<https://www.ohchr.org/en/publications/policy-and-methodological-publications/berkeley-protocol-digital-open-source>, accessed 2026-12-17).

**Next Lesson**: [`04-13`: Reproducible Intelligence Data Pipelines](04-13-reproducible-intelligence-data-pipelines.md)
