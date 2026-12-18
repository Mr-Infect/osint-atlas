# LAB-02-02: Browser Exposure and Fingerprint Analysis

- **Lab ID**: `lab-02-02`
- **Difficulty**: Guided Intermediate
- **Estimated Time**: 45 minutes
- **Network Requirement**: Loopback only (`127.0.0.1`) + offline fixtures
- **Aligned Objectives**: `GOSI-OBJ-02`, `SEC497-S1-01`

## Overview
Launch the strictly local `osint-exposure-server` (`127.0.0.1`) to observe your own browser's HTTP headers, Client Hints, timezone, screen dimensions, and Canvas output—without sending a single byte externally—and compare default vs. hardened header captures using `osint-headers`.
