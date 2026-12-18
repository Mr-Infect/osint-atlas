# SOP 08-04 — Certificate & Certificate Transparency (CT) Analysis

**Purpose:** Leverage X.509 certificate metadata and append-only Certificate Transparency logs to trace historical subdomain deployments, CA choices, and infrastructure patterns while eliminating multi-tenant SAN false positives.

```mermaid
flowchart TD
    D["Target Domain / Certificate PEM"] --> CT["Search CT Logs / Local Archive"]
    CT --> P["Parse Issuer, Validity, Serial, Subject & SAN List"]
    P --> F{"SAN Count > 10 or Known CDN/SaaS Issuer?"}
    F -- Yes --> MT["Treat Co-SAN Domains as Multi-Tenant Noise Until Corroborated"]
    F -- No --> COR["Pivot Candidate Internal Subdomains & Check Renewal Cadence"]
    MT --> OUT["Log Ambiguity & Restrict Attribution Score"]
    COR --> OUT
```

## Decision Rules

1. **Inspect Both Precertificate and Leaf Entries**: CT logs routinely hold precertificate poison extensions alongside issued leaves; avoid double-counting identical serial numbers.
2. **Apply SAN Cardinality Guards**: A certificate listing 50 unrelated `.example` and `.test` domains from a shared edge CDN carries zero attribution value between tenants.
3. **Cross-Check `CAA` Alignment**: Compare DNS `CAA` authorized CAs against newly surfaced CT certificates to spot unauthorized or unexpected shadow-IT issuance.
