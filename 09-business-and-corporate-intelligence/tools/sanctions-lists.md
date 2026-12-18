# Tool Guide: Public Sanctions & Debarment Data Portals

- **Official Documentation**: [OFAC Sanctions List Service](https://sanctionslist.ofac.treas.gov/), [UN SC Consolidated List](https://www.un.org/securitycouncil/content/un-sc-consolidated-list), [World Bank Debarred Firms](https://www.worldbank.org/en/projects-operations/procurement/debarred-firms) | **License**: Official Public Open Data | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` / `Local processing` (batch XML/CSV downloads).

## Adjudication Guidelines
Always ingest full XML/CSV downloads locally rather than querying third-party commercial web forms with sensitive deal names. Verify phonetic matches against jurisdiction, incorporation date, and `ID`/`LEI` numbers before asserting a true match (`09-08`, `osint-corp-dd`).
