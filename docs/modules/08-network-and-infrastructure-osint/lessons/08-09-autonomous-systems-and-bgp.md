# Lesson 08-09: Autonomous Systems and BGP

**Lesson ID:** `08-09` | **Estimated Study Duration:** 110 minutes | **Prerequisites:** `08-03`, `08-08` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Explain Autonomous System Numbers (`ASNs`), `BGP-4` path-vector routing (`RFC 4271`), transit vs. peering economics, and Internet Exchange Points (`IXPs`).
2. Read `AS_PATH` sequences, detect path prepending and longest-prefix specificity rules, and distinguish accidental route leaks from BGP origin hijacks.
3. Validate route announcements cryptographically against **RPKI Route Origin Authorizations (`ROA`, `RFC 6811`)** using `RouteViews` and `RIPE RIS` fixtures.

---

## 1. Autonomous Systems & Economic Routing Relationships
The public internet is not one flat cloud; it is a mesh of roughly 75,000 independent networks called **Autonomous Systems (`ASes`)**, each governed by a single unified routing policy and assigned a unique **16-bit (`1–64511`) or 32-bit (`131072+`) ASN** (`RFC 6793`, with private/doc ASNs `64512–65534` and `65536–65551` reserved for labs).

![BGP AS_PATH Transit Peering and RPKI ROV](../assets/bgp-as-path-and-rpki-rov.svg)

Networks interconnect using two commercial models governed by **Valley-Free Routing**:
- **Customer-to-Provider (Transit)**: A customer network pays an upstream Tier-1/Tier-2 ISP (`AS64512`) to announce its prefixes globally and haul traffic anywhere.
- **Settlement-Free Peering (`IXP` / Direct Private Interconnect)**: Two networks exchange traffic exclusively for *themselves and their downstream customers* without charging per gigabyte—never advertising Provider A's routes across Provider B to become a free transit backbone!

## 2. Border Gateway Protocol (`BGP-4`) & Reading `AS_PATH`
Because BGP selects routes primarily by **Longest Prefix Match** (preferring a `/24` announcement over a covering `/16` supernet!) followed by shortest **`AS_PATH`** hop count, inspecting collector routing tables (`RouteViews`, `RIPE RIS`) reveals *who physically carries packets to an IP*.

**Reading an `AS_PATH` (`left -> right`):**
`Prefix: 198.51.100.0/24  |  AS_PATH: [64510, 64512, 64520]`
- Leftmost (`AS64510`): Route collector peer observing the path.
- Middle (`AS64512`): Upstream transit carrier forwarding traffic.
- Rightmost (`AS64520`): **Origin ASN** injecting `198.51.100.0/24` into global BGP.
- **AS-Path Prepending (`[64510, 64512, 64520, 64520, 64520]`)**: Deliberately repeating your own ASN shifts inbound traffic away from a secondary backup circuit toward your primary ISP!

## 3. BGP Route Hijacks, Leaks & RPKI Route Origin Validation (`ROV`)
Historically, BGP ran completely on mutual trust—a typo or unauthorized configuration by `AS64599` advertising someone else's prefix propagated worldwide:
- **BGP Origin Hijack / Typo**: `AS64599` originates `198.51.100.0/24` (or a more-specific `/24` inside `198.51.100.0/22`) without authorization from the legitimate holder (`AS64520`).
- **Route Leak (`RFC 7908`)**: A multi-homed customer accidentally re-advertises routes learned from Upstream Provider A into Upstream Provider B, sucking regional traffic through an undersized customer link (origin ASN stays intact, *transit path* violates valley-free rules!).

**RPKI (`Resource Public Key Infrastructure`, `RFC 6480` / `6811`)** gives RIR allocation holders cryptographic certificates to sign **Route Origin Authorizations (`ROAs`)** stating: *"ASN `AS64520` is permitted to originate `198.51.100.0/24` up to `maxLength: 24`."* Routers performing **Route Origin Validation (`ROV`)** assign three unambiguous states:
1. **`Valid`**: Exact/covered prefix matches an active ROA ASN *and* prefix length `<= maxLength`.
2. **`Invalid` (`Invalid_ASN` or `Invalid_Length`)**: Conflicting ROA exists for that IP block, signaling unauthorized origin or unauthorized `/25` de-aggregation -> ROV-enforcing routers **drop** it!
3. **`NotFound` (`Unknown`)**: No covering ROA published yet for the prefix.

## 4. Worked Local Analysis (`Local processing`)

```bash
# Local processing: analyze synthetic BGP paths and RPKI ROA rules without touching live routers
.venv/bin/osint-asn bgp \
  08-network-and-infrastructure-osint/datasets/synthetic_infra/bgp_routes.json \
  --roa 08-network-and-infrastructure-osint/datasets/synthetic_infra/rpki_roas.json
```

**Interpretation Guidelines:** Notice why RPKI ROAs protect *origin authorization* (`Invalid_ASN` / `Invalid_Length`), whereas an attacker forging a fake transit hop appended *in front* of the legitimate origin (`AS_PATH` manipulation) passes naive origin-only ROA checks unless detected by collector topology monitors or emerging **`BGPsec` / `ASPA`** mechanisms!

## 5. Limitations & Ethical Boundaries
- **Collector Visibility Bias**: `RouteViews` and `RIPE RIS` observe routes from participating collector peers; missing a niche regional backup route does not confirm it doesn't exist locally.
- **Boundary**: OSINT practitioners observe public collector histories defensively; *never* alter routing advertisements or experiment outside authorized lab simulators.

## 6. Key Takeaways & References
- Read `AS_PATH` rightmost for Origin ASN, watch for `/24` more-specific de-aggregation anomalies, and apply RPKI `ROA` (`Valid` / `Invalid_ASN` / `Invalid_Length` / `NotFound`) triage.
- IETF `RFC 4271` (`BGP-4`, [https://datatracker.ietf.org/doc/html/rfc4271](https://datatracker.ietf.org/doc/html/rfc4271)) & `RFC 6811` (`ROV`, [https://datatracker.ietf.org/doc/html/rfc6811](https://datatracker.ietf.org/doc/html/rfc6811)); RouteViews ([http://www.routeviews.org/](http://www.routeviews.org/))
- **Next Lesson:** [08-10: TLS and X.509 Certificate Architecture](08-10-tls-and-x509-certificate-architecture.md)
