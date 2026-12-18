# Chapter 12-10: Temporal Intelligence Analysis & Event Reconstruction

- **Alignment**: `GOSI-OBJ-05` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/temporal-analysis-timeline.svg)



Every artifact carries up to four distinct timestamps: **Event time**, **Observation time**, **Publication time**, and **Acquisition time**. Mixing uncalibrated local timezones, missing `UTC` shifts, or ignoring EXIF/NTP clock drift corrupts causal incident narratives.

Using `.venv/bin/osint-timeline` (`Local processing`):
1. Normalizes ISO/RFC/custom strings into `ISO 8601 UTC ('Z')` while **retaining original verbatim strings**.
2. Computes `+/- uncertainty_seconds` overlap bands for drift-prone cameras/logs.
3. Flags **causal contradictions** automatically when Event X explicitly claims `precedes_event_id: Y` yet X's normalized timestamp occurs strictly *after* Y!
4. Renders XSS-escaped HTML timelines cleanly via `--html`.

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
