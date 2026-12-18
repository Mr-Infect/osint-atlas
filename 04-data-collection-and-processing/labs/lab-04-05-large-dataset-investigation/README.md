# LAB-04-05: Large Dataset Investigation (100,000+ Records)

- **Lab ID**: `lab-04-05`
- **Difficulty**: Intermediate-Advanced
- **Estimated Time**: 60 minutes
- **Network Requirement**: Offline (deterministic local 100,000-row generator)
- **Aligned Objectives**: `GOSI-OBJ-03`, `SEC497-S5-03`

## Overview
Generate a 100,000-row synthetic CSV dataset containing deliberate data-quality hazards—duplicate IDs, missing fields (`N/A`), invalid timestamps, Windows-1252/BOM encoding quirks, contradictory statuses, and irrelevant noise—clean it in streaming mode on modest 4 GB RAM hardware, load it into an indexed SQLite database, and run analytical SQL queries.
