# LAB-02-03: Cookies and Tracking Analysis

- **Lab ID**: `lab-02-03`
- **Difficulty**: Guided Intermediate
- **Estimated Time**: 40 minutes
- **Network Requirement**: Loopback only (`127.0.0.1`) + offline fixtures
- **Aligned Objectives**: `GOSI-OBJ-02`, `SEC497-S1-01`

## Overview
Use the local synthetic `/tracker` endpoint on `osint-exposure-server` (`127.0.0.1`) and offline HTTP trace fixtures to inspect `Set-Cookie` flags, `ETag` / `If-None-Match` cache tracking, and `localStorage`/`sessionStorage` persistence in browser DevTools or `curl`.
