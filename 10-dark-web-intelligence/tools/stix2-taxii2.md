# Tool Guide: Python `stix2` & `taxii2-client`

- **Official Documentation**: [OASIS `cti-python-stix2`](https://stix2.readthedocs.io/) & [`cti-taxii-client`](https://taxii2-client.readthedocs.io/) | **License**: BSD-3-Clause | **Verified**: `2026-12-17`
- **Environment Note**: Optional third-party wheels; OSINT-ATLAS ships zero-dep pure-stdlib `.venv/bin/osint-dw-stix` supporting STIX 2.1 bundle creation, schema validation, and SQLite persistence offline (`LAB-10-11`, `LAB-10-12`).

## Core API Capabilities
Validate SDOs/SCOs/SROs cleanly (`bundle`, `indicator`, `relationship`, `marking-definition`), enforce ISO-8601 `Z` timestamps, and paginate TAXII 2.1 collections cleanly (`10-23`).
