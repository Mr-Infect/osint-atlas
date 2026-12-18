# LAB-04-06: Evidence Collection Pipeline

- **Lab ID**: `lab-04-06`
- **Difficulty**: Advanced
- **Estimated Time**: 60 minutes
- **Network Requirement**: Loopback only (`127.0.0.1`)
- **Aligned Objectives**: `GOSI-OBJ-03`, `GOSI-OBJ-01`, `SEC497-S1-04`, `SEC497-S5-03`

## Overview
Execute an end-to-end ELT evidence collection pipeline (`osint-pipeline`) against a fictional organization's local website (`/org`) and authenticated paginated API (`/api/v1/records`), producing immutable raw files, SHA-256 `manifest.json`, collection logs, normalized JSONL with source lineage, an indexed SQLite database, and a summary report.
