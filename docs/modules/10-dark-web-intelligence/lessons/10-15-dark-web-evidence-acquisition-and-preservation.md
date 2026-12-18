# Lesson 10-15: Dark Web Evidence Acquisition and Preservation

**Lesson ID:** `10-15` | **Estimated Study Duration:** 80 minutes | **Prerequisites:** `04-12`, `10-04`, `10-12` | **Classification:** Certification Core (`GOSI-OBJ-01`, `GOSI-OBJ-03`)

## Learning Objectives
1. Implement read-only forensic acquisition recording raw HTML/JSON bytes, acquisition UTC timestamps, source provenance, and SHA-256 chain-of-custody manifests (`Berkeley Protocol`).
2. Compare live WARC/ArchiveBox snapshotting against safe offline static text extraction.
3. Enforce data-minimization and retention expiry hygiene prior to case archiving (`SOP-DW-05`).

---

## 1. Why Evidence Evaporates in Dark Web Research
Onion mirrors frequently pull claims offline or edit threat texts within hours after victim negotiations or hosting takedowns (`10-13`). Without contemporaneous **bit-for-bit raw capture + cryptographic timestamped hashing**, screenshots alone invite manipulation challenges under judicial or executive scrutiny (`Berkeley Protocol`).

## 2. Acquisition Workflow (`Local processing`)

```bash
# Local processing: preserve collected artifacts and create immutable SHA-256 manifest
.venv/bin/osint-manifest create lab-work/lab-10-06/evidence --case-id CASE-DW-06
.venv/bin/osint-manifest verify lab-work/lab-10-06/evidence/manifest.json
```

**Required Provenance Fields (`metadata.json`):** `case_id`, `collector_pseudonym`, `utc_acquired`, `allowlisted_source_url`, `tool_version`, `raw_sha256`, and `retention_purge_after_utc`.

## 3. References & Next Steps
- UN OHCHR Berkeley Protocol (`SOURCES.md`) & [`SOP-DW-05`](../methodologies/sop-dw-05-evidence-acquisition-and-preservation.md).
- **Next Lesson:** [10-16: PGP, Digital Signatures, and Source Verification](10-16-pgp-digital-signatures-and-source-verification.md)
