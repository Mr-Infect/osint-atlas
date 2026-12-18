# SOP: Geospatial Evidence Acquisition

## 1. Purpose
Standardize repeatable, evidence-grounded execution within the OSINT-ATLAS environment.

## 2. Scope
Applies exclusively to authorized `GEOINT` investigations and offline laboratory datasets.

## 3. Authorization Requirements
Written investigative authorization and explicit target/domain allowlist before collection.

## 4. Roles and Responsibilities
Collection Analyst captures primary hashes; Lead Analyst validates provenance; Engineering Reviewer verifies tooling.

## 5. Prerequisites
Active case record inside `IntelligenceDatabase` + `.venv` environment.

## 6. Required Tools
See [TOOL_SELECTION_MATRIX.md](../TOOL_SELECTION_MATRIX.md) & Workbench `/api/specializations`.

## 7. Inputs
Signed PIRs, scope boundaries, and raw synthetic or public evidence artifacts.

## 8. Step-by-Step Procedure
1. Verify public imagery license and acquisition UTC metadata.
2. Record bounding box, CRS EPSG code, and SHA-256 digest of GeoTIFF/GeoJSON.

## 9. Decision Points
Escalate whenever evidence conflicts across sources or touches out-of-scope entities.

## 10. Validation Checks
Verify SHA-256 digests (`osint-hash`), UTC timestamps (`osint-time`), and `[EV-*]` citations (`audit_generated_claims`).

## 11. Escalation Conditions
Immediate halt upon unexpected personal PII, illicit material, or authentication barriers.

## 12. Expected Outputs
Hash-verified evidence record, normalized tables, and peer-reviewed brief.

## 13. Reporting Requirements
Separate Observed Facts from Analytical Judgments and assign explicit Admiralty + confidence levels.

## 14. Limitations
Synthetic and retrospective public data cannot replace live operational telemetry or legal forensics warrants.

## 15. References
- Copernicus Dataspace & Sentinel-2 Docs — https://dataspace.copernicus.eu/
- USGS EarthExplorer & Landsat Documentation — https://earthexplorer.usgs.gov/
- QGIS & GDAL/OGR Spatial Docs — https://qgis.org/ & https://gdal.org/
- UNOSAT Geospatial Rapid Mapping — https://unosat.org/
