# Lesson 08-17: Threat Intelligence Enrichment and Attribution

**Lesson ID:** `08-17` | **Estimated Study Duration:** 100 minutes | **Prerequisites:** `01-03`, `01-04`, `08-06`, `08-15` | **GOSI Alignment:** `GOSI-OBJ-01`, `GOSI-OBJ-05`

## Learning Objectives
1. Construct multi-layer infrastructure evidence graphs (`Domain`, `IP`, `Prefix`, `ASN`, `Certificate`, `Registrar`) with explicit node-exclusivity weights.
2. Apply **Indicator Half-Life / Temporal Decay**, identify **Circular Threat Reporting**, and run **Analysis of Competing Hypotheses (`ACH`)** against shared-infrastructure claims.
3. Articulate confidence-calibrated attribution assessments avoiding deterministic false positives.

---

## 1. Evidence Graph Construction & Supernode Filtering
In professional Cyber Threat Intelligence (`CTI`), analysts correlate observables across **infrastructure nodes** rather than single isolated artifacts. However, naive bipartite graphs fail miserably unless hubs/supernodes are constrained explicitly:

| Relationship Edge Type | Weight / Diagnostic Value | Guardrail Against False Clustering |
|---|---|---|
| Domain `A/AAAA` -> **Dedicated `/29` Org Sub-Allocation** | Moderate–High (when concurrent!) | Confirm sub-allocation wasn't reassigned or shared reseller space |
| Domain `A/AAAA` -> **Shared CDN / PaaS Anycast IP** | **Near Zero** | Exclude from peer linkage; tag vendor `supernode: true` |
| Domain -> **Unique Dedicated Leaf Certificate (`<= 3` SANs)** | High within shared campaign window | Ignore 20+ SAN multi-tenant CDN certificates! |
| Domain -> **Custom Internal NS (`ns1.org.example`)** | Moderate–High | Ignore public registrar DNS (`ns1.registrar.test`) |
| Historical IP Match (2 years apart) | **Insufficient Alone** | Require concurrent overlap or continuous registrar/cert identity |

## 2. Indicator Aging, Decay & Circular CTI Reporting
Technical indicators (`IPs`, `domains`) expire fast:
- Cloud IPs turn over in hours; campaign domains get sinkholed (`serverHold`) within days; compromised small-business webservers get cleaned within weeks. Treating a 2023 blog IOC blocklist hit as active malice in 2026 produces expensive false alerts!
- **Circular Intelligence Reporting (`03-12`)**: Suppose *Feed A* scrapes a false-positive CDN IP from a sandbox dump, *Feed B* mirrors *Feed A*, and *Feed C* mirrors *Feed B*. Seeing three commercial TI feeds agree on that IP represents **one unverified original datum echoed three times**, NOT three independent corroborations! Always trace IOCs back to *primary telemetry* (raw `.eml`, passive DNS packet log, CT serial number).

## 3. Running Analysis of Competing Hypotheses (`ACH`) on Infrastructure
When two domains (`portal-a.test` and `login-b.test`) share an ASN and issuing CA (`Let's Encrypt`):
- **H1 (Same Operator)**: Operated by a single organization sharing deployment pipelines.
- **H2 (Shared Third-Party Platform)**: Unrelated customers independently buying cheap hosting at the same regional VPS ISP (`AS64550`) and using default ACME certificates (`Let's Encrypt`).
Notice that common VPS ASNs + default Let's Encrypt DV certs are **completely consistent with H2 (High Base Rate)**—making them *non-diagnostic* for proving H1! Attribution requires **unusual, rare, overlapping invariants** (e.g., identical proprietary custom TLS serial clusters + overlapping non-public registration changes + aligned code signatures).

## 4. Generating & Inspecting Weighted Infrastructure Graphs (`Local processing`)

```bash
# Local processing: build a confidence-weighted evidence graph suppressing CDN/shared-NS supernodes
.venv/bin/osint-infra-graph \
  --inventory 08-network-and-infrastructure-osint/datasets/synthetic_infra/cloud_inventory.json \
  --export-json /tmp/m08_ev_graph.json \
  --svg /tmp/m08_ev_graph.svg
```

**Expected Output Summary:** Marks shared CDN nodes (`cdn-edge-1.test`) as `excluded_supernode: true`, weights concurrent private-cert or sub-allocation links explicitly, and prints an `ACH ambiguity note` whenever evidence fails to separate H1 from shared vendor hosting.

## 5. Key Takeaways & References
- Shared commercial ASNs, Let's Encrypt DV certs, and CDN IPs represent high base-rate infrastructure noise; anchor attribution solely on rare, *concurrent* multi-layer invariants validated to primary telemetry.
- MITRE `ATT&CK` Resource Development / Infrastructure Concepts & Diamond Model of Intrusion Analysis ([https://www.activeresponse.org/wp-content/uploads/2013/07/diamond.pdf](https://www.activeresponse.org/wp-content/uploads/2013/07/diamond.pdf))
- **Next Lesson:** [08-18: Professional Infrastructure Investigation Workflow](08-18-professional-infrastructure-investigation-workflow.md)
