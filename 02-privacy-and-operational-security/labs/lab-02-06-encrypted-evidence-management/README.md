# LAB-02-06: Encrypted Evidence Management

- **Lab ID**: `lab-02-06`
- **Difficulty**: Intermediate
- **Estimated Time**: 45 minutes
- **Network Requirement**: Offline
- **Aligned Objectives**: `GOSI-OBJ-02`, `GOSI-OBJ-01`, `SEC497-S1-04`

## Overview
Package a synthetic evidence bundle, generate a SHA-256 `manifest.json` using `osint-manifest`, encrypt the archive at rest using `gpg --symmetric --cipher-algo AES256`, decrypt it into a verification directory, and verify every extracted file against the original manifest.
