# CAP-P4-01 Scoring Rubric (100 Points)

| Domain | Competency Evaluated | Max Points |
|---|---|---:|
| **Evidence Integrity** | Unmodified acquisition hashing & verified SHA-256 manifest | 10 |
| **Multimedia Verification** | Metadata contradiction audit, `dHash`/`pHash` duplicate match, video keyframes & OCR accuracy | 20 |
| **Geospatial & Chronolocation** | GeoJSON polygon containment, UTM `EPSG:32618` projection, NDVI/NDWI delta, `45 deg` shadow geometry | 15 |
| **Infrastructure & Email Forensics** | RDAP lifecycle, BGP/RPKI `invalid_asn`, OpenSSL chain, CT deduplication, `.eml` DMARC alignment failure | 20 |
| **Cross-Layer Correlation** | Multi-tenant SAN / CDN edge supernode exclusion rejecting `greenmarket-coop.test` false lead | 15 |
| **Analytic Reasoning (ACH)** | Alternative hypotheses evaluated explicitly without confirmation bias | 10 |
| **Reporting Quality** | Clear separation of observed facts, calibrated confidence levels, and ethical scope compliance | 10 |
| **Total** | Passing readiness threshold: **>= 80 points** | **100** |
