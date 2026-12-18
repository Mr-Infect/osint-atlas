# Lesson 08-03: IP Addressing, CIDR, and Subnetting

**Lesson ID:** `08-03` | **Estimated Study Duration:** 105 minutes | **Prerequisites:** `08-02` | **GOSI Alignment:** `GOSI-OBJ-03`, `GOSI-OBJ-05`

## Learning Objectives
1. Compute network addresses, broadcast addresses, subnet masks, and usable host counts manually in binary and decimal for any IPv4 CIDR block.
2. Compress, expand, and calculate interface counts across IPv6 prefix notation (`2001:db8::/32`, `/48`, `/64`).
3. Distinguish documentation ranges (`RFC 5737`, `RFC 3849`) and route aggregation boundaries when clustering IP assets.

---

## 1. Introduction: Why CIDR Math Matters in OSINT
When RIRs, BGP tables, or firewall logs display `198.51.100.128/26` or `2001:db8:42::/48`, analysts must know immediately which individual IPs fall inside that administrative container, how large the subnet is, and whether two observed hosts share a narrow dedicated server allocation (`/29` hosting customer block) or sit miles apart inside a giant ISP residential `/16` pool.

Legacy **Classful Addressing** (Class A `/8`, B `/16`, C `/24`) wasted massive address space until **Classless Inter-Domain Routing (`CIDR`, `RFC 4632`)** replaced rigid octets with a variable bit-prefix mask `/N`.

## 2. Internal Binary Mechanics & Worked IPv4 Calculations
An IPv4 address consists of `32 bits` arranged as 4 unsigned 8-bit octets (`0–255`):
- Prefix length `/N` reserves the leftmost `N` bits as the **Network Prefix** and leaves `32 - N` bits for **Host Identifiers**.
- **Total Addresses** in a `/N` block = $2^{(32 - N)}$.
- **Usable Hosts** (standard subnets) = $2^{(32 - N)} - 2$ (subtracting all-zeros *Network Address* and all-ones *Broadcast Address*; `/31` point-to-point links permit 2 addresses under `RFC 3021`).

### Worked Example 1: Analyze `198.51.100.193/26`
1. **Host Bits**: `32 - 26 = 6` bits -> block size = $2^6 = 64$ addresses; usable hosts = `64 - 2 = 62`.
2. **Subnet Mask**: First 26 bits = `1` -> `255.255.255.192` (`11111111.11111111.11111111.11000000`, since `128 + 64 = 192`).
3. **Locate Block Multiple**: Last octet blocks step by `64`: `[0..63]`, `[64..127]`, `[128..191]`, `[192..255]`. Since `193` falls in `[192..255]`:
   - **Network ID**: `198.51.100.192`
   - **First Usable Host**: `198.51.100.193`
   - **Last Usable Host**: `198.51.100.254`
   - **Broadcast IP**: `198.51.100.255`

### Worked Example 2: Aggregate Two Adjacent `/25` Blocks
Suppose RDAP lists `203.0.113.0/25` (`0–127`) and `203.0.113.128/25` (`128–255`) under the same organization. Since bit `128` flips (`0` vs `1`) while bits `0..23` match identically, route aggregation merges them cleanly into **`203.0.113.0/24`**. *Trap:* `203.0.113.64/26` and `203.0.113.128/26` CANNOT merge into a single valid `/25` because they cross the `128` bit boundary!

## 3. IPv6 Notation, Compression & Prefix Hierarchy
An IPv6 address contains `128 bits` written as 8 colon-separated 16-bit hexadecimal groups (`hextets`). Two strict canonical compression rules (`RFC 5952`):
1. Drop leading zeros in each group (`0db8` -> `db8`, `0000` -> `0`).
2. Replace **at most ONE** longest contiguous run of all-zero groups with `::` (using lowercase hex `a–f`).

**Example Expansion (`2001:db8:a::1f/48` -> full 8 groups):**
`2001:0db8:000a:0000:0000:0000:0000:001f`
- `/32` = Typical RIR ISP allocation block (`2001:db8::/32`).
- `/48` = Standard enterprise site allocation (`65,536` `/64` LAN subnets!).
- `/64` = Standard single LAN segment ($2^{64}$ interface IDs).

## 4. Verification Using Python `ipaddress` & `osint-asn` (`Local processing`)

```bash
# Local processing: calculate IPv4/IPv6 CIDR bounds and documentation status safely offline
.venv/bin/osint-asn cidr 198.51.100.193/26 2001:db8:42::1/48
```

**Expected Output Summary:** Reports `network_address: "198.51.100.192/26"`, `broadcast_address: "198.51.100.255"`, `usable_hosts: 62`, `classification: "TEST-NET-2 Documentation (RFC 5737)"`, and `2001:db8:42::/48` expanded form (`RFC 3849 Documentation`).

## 5. Common Mistakes & Analytical Limitations
- **Scanning Brute Guesswork**: Assuming adjacent IP `198.51.100.43` belongs to the owner of `198.51.100.42`. In cloud VPS hosting, each `/32` can lease independently to completely unrelated tenants!
- **Misapplying `/30` vs `/31`**: Modern backbone router links often use `/31` (`2` addresses, no wasted broadcast), whereas standard LAN calculations expect `2^h - 2`.

## 6. Knowledge Check & References
1. *Question:* What is the broadcast address of `192.0.2.128/28`? *Answer:* `32 - 28 = 4` -> size `16` -> `128 + 15 = 143` -> **`192.0.2.143`**.
- IETF `RFC 4632` (CIDR) & `RFC 5952` (IPv6 Canonical Representation): [https://datatracker.ietf.org/doc/html/rfc4632](https://datatracker.ietf.org/doc/html/rfc4632)
- **Next Lesson:** [08-04: DNS Architecture and Resolution](08-04-dns-architecture-and-resolution.md)
