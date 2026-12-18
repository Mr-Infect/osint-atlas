# Case Study 02-02: Metadata Leakage in Publicly Shared Documents (Reconstructed Educational Scenario)

- **Case Study ID**: `cs-02-02`
- **Classification**: Reconstructed educational scenario (synthetic entities: `kestrel-logistics.example`, `Analyst-Workstation-09`)
- **Primary Concept**: Dual-sided document metadata exposure—both inbound canary triggers and outbound author/tool leaks.

## 1. Background & Investigation Requirements
During an external fraud inquiry, an investigator downloaded a publicly posted PDF price list from `kestrel-logistics.example` and later emailed a screenshot + summary PDF back to a client contact. Two operational failures occurred.

## 2. Evidence & Analysis
1. **Inbound Failure (Canary & Authoring Exposure)**: Opening the downloaded PDF in a networked desktop viewer triggered an embedded `/OpenAction` `/URI` call to `https://canary.example/doc-991`, logging the investigator's corporate IP and PDF reader version immediately.
2. **Outbound Failure (Unstripped Report Metadata)**: The investigator cropped a PNG screenshot in an editor and exported a PDF briefing without redacting metadata. Inspecting the shared artifacts revealed:
   - PNG `tEXt` chunk `Author: Analyst-Workstation-09` and `Comment: Internal Case 2026-05`.
   - PDF `/Info` dictionary `/Author (j.patel)` and `/Creator (LibreOffice 24.8 on Ubuntu)`, revealing the analyst's internal username and OS environment.

## 3. Alternative Explanations & Findings
- Could a third party have injected the `/Author` tag in transit? Unlikely if signed/sent over TLS (`B2`); local workstation export defaults are the standard cause.
- **Confidence**: High.
- **Limitations**: Synthetic reconstruction; real PDF viewers vary on whether `/OpenAction` prompts before network connection.

## 4. Lessons Learned
1. Triage every downloaded document inside a `--network=none` container (`osint-meta` / REMnux) before rendering.
2. Separate immutable raw evidence (`evidence/raw/`) from outgoing reports, and strip metadata (`osint-redact` / `exiftool -all=` + PDF linearization) on every outbound file.

## 5. References
1. ExifTool PDF Tag Caveats (<https://exiftool.org/TagNames/PDF.html>, accessed 2026-12-16).
2. REMnux Static Document Analysis (<https://docs.remnux.org/>, accessed 2026-12-16).
