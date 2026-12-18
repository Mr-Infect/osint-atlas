# Module 04: Data Collection and Processing

**Module ID**: `04`  
**Estimated Study Time**: 28–34 hours (including 6 reproducible laboratories and 100k-record processing benchmarks)  
**Primary GOSI Alignment**: `GOSI-OBJ-03` (Searching, Collecting, and Processing Data), `GOSI-OBJ-01` (OSINT Methodology)  
**Primary SEC497 Alignment**: Section 2 (Web Data Extraction, Metadata), Section 5 (Bulk Data Triage & Automation)

## Module Purpose

Raw web responses, APIs, HTML pages, PDFs, and bulk public CSV dumps arrive inconsistent, nested, rate-limited, and noisy. Module 04 teaches the engineering internals of HTTP/HTTPS, HTML/DOM parsing, structured formats (JSON, XML, CSV, JSONL, YAML), resilient REST API pagination/retries, browser automation for dynamic JS sites, text normalization, SQLite/DuckDB/Pandas bulk analysis on modest 4–8 GB RAM hardware, and end-to-end provenance preservation.

## Contents

- [Learning Objectives](LEARNING_OBJECTIVES.md)
- [Prerequisites](PREREQUISITES.md)
- [Study Guide](STUDY_GUIDE.md)
- [Exam Alignment](EXAM_ALIGNMENT.md)
- [Glossary](GLOSSARY.md)
- [Module Review](MODULE_REVIEW.md)

### Lessons
1. [`04-01`: Information Collection Architecture](lessons/04-01-information-collection-architecture.md)
2. [`04-02`: HTTP, HTTPS, and Web Communication](lessons/04-02-http-https-and-web-communication.md)
3. [`04-03`: HTML, DOM, and Structured Web Data](lessons/04-03-html-dom-and-structured-web-data.md)
4. [`04-04`: JSON, XML, CSV, and Data Formats](lessons/04-04-json-xml-csv-and-data-formats.md)
5. [`04-05`: REST APIs and Authentication](lessons/04-05-rest-apis-and-authentication.md)
6. [`04-06`: Pagination, Rate Limits, and Retries](lessons/04-06-pagination-rate-limits-and-retries.md)
7. [`04-07`: Web Scraping Methodology](lessons/04-07-web-scraping-methodology.md)
8. [`04-08`: Browser Automation and Dynamic Content](lessons/04-08-browser-automation-and-dynamic-content.md)
9. [`04-09`: Regular Expressions and Text Processing](lessons/04-09-regular-expressions-and-text-processing.md)
10. [`04-10`: Data Normalization and Deduplication](lessons/04-10-data-normalization-and-deduplication.md)
11. [`04-11`: SQLite, DuckDB, and Data Analysis](lessons/04-11-sqlite-duckdb-and-data-analysis.md)
12. [`04-12`: Document Metadata and Evidence Acquisition](lessons/04-12-document-metadata-and-evidence-acquisition.md)
13. [`04-13`: Reproducible Intelligence Data Pipelines](lessons/04-13-reproducible-intelligence-data-pipelines.md)

### Hands-On Laboratories
- [`LAB-04-01`: HTTP Investigation](labs/lab-04-01-http-investigation/README.md)
- [`LAB-04-02`: Structured Data Extraction](labs/lab-04-02-structured-data-extraction/README.md)
- [`LAB-04-03`: API Collection Pipeline](labs/lab-04-03-api-collection-pipeline/README.md)
- [`LAB-04-04`: Dynamic Website Analysis](labs/lab-04-04-dynamic-website-analysis/README.md)
- [`LAB-04-05`: Large Dataset Investigation (100,000+ Records)](labs/lab-04-05-large-dataset-investigation/README.md)
- [`LAB-04-06`: Evidence Collection Pipeline](labs/lab-04-06-evidence-collection-pipeline/README.md)

### Supporting Resources
- Tool Guides (`tools/`): `jq`, `grep`, `ripgrep`, `awk`, `sed`, `python-requests`, `httpx`, `beautifulsoup`, `lxml`, `scrapy`, `playwright`, `pandas`, `sqlite`, `duckdb`, plus data-collection extensions referencing `curl`/`wget`/`ExifTool`/`ArchiveBox`.
- Assessments: [Module 04 Question Bank](assessments/module-04-questions.json) (50 original questions)
- Case Study (`case-studies/`): `cs-04-01`, `cs-04-02`
- References: [Module 04 Authoritative References](references/SOURCES.md)
