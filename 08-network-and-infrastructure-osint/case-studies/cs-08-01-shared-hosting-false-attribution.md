# Case Study CS-08-01: Shared Hosting and IP Reuse False Attribution

**Case ID:** `CS-08-01` | **Status:** Educational Synthetic Scenario | **Related Lessons:** `08-01`, `08-06`, `08-08`, `08-15`, `08-17`

## 1. Background & Intelligence Requirements
During an external brand risk audit for **Civic Monitoring Org (`org.example`)**, a junior analyst ran a passive DNS reverse-IP lookup on two infrastructure endpoints (`192.0.2.88` and `203.0.113.50`) and flagged **two apparent threat clusters**:
1. `legacy-campaign.test` and `cafe-bakery.test` both appeared against `192.0.2.88`.
2. `portal.org.example` and five local small-business domains appeared against `203.0.113.50`.
- **Priority Intelligence Requirement (PIR)**: Determine whether either reverse-IP match reflects shared administrative control, unauthorized infrastructure piggybacking, or benign multi-tenant / temporal reuse artifacts.

## 2. Scope, Data Sources & Methodology
- **Scope**: Reserved synthetic documentation fixtures (`historical_dns.json`, `rir_ip_rdap.json`, `cloud_inventory.json`, `ct_logs.json`), analyzed purely offline (`Local processing`).
- **Methodology**: Applied `SOP 08-02` (temporal alignment via `osint-infra-time`), `SOP 08-03` (RIR sub-allocation granularity), and `SOP 08-06` (`osint-infra-graph` supernode filtering + ACH).

## 3. Evidence & Technical Reasoning
- **Temporal Discontinuity (`192.0.2.88`)**: `historical_dns.json` reveals `legacy-campaign.test` resolved to `192.0.2.88` from `2023-03-01` through `2024-06-01`, whereas `cafe-bakery.test` began resolving to `192.0.2.88` on `2026-08-10`—a **26-month gap** with zero concurrent overlap (`VPS` cloud IP churn).
- **CDN Edge Anycast (`203.0.113.50`)**: `AS64530` advertises `203.0.113.0/24` as a multi-tenant reverse-proxy CDN edge; `CT` serial `9988F` carries `6` distinct unrelated apex domains simultaneously.
- **Alternative Hypotheses**: H1 (Same hidden operator runs `legacy-campaign.test`, `portal.org.example`, and `cafe-bakery.test`) vs. H2 (Routine cloud IP recycling + multi-tenant CDN co-tenancy).

## 4. Findings, Confidence & Limitations
- **Finding 1 (`High Confidence`)**: Reject H1 completely. Neither `192.0.2.88` nor `203.0.113.50` links `org.example` to `legacy-campaign.test` or `cafe-bakery.test`.
- **Confidence Calibration & Limitations**: Passive DNS archives lack exact hour-level DHCP/VPS lease release timestamps inside the 26-month gap, yet non-overlap alone disqualifies naive IP co-location attribution.

## 5. Lessons Learned & References
- **Lesson**: Reverse-IP pivots require *concurrent temporal overlap*, RIR sub-allocation specificity (`REASSIGNED` vs ISP `DIRECT ALLOCATION`), and supernode filtering (`osint-infra-graph`) before escalating attribution claims.
- IETF `RFC 5737` & `RFC 7483` (`RDAP`), `08-17-threat-intelligence-enrichment-and-attribution.md`.
