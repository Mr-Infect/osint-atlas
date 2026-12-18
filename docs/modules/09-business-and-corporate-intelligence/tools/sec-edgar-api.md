# Tool Guide: `SEC EDGAR API` (`data.sec.gov`)

- **Official Documentation**: [SEC EDGAR API & Developer FAQ](https://www.sec.gov/os/webmaster-faq#developers) | **License**: US Public Domain (zero API key fees) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (`HTTPS REST JSON`).

## Mandatory Access Rules & Endpoints
1. **Strict `User-Agent` Header Required**: Always declare `"OrgName AdminContact@domain.example"`—default library headers (`python-requests`, `curl`) trigger `403 Forbidden`.
2. **Rate Limit**: Maximum **10 requests/second** globally from your IP.
3. **Key Endpoints**:
   - `https://data.sec.gov/submissions/CIK{cik10}.json`: Complete `10-K`, `10-Q`, `8-K`, and `Form 4` filing metadata index.
   - `https://data.sec.gov/api/xbrl/companyfacts/CIK{cik10}.json`: Standardized XBRL time-series accounting facts (`Assets`, `Revenues`, `NetIncomeLoss`).

## Limitations
Covers US SEC-reporting issuers only; private LLCs and non-US non-reporting companies do not file on EDGAR (`09-03`, `09-05`).
