# Intelligence Briefing — LAB-10-11

## Scenario
Extract and defang IOCs from raw notes, filter RFC/public DNS resolvers like 8.8.8.8, and load STIX 2.1 bundles into SQLite.

## Scope & Safety Guardrails
All work executes strictly against synthetic `.test` / RFC 5737 fixtures or localhost mock endpoints.
