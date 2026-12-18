# SOP 08-06 — Infrastructure Attribution & Confidence Calibration

**Purpose:** Combine heterogeneous technical indicators (`DNS`, `RDAP`, `ASNs`, `TLS Certs`, `CT`, `HTTP`) into defensible evidence graphs while resisting false clustering, indicator decay, and circular threat feeds.

```mermaid
flowchart TD
    E["Ingest Dated Infrastructure Evidence"] --> W["Weight Indicator Specificity (CDN Edge = Near Zero, Dedicated ASN+Unique Cert = Higher)"]
    W --> T["Align Temporal Overlap (Were Indicators Active Concurrently?)"]
    T --> ACH["Apply ACH: Test Shared Vendor vs Shared Adversary/Org"]
    ACH --> C["Publish Calibrated Confidence + Temporal Expiration + Limitations"]
```

## Decision Rules

1. **Temporal Overlap Is Mandatory**: Two domains resolving to `198.51.100.42` three years apart reflect normal cloud IP churn, not shared control, unless concurrent operational continuity exists.
2. **Downweight Supernodes**: Flag shared nameservers, parking IPs, cloud load balancers, and multi-tenant certs in graph centrality scoring so hub artifacts never masquerade as hidden infrastructure links.
3. **Expire Indicators**: Stale IP and passive DNS pivots degrade rapidly; every technical indicator carries a `valid_from` / `last_observed` window and confidence rating (`Low` / `Moderate` / `High`).
