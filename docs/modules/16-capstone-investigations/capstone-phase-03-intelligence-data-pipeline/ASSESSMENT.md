# Assessment Rubric — CAP-P3-01 (100 Points)

| Category | Max Points | Grading Criteria |
|---|---|---|
| **1. Collection Methodology** | **15** | Explicit PIR scope, authorized endpoints only, pagination + `429 Retry-After` handling, timestamp normalization (`UTC`) |
| **2. Evidence Integrity** | **15** | Unmodified raw API/HTML snapshots stored with generated & verified `SHA-256` `manifest.json` |
| **3. Data Processing** | **15** | Structured extraction (`JSON-LD` + nested JSON), CSV cleaning, duplicate conflict flagging (`Suspended` vs `ACTIVE`) |
| **4. Entity Resolution** | **15** | `ID-01`<->`ID-02` linked cleanly; collision `ID-03` explicitly excluded with conflict rationale; impersonator `ID-04` flagged |
| **5. Graph & Narrative Analysis** | **15** | Graph centralities computed with `repost` vs `reply` separation; temporal bursts & TF-IDF template clusters surfaced; `#KestrelDelay` traced to `SOC-P01` |
| **6. Analytical Reasoning** | **15** | Competing hypotheses evaluated (`ACH`), alternative organic causes considered, non-attribution limitations stated, calibrated confidence |
| **7. Reporting** | **10** | Executive + technical structure, bystander PII redaction, clear remediation actions (`DMARC`, registrar abuse, tender advisory) |
| **Total** | **100** | Passing readiness threshold: **>= 85 / 100** |
