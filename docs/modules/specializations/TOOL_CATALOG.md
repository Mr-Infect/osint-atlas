# Centralized Professional Tool Selection Framework

Reuses foundational installation guides across Modules `02`–`20` while benchmarking cross-specialization capability trade-offs (verified `2026-12-18`). **Commercial licensing never guarantees higher investigative accuracy.**

## Tool Catalog Summary

| Tool | Category | Tracks | License / Cost | Offline Capable | Key Limitation / Safety Rule | Official Documentation |
|---|---|---|---|---|---|---|
| **MISP** | CTI Sharing | `CTI`, `CYBER-INT` | AGPL-3.0 / Free | Yes (Self-host) | Requires strict sighting/decay hygiene | https://www.misp-project.org/ |
| **OpenCTI** | CTI Knowledge Graph | `CTI`, `DARKINT` | Apache 2.0 / Free | Yes (Self-host) | High RAM footprint (`16GB+`); heavy for Profile 1 | https://docs.opencti.io/ |
| **Sigma / YARA / Suricata** | Detection Rules | `CTI`, `DFIR-OSINT` | DRL / BSD / GPL | Yes | Regex/selection logic misses behavioral obfuscation without context | https://sigmahq.io/ |
| **QGIS / GDAL / Rasterio / PyProj** | GIS & Remote Sensing | `GEOINT`, `HR-INT` | GPL / MIT / BSD | Yes | Projection distortion across UTM zone boundaries | https://qgis.org/ |
| **Copernicus / USGS EarthExplorer** | Satellite Imagery | `GEOINT`, `HR-INT` | Free / Account req. | Offline GeoTIFFs | Cloud cover obscures optical bands; requires SAR or historical fallback | https://dataspace.copernicus.eu/ |
| **SEC EDGAR / GLEIF / Companies House** | Corporate Registries | `FININT`, `CYBER-INT` | Public Data / Free | Offline JSON/CSV | Nominee directors obscure beneficial control; verify jurisdiction filing dates | https://www.gleif.org/ |
| **CISA KEV & FIRST EPSS** | Vulnerability Prioritization | `CYBER-INT`, `CTI` | Public / Open Data | Offline JSON feeds | KEV measures known active exploitation; zero inclusion does NOT guarantee safety | https://www.cisa.gov/known-exploited-vulnerabilities-catalog |
| **Sleuth Kit / Plaso / Wireshark / ExifTool** | Forensics & Packets | `DFIR-OSINT` | CPL / Apache / GPL | Yes | Timestamps remain vulnerable to client clock skew & timezone stripping | https://www.sleuthkit.org/ |
| **C2PA / ImageHash / FFmpeg / Whisper** | Media Provenance | `INFO-INT`, `HR-INT` | Spec / BSD / LGPL / MIT | Yes | Absent C2PA credentials NEVER imply media manipulation | https://spec.c2pa.org/ |
| **GNU Radio / SoapySDR / Inspectrum** | SDR & DSP | `TECH-INT` | GPL / BSL | Yes (SigMF IQ) | Hardware receive-only; never transmit or monitor private bands | https://www.gnuradio.org/ |
| **ATLAS Workbench & Skill Passport** | Integrated Platform | All 10 Tracks | MIT / Free | Yes | Internal learning/workbench environment bound to explicit case scope | `tools/osint_atlas/workbench_server.py` |

## Cross-Track Selection Decision Matrices

1. **Free vs. Commercial Feeds**: Prioritize primary public registries (`EDGAR`, `GLEIF`, `CISA KEV`, `Copernicus`, `RDAP`, `CT`) and reproducible open-source tooling before proprietary black-box risk scores.
2. **Local vs. Cloud Endpoints**: Sensitive unredacted `TLP:AMBER/RED` evidence MUST run exclusively on local workstation tools (`Profiles 1–4`) rather than SaaS APIs.
3. **Manual vs. Automated Triage**: Automate normalization, checksums, deduplication, and hybrid retrieval; preserve mandatory human review for attribution, sanctions matches, graph merges, and humanitarian disclosures.
4. **Lightweight vs. Enterprise Stack**: 4–8 GB CPU Profile 1 hosts run pure-Python `osint-atlas` tools natively (`SQLite`, `SigMF IQ`, `LocalVectorStore`), reserving multi-container `OpenCTI`/`Elastic` clusters for Profile 3/5 hosts.
