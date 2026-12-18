# Tool Guide: `GLEIF API` (Global Legal Entity Identifier Foundation)

- **Official Documentation**: [GLEIF REST API Documentation](https://api.gleif.org/) | **License**: CC0 / Open LEI Data Terms | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection`.

## Purpose & Key Endpoints
Validates global 20-character ISO 17442 `LEI` identifiers, official legal jurisdiction names, **Level 1** reference identity, and **Level 2** parent/ultimate-parent accounting consolidation trees via clean JSON:API (`https://api.gleif.org/api/v1/lei-records/<lei>`).

## Limitations
Only entities participating in regulated capital markets or derivatives trading carry mandatory LEIs cleanly (`09-02`). Use `.venv/bin/osint-corp-norm --lei <20chars>` offline to verify ISO 7064 Mod-97-10 check digits locally.
