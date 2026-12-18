# LAB-02-05: Document Metadata and Safe Handling

- **Lab ID**: `lab-02-05`
- **Difficulty**: Guided Intermediate
- **Estimated Time**: 45 minutes
- **Network Requirement**: Offline
- **Aligned Objectives**: `GOSI-OBJ-02`, `GOSI-OBJ-03`, `SEC497-S1-02`, `SEC497-S2-03`

## Overview
Generate synthetic PNG, JPEG, and PDF files containing intentional metadata (author names, software identifiers, EXIF/XMP segments, and PDF `/URI` canary indicators), inspect them safely using `osint-meta`, and strip outgoing image metadata cleanly with `osint-redact` without altering raw original fixtures.
