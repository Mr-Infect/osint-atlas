# Tool Guide: Python `ipaddress` (Stdlib)

- **Official Documentation**: [Python Standard Library `ipaddress`](https://docs.python.org/3/library/ipaddress.html) | **License**: PSF License | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (Built into Python 3.3+ stdlib; used directly inside `osint-asn`).

## Core Classes & OSINT Safety Helpers
- `ipaddress.ip_network("198.51.100.193/26", strict=False)` -> returns normalized `198.51.100.192/26`, `.network_address`, `.broadcast_address`, `.num_addresses`.
- `net_small.subnet_of(net_large)`: Tests prefix containment (essential for RIR sub-allocation checks & longest-prefix match!).
- `ip.is_private`, `ip.is_reserved`, `ip.is_global`: Safely separates RFC 1918 / RFC 5737 / RFC 3849 lab addresses from public routes (`08-03`, `LAB-08-01`).

```python
import ipaddress
net = ipaddress.ip_network("198.51.100.193/26", strict=False)
print(net.network_address, net.broadcast_address, net.num_addresses - 2)
```
