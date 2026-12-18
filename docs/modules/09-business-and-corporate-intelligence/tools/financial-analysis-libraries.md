# Tool Guide: Public Financial Data Processing Libraries

- **Official Documentation**: [SEC XBRL CompanyFacts Spec](https://www.sec.gov/edgar/sec-api-documentation) & Python `json`/`csv` stdlib | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (`osint-fin`) or `Passive collection` (`data.sec.gov` respecting `User-Agent`).

## Analytical Role & Limitations
Programmatic ratio libraries compute `Current Ratio`, `Quick Ratio`, `Debt/Equity`, and `OCF / Net Income` cleanly across fiscal years, while requiring analyst judgment on accounting footnotes (`ASC 850` related parties) and fiscal-year-end alignment across subsidiaries (`09-05`).
