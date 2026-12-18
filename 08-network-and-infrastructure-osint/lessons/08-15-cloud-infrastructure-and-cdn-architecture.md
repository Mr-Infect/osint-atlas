# Lesson 08-15: Cloud Infrastructure and CDN Architecture

**Lesson ID:** `08-15` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `08-05`, `08-10`, `08-13` | **GOSI Alignment:** `GOSI-OBJ-02`, `GOSI-OBJ-05`

## Learning Objectives
1. Explain how reverse proxies, load balancers, Anycast CDNs, and multi-tenant serverless platforms decouple public edge IPs from underlying origin compute.
2. Identify cloud storage, DNS, and SaaS patterns via passive naming conventions and authorized asset inventories.
3. Explain the legal, ethical, and analytical boundaries surrounding CDN edge masking and cloud storage exposure assessments.

---

## 1. Multi-Tenant Cloud & CDN Edge Architecture
Modern websites rarely map 1:1 from hostname to a physical rack server. Instead:
- **Anycast CDNs & Reverse Proxies**: Thousands of unrelated websites point DNS (`A`/`AAAA` or `CNAME`) to shared globally distributed edge PoPs (`203.0.113.0/24` anycast). Clients hit the nearest regional PoP over TLS, and the edge fetches origin responses over private/authenticated backbone channels.
- **Managed Cloud Building Blocks**: Organizations compose elastic VMs (`EC2`/`Compute Engine`), managed cloud DNS (`Route 53`/`Cloud DNS`), object storage (`S3`/`GCS`/`Azure Blob` endpoints), and serverless APIs whose underlying IPs belong to massive hyperscaler ASNs (`AWS`, `Google Cloud`, `Azure`) rather than the tenant company.

## 2. How Edge Architecture Impacts Attribution Accuracy
- **Shared Anycast IPs Destroy Co-Location Pivots**: Seeing `blog-a.test` and `clinic-b.example` resolve to `203.0.113.50` inside a CDN ASN proves *they both use the same CDN vendor*, zero operational relationship!
- **Elastic IP Churn**: In public cloud VMs, releasing an instance at `10:00 UTC` frees its public IPv4 address for an unrelated customer by `10:05 UTC`—making undated Shodan/Censys hits dangerously misleading.
- **Multi-Tenant Object Storage Conventions**: Authorized asset reviews track bucket/endpoint naming (`assets.org.example CNAME org-assets.storage-vendor.test`) from passive HTML, CSP headers, and DNS—ensuring internal storage permissions never allow unauthenticated public listing.

> **Ethical & Scope Boundary:** OSINT-ATLAS strictly prohibits attempting to probe, brute-force, or bypass protective edge controls (`WAF`/`CDN` origin-bypass exploits) on third-party infrastructure, or inspecting misconfigured private cloud buckets belonging to organizations outside written defensive remediation engagements. Document CDN separation accurately rather than trying to defeat protective infrastructure!

## 3. Authorized Cloud & Edge Classification (`Local processing`)

```bash
# Local processing: classify owned vs third-party CDN/SaaS edge entries in an authorized org inventory
.venv/bin/osint-infra-graph \
  --inventory 08-network-and-infrastructure-osint/datasets/synthetic_infra/cloud_inventory.json \
  --export-json /tmp/m08_graph_check.json
```

**Interpretation Guidelines:** Tag every asset record with `hosting_model`: `dedicated_owned`, `cloud_dedicated_tenant`, `shared_cdn_edge`, or `third_party_saas_cname`. Exclude `shared_cdn_edge` IP nodes from creating peer attribution edges across domains!

## 4. Key Takeaways & References
- CDNs and cloud elasticity turn raw IP addresses into ephemeral, multi-tenant transport facades; document vendor edges transparently rather than inflating weak co-ownership claims or bypassing defensive proxies.
- Cloud Security Alliance & NIST Cloud Architecture Definitions (`SP 800-145`): [https://csrc.nist.gov/publications/detail/sp/800-145/final](https://csrc.nist.gov/publications/detail/sp/800-145/final)
- **Next Lesson:** [08-16: Internet Exposure and Asset Risk Assessment](08-16-internet-exposure-and-asset-risk-assessment.md)
