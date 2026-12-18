# Lesson 08-08: Internet Registries and IP Allocation

**Lesson ID:** `08-08` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `08-03`, `08-07` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Map the five Regional Internet Registries (`ARIN`, `RIPE NCC`, `APNIC`, `LACNIC`, `AFRINIC`) under `IANA` number governance.
2. Distinguish top-level ISP IP allocations (`ALLOCATED PA`), customer sub-assignments (`ASSIGNED PA/PI`), and Provider-Independent (`PI`) blocks inside RIR RDAP/WHOIS records.
3. Explain why RIR registration coordinates, organization labels, and abuse contacts reflect *administrative stewardship* rather than real-time physical location or user identity.

---

## 1. Global IP Number Governance Hierarchy
Unlike domains (managed via ICANN registries and commercial registrars), IPv4/IPv6 prefixes and Autonomous System Numbers (`ASNs`) are allocated regionally by **IANA** to **five non-profit Regional Internet Registries (`RIRs`)**:

| RIR | Geographic Service Region | Primary RDAP / Database Endpoint | Notable Record Traits |
|---|---|---|---|
| **ARIN** | North America, Caribbean portions, Antarctica | `https://rdap.arin.net/registry/` | Clear separation of `NetRange` parents vs `Customer` (`REASSIGNED`) records |
| **RIPE NCC** | Europe, Middle East, parts of Central Asia | `https://rdap.db.ripe.net/` | Rich `inetnum`, `mnt-by`, `route`/`route6` IRR objects inside RIPE DB |
| **APNIC** | Asia-Pacific | `https://rdap.apnic.net/` | Some National Internet Registries (`NIRs`, e.g., `JPNIC`, `CNNIC`) manage sub-allocations |
| **LACNIC** | Latin America & Caribbean | `https://rdap.lacnic.net/rdap/` | `BR`/`MX` national NIRs (`Registro.br`) manage substantial regional blocks |
| **AFRINIC** | Africa | `https://rdap.afrinic.net/rdap/` | Standard RIR `inetnum` and `aut-num` hierarchy |

Because legacy early-internet `/8` blocks sometimes transfer globally across regions via IPv4 transfer markets, always query **IANA's RDAP IPv4/IPv6 Bootstrap** (`https://data.iana.org/rdap/ipv4.json`) rather than guessing an RIR strictly from IP geolocation!

## 2. Interpreting Parent Allocations vs. Customer Sub-Assignments
Consider a hosting provider assigned `198.51.100.0/24` by an RIR (`ALLOCATED PA`, Provider-Aggregatable):
- If the analyst queries `198.51.100.45`, the *broad parent block* shows `Example Telecom ISP`.
- However, a **more-specific sub-assignment** (`SWIP` / `inetnum`: `198.51.100.40/29`) may show `Civic Monitoring Group` as the direct lessee of those 8 IPs!
- **Provider-Independent (`PI`) Space**: Held directly by large enterprises/universities via RIR membership (`direct assignment`), portable if they switch upstream ISPs—high organizational persistence!

## 3. Practical Inspection (`Local processing` + Read-Only RDAP Note)

```bash
# Local processing: parse RIR IP/ASN RDAP fixtures with parent vs sub-allocation resolution
.venv/bin/osint-rdap 08-network-and-infrastructure-osint/datasets/synthetic_infra/rir_ip_rdap.json
```

**Expected Interpretation:** Verify `startAddress` / `endAddress` / `cidr0_cidrs` width, `type` (`DIRECT ALLOCATION` vs `REASSIGNED`), `remarks` / `abuse` role emails (`abuse@...`), and `last changed` date. Watch for **IP leasing brokers** whose names appear on leased blocks used temporarily by unrelated VPN providers or cloud customers.

## 4. Critical Limitations: Geolocation & Stale Contacts
1. **RIR Address != Server Location**: A corporation headquartered in Toronto (`ARIN`) frequently anycasts or deploys servers in Frankfurt and Tokyo using its home-registered IP prefix; trusting RIR headquarters addresses for server geolocation causes 5,000-km errors!
2. **Stale Organizational Mergers**: Legacy RIR `org-name` records often keep acquired company names for years after corporate buyouts unless `mnt-by` maintainers update them.
3. **Reseller & VPN Masking**: `abuse@cloud-host.test` identifies who owns the IP block allocation, *not* which individual customer rented a \$5/month VM at 14:00 UTC.

## 5. Key Takeaways & References
- Always check for **most-specific sub-assignments** inside parent RIR ISP ranges (`198.51.100.40/29` inside `198.51.100.0/24`) and treat RIR country fields as administrative jurisdiction, not physical geolocation.
- IANA RIR Bootstrap Registries ([https://www.iana.org/assignments/rdap-json-values/rdap-json-values.xhtml](https://www.iana.org/assignments/rdap-json-values/rdap-json-values.xhtml)) & RIPEstat Docs ([https://stat.ripe.net/docs/](https://stat.ripe.net/docs/))
- **Next Lesson:** [08-09: Autonomous Systems and BGP](08-09-autonomous-systems-and-bgp.md)
