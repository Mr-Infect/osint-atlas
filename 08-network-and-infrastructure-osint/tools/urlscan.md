# Tool Guide: `URLScan.io`

- **Official Documentation**: [URLScan API Documentation](https://urlscan.io/docs/api/) | **License**: Commercial SaaS (Free public web search & rate-limited scan quota) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (`search` on existing public scans) OR `Third-party active fetch` (submitting a new URL sends URLScan's scanner to fetch that page AND publishes screenshots/DOM globally unless marked Unlisted/Private!).

## Analytical Value & Critical OPSEC Trap
URLScan records DOM snapshots, XHR network trees, HTTP headers, ASN/IP resolutions, and outbound links safely in sandboxed headless Chromium.
- **Critical OPSEC Rule**: Never submit private/sensitive internal URLs or token-bearing reset links via public scans—submissions become searchable worldwide (`02-01`)! Search *existing* archived scans first (`domain:org.example`).

## Limitations
Dynamic scripts occasionally change behavior per geolocation or anti-bot state; corroborate archived DOM headers with authorized inspection (`08-13`).
