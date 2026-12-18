# Scenario Briefing — CAP-P3-01

## Context & Authorization
`Kestrel Meridian Audit` (`kestrel-audit.example`) is a fictional municipal compliance consultancy preparing an upcoming public infrastructure bid. Ahead of tender submission, leadership received three conflicting risk alerts:

1. **Inconsistent Corporate Disclosures**: Cached procurement pages (`/api/v1/corporate-records`) list conflicting corporate statuses (`Active` vs `Suspended`) and multiple contact variations (`E. Lindqvist`).
2. **Executive / Vendor Impersonation**: External profiles claiming senior partnership at `Kestrel Meridian Audit` are contacting subcontractors using a lookalike domain (`tender-kestrel-audit.example`). Meanwhile, an unrelated civic software developer sharing the exact name `Elena Lindqvist` sits in the synthetic registry as an **innocent collision false lead**.
3. **Conflicting Public Narratives**: Two competing hashtags surge across public channels: `#KestrelDelay` (pushed rapidly across newly registered accounts repeating template text) vs `#KestrelTender` (diverse community discussion referencing `kestrel-audit.example/notices`).

## Priority Intelligence Requirements (PIRs)
- **PIR-01**: Collect official notices (`127.0.0.1` local API + HTML directory) under verifiable chain of custody (`SHA-256` manifest).
- **PIR-02**: Normalize messy CSV/JSON filings and reconcile record discrepancies cleanly.
- **PIR-03**: Resolve candidate identity profiles while separating genuine staff links from both innocent collisions and active impersonation infrastructure.
- **PIR-04**: Reconstruct graph roles, temporal bursts, and narrative origin chains to validate or falsify circulating `#KestrelDelay` fraud claims.
- **PIR-05**: Deliver a balanced, bystander-redacted intelligence report documenting alternative hypotheses and calibrated confidence levels.
