# Tool Extension Guide: `ExifTool` & `ArchiveBox` for Provenance

For complete installation, parameters, and caveats, see existing guides:
- [`ExifTool` (Module 02)](../../02-privacy-and-operational-security/tools/exiftool.md)
- [`ArchiveBox` (Module 02)](../../02-privacy-and-operational-security/tools/archivebox.md) & [`ArchiveBox` (Module 03)](../../03-advanced-search-and-discovery/tools/archivebox.md)

## Module 04 Provenance Workflow
1. Capture raw responses via `ArchiveBox` or `osint-pipeline` before parsing HTML/PDFs.
2. Hash all raw acquisitions (`osint-manifest create`).
3. Extract embedded `/Author`, `/Creator`, and `CreateDate` fields passively (`osint-meta` or `exiftool -a -u -g1` inside `--network=none`) to verify document timeline consistency—never strip raw evidence!
