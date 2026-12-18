# Tool Guide: Python `dnspython`

- **Official Documentation**: [dnspython ReadTheDocs](https://dnspython.readthedocs.io/) | **License**: ISC | **Verified**: `2026-12-17`
- **Interaction Tier**: `Direct network interaction` (`dns.resolver`) OR `Local processing` (`dns.zone`, `dns.message.from_wire()`).
- **Environment Status**: Optional install (`dnspython` external package; OSINT-ATLAS provides zero-dep stdlib `osint-dns` CLI for core zone/log/TTL verification without extra dependencies!).

## Usage Pattern (`Direct network request` for Benign Documentation Domain)
```python
# Requires optional dnspython package; read-only TXT query on example.org
import dns.resolver  # type: ignore[import-not-found]
answers = dns.resolver.resolve("example.org", "TXT")
print([r.to_text() for r in answers])
```

## Limitations & Alternatives
Live resolver queries obey upstream timeouts/UDP blocks unless wrapped in explicit rate limiters; `osint-dns` parses local DNS JSON fixtures and wraps `dig` cleanly with zero external Python wheels required (`LAB-08-02`).
