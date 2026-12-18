# CAP-P4-01 Objectives

1. Preserve all ingested capstone evidence cleanly with SHA-256 chain-of-custody verification (`osint-manifest`).
2. Detect image reuse via perceptual Hamming distance (`osint-img-dup`), EXIF/tEXt metadata inspection (`osint-img-meta`), video keyframe hashing (`osint-video`), and OCR verification (`osint-ocr`).
3. Validate geographic facility coordinates (`osint-coord`, `osint-geojson`), solar elevation geometry (`osint-coord shadow`), and multi-date NDVI inundation shifts (`osint-raster`).
4. Correlate domain lifecycle (`osint-rdap`), BGP RPKI status (`osint-asn bgp`), OpenSSL X.509 (`osint-x509`), CT multi-tenant SAN bloat (`osint-ct`), and unaligned email spoofing (`osint-eml`).
5. Eliminate CDN co-tenant false leads (`osint-infra-graph`) and document balanced ACH findings cleanly.
