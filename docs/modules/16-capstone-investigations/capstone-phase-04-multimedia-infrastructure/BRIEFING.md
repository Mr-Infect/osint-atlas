# CAP-P4-01 Scenario Briefing

Ahead of a municipal flood-preparedness hearing, an anonymous website at **`riverwatch-emergency.test`** posted:
1. A viral photograph (`claim_flood_2026.png`) captioned *"Catastrophic flooding at River Watch Pumping Station B at 01:30 AM, November 18, 2026"*.
2. A clipped video briefing (`station_clip.mp4`) and sign notice (`station_notice.png`).
3. An urgent policy notice email (`urgent_pump_notice.eml`) mimicking `alerts@riverwatch.example`.

## Priority Intelligence Requirements (PIRs)
1. **PIR-1 (Visual & Temporal Provenance)**: Determine whether `claim_flood_2026.png` genuinely depicts `November 18, 2026 @ 01:30` or represents recycled historical flood media, corroborated via perceptual similarity, shadow elevation geometry, and satellite NDVI/NDWI checks.
2. **PIR-2 (Spatial & Optical Validation)**: Confirm whether `Pumping Station B` sits inside the authorized municipal flood basin polygon (`GeoJSON`) and extract exact notice banner wording cleanly.
3. **PIR-3 (Infrastructure & Email Forensics)**: Trace `riverwatch-emergency.test`'s registration lifecycle (`RDAP`), BGP prefix origin authorization (`RPKI ROV`), TLS certificate chain, CT SAN exposure, and `.eml` header alignment.
4. **PIR-4 (False-Lead Discipline)**: Several innocent local organizations (`greenmarket-coop.test`, `civic-choir.test`) appear alongside `riverwatch-emergency.test` on CDN/CT logs. Determine whether evidence supports shared ownership or merely multi-tenant CDN co-tenancy.

*Scope Notice:* 100% synthetic local evidence fixtures using RFC 2606/6761 reserved domains and RFC 5737/3849 documentation IPs.
