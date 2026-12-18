# LAB-04-03: API Collection Pipeline

- **Lab ID**: `lab-04-03`
- **Difficulty**: Intermediate
- **Estimated Time**: 45 minutes
- **Network Requirement**: Loopback only (`127.0.0.1`)
- **Aligned Objectives**: `GOSI-OBJ-03`, `SEC497-S5-03`

## Overview
Build and verify a resilient REST API collection run against a local simulated public-records API requiring a synthetic Bearer token (`syn-atlas-token`), enforcing cursor pagination (`next_cursor`), returning a simulated `429` rate limit with `Retry-After`, and rejecting unauthenticated requests with `401`.
