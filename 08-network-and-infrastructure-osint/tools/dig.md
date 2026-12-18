# Tool Guide: `dig` (Domain Information Groper)

- **Official Documentation**: [ISC BIND 9 `dig` Manual](https://bind9.readthedocs.io/en/latest/manpages.html#dig-dns-lookup-utility) | **License**: MPL-2.0 (`bind9-dnsutils`) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Direct network interaction` (or `Local processing` when pointed at a loopback lab resolver `127.0.0.1 -p 5353`)
- **Host Status**: Installed at `/usr/bin/dig`.

## Architecture & Important Parameters
`dig` transmits raw DNS wire queries over UDP/53 (falling back to TCP/53 on truncated `TC=1` replies) and prints full packet sections: `HEADER` (`status`, `flags`), `QUESTION`, `ANSWER`, `AUTHORITY`, `ADDITIONAL`, and query timing.
- `+trace`: Walks delegations iteratively from Root (`.`) -> TLD -> Authoritative nameserver, bypassing recursive caches.
- `+dnssec`: Sets `DO` bit to request `RRSIG` signatures alongside answer RRsets.
- `+short`: Prints bare answer records (useful for piping; **loses TTL, flags, and NODATA visibility!**).
- `-x <ip>`: Automatically formats `in-addr.arpa` / `ip6.arpa` reverse `PTR` queries.

## Safe Commands & Interpretation
```bash
# External network request (benign documentation domain example.org, read-only):
dig example.org ANY +noall +answer
dig +trace example.org A
dig @127.0.0.1 -p 5353 portal.org.example TXT +dnssec  # Local laboratory activity
```
Always inspect `flags:` (`aa` = authoritative, `ad` = DNSSEC validated, `ra` = recursive cache) and `status:` (`NOERROR` vs `NXDOMAIN` vs `SERVFAIL`).

## Limitations, Alternatives & Labs
- **Limitations**: Cleartext `UDP/53` leaks queried names across local networks (`02-06`); uncached direct queries against target nameservers log investigator IP/timestamp.
- **Alternatives**: `kdig` (native DoT/DoH support), Python `dnspython`, or passive DNS archives when zero target contact is allowed.
- **Relevant Lab**: `LAB-08-02`
