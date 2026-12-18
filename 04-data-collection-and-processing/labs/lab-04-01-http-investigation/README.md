# LAB-04-01: HTTP Investigation

- **Lab ID**: `lab-04-01`
- **Difficulty**: Guided Intermediate
- **Estimated Time**: 40 minutes
- **Network Requirement**: Loopback only (`127.0.0.1` local HTTP server)
- **Aligned Objectives**: `GOSI-OBJ-03`, `GOSI-OBJ-02`

## Overview
Spin up the local `lab_http_server` (`127.0.0.1`) serving `302` redirects, custom headers (`X-Atlas-Lab`), `401`/`404`/`429` error codes, cursor pagination, and HTML/JSON endpoints, and inspect responses systematically with `curl` and Python.
