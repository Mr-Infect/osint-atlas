# CAP-P4-01 Investigation Tasks

Work systematically through Modules 07 and 08 workflows against `lab-work/cap-p4-01/`:

1. **Preserve Evidence**: Verify raw ingestion checksums via `osint-manifest verify lab-work/cap-p4-01/evidence/evidence-manifest.json`.
2. **Multimedia Triage**:
   - Inspect image chunks (`osint-img-meta`) and compare `claim_flood_2026.png` against `archive_2022_pump.png` (`osint-img-dup`).
   - Extract hashed video keyframes (`osint-video`) and run Tesseract verification on `station_notice.png` (`osint-ocr`).
3. **GEOINT & Chronolocation**:
   - Confirm `Pumping Station B` lies inside `basin_zone.geojson` (`osint-geojson`) and convert coordinates to UTM Zone 18N (`osint-coord convert`).
   - Compute solar elevation for a `6.0m` gauge pole casting a `6.0m` shadow (`osint-coord shadow`) and compare `raster_2022_flood.json` vs `raster_2026_dry.json` (`osint-raster`).
4. **Infrastructure & Email Forensics**:
   - Run `osint-rdap`, `osint-asn bgp`, `osint-x509`, `osint-ct`, `osint-eml`, `osint-infra-time`, and `osint-infra-graph`.
5. **Automated Evaluation**:
   ```bash
   .venv/bin/python 16-capstone-investigations/capstone-phase-04-multimedia-infrastructure/scripts/verify_lab.py
   ```
