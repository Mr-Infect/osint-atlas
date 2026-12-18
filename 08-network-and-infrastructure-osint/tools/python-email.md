# Tool Guide: Python `email` Package (Stdlib MIME Forensics)

- **Official Documentation**: [Python Standard Library `email`](https://docs.python.org/3/library/email.html) | **License**: PSF License | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (Built into Python stdlib; powers `.venv/bin/osint-eml`).

## Defensive `.eml` Parsing Workflow
Always parse `.eml` bytes using `email.parser.BytesParser(policy=email.policy.default)`:
- Extract `get_all("Received", [])` preserving top-to-bottom raw order (then reverse for physical chronological hop order!).
- Safely read `From`, `Return-Path`, `Reply-To`, `Message-ID`, `DKIM-Signature`, and `Authentication-Results` without rendering HTML scripts or fetching remote tracking pixels (`02-09`, `08-14`, `LAB-08-07`).

## Limitations
`email` parses RFC 5322 MIME grammar faithfully—even when an attacker deliberately crafts spoofed `Received:` strings beneath the boundary MTA. Analytical trust-boundary isolation belongs to investigator logic (`osint-eml`), not raw MIME parsing alone.
