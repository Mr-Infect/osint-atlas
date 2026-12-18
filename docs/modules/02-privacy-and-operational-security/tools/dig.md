# Tool Guide: `dig` (BIND 9 Utilities)

- **Tool Name**: `dig` (Domain Information Groper)
- **Purpose**: Diagnostic DNS lookup client for inspecting record types (`A`, `AAAA`, `TXT`, `MX`, `NS`, `CNAME`), authoritative vs. recursive resolver paths, TTLs, and DNSSEC flags.
- **Official Documentation**: BIND 9 ARM (<https://kb.isc.org/>) and `man dig`
- **License**: Mozilla Public License 2.0 (MPL-2.0)
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows (WSL2)
- **Architecture & Internal Working Principles**: Constructs raw DNS wire queries and sends them directly to either the host's configured stub resolver (`/etc/resolv.conf`) or an explicitly specified resolver (`@server`), printing full header flags (`qr`, `rd`, `ra`, `ad`) and response sections.
- **Installation (`Environment modification`)**: `sudo apt install -y dnsutils` (Debian/Ubuntu) or `bind-utils`.
- **Important Parameters**:
  - `@<resolver>`: Query a specific DNS resolver IP (e.g., `@127.0.0.1`).
  - `+short`: Compact answer output only.
  - `+noall +answer`: Display clean answer records with TTLs.
  - `+tcp`: Force TCP port 53 (required when routing `dig` over Tor/SOCKS wrappers like `torsocks`).
  - `+trace`: Walk delegation from root hints down to authoritative NS (**External network request** — contacts authoritative servers directly!).
- **Practical Commands (`Local processing` / `Read-only` local example)**:
  ```bash
  # Check which local resolver answered and inspect TTLs cleanly (avoid +trace on sensitive targets)
  dig @127.0.0.53 localhost A +noall +answer +comments
  ```
- **Output Interpretation**: Check the `SERVER:` line in `dig` footer output—if it shows your ISP router IP (`192.168.1.1#53`) instead of your VPN/tunnel resolver while your tunnel is active, you have confirmed a **DNS leak**!
- **Limitations & When NOT to Use**: `dig` sends unencrypted UDP/53 (`Do53`) by default unless paired with encrypted transport or `+https` (modern BIND `dig` versions). Never run `dig +trace` against a hostile target from your real IP because it directly queries the target's authoritative nameservers!
- **Free Alternatives**: `drill`, `doggo`, Python `osint-dnslog` (for offline log auditing).
- **Associated Labs**: `LAB-02-04` (`GOSI-OBJ-02`, `GOSI-OBJ-05`).
- **Last Verified Date**: `2026-12-16`
