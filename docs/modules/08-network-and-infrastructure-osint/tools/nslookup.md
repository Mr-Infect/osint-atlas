# Tool Guide: `nslookup`

- **Official Documentation**: [ISC BIND `nslookup`](https://bind9.readthedocs.io/en/latest/manpages.html#nslookup-query-internet-name-servers-interactively) / Microsoft Docs | **License**: MPL-2.0 (`bind9-dnsutils`) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Direct network interaction` | **Host Status**: Installed at `/usr/bin/nslookup`.

## Purpose & Key Options
Cross-platform interactive or single-shot DNS resolver diagnostic tool pre-installed on Windows, macOS, and Linux—handy when `dig` is unavailable in restricted enterprise endpoints.

```bash
# External network request (benign documentation domain example.org):
nslookup -type=MX example.org
nslookup -type=TXT example.org 1.1.1.1
```

## Interpretation & Limitations
`Non-authoritative answer:` indicates cached recursive output. `nslookup` omits detailed DNSSEC validation flags (`AD`), `TTL` values, and EDNS sections by default unless switched to `-debug` mode—making `dig` strongly preferred for forensic evidence capture (`08-04`, `LAB-08-02`).
