# Tool Guide: `host`

- **Official Documentation**: [ISC BIND `host` Manual](https://bind9.readthedocs.io/en/latest/manpages.html#host-dns-lookup-utility) | **License**: MPL-2.0 (`bind9-host`) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Direct network interaction` | **Host Status**: Installed at `/usr/bin/host`.

## Commands & Interpretation
Compact human-readable DNS client automatically querying `A`, `AAAA`, and `MX` by default when no `-t` record type flag is given:

```bash
# External network request (benign reserved domain example.org):
host example.org
host -t CAA example.org
```

## Limitations & Alternatives
Omits raw packet headers, query duration, and `TTL` counters unless `-a` / `-v` flags are enabled. Prefer `dig` or `osint-dns` when structured JSON evidence and TTL tracking are required (`LAB-08-02`).
