# Tool Guide: `lxml`

- **Tool Name**: `lxml`
- **Purpose**: High-performance Python C-extension binding to `libxml2`/`libxslt` supporting both HTML and XML parsing with full **XPath 1.0** queries.
- **Official Documentation**: <https://lxml.de/>
- **License**: BSD License
- **Installation (`Environment modification`)**: `pip install lxml` inside `.venv`.
- **Security Note**: Disable network entity resolution (`XMLParser(resolve_entities=False, no_network=True)`) when parsing untrusted XML feeds to block XXE vulnerabilities!
- **Limitations & When NOT to Use**: Requires compiled wheels/C headers; on untrusted XML without hardened flags, prefer Python stdlib `ElementTree` or `defusedxml`.
- **Associated Labs**: `LAB-04-02` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-17`
