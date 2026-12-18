# Tool Guide: `curl` (HTTP/TLS Infrastructure Extension)

*Extends [Module 04 `curl` Guide](../../04-data-collection-and-processing/tools/curl-and-wget-data-collection.md) for Module 08 infrastructure profiling.*

- **Official Documentation**: [curl Manpage](https://curl.se/docs/manpage.html) | **License**: curl/MIT | **Verified**: `2026-12-17`
- **Interaction Tier**: `Direct network interaction` (or `Local processing` against loopback services) | **Host Status**: Installed at `/usr/bin/curl`.

## Infrastructure Flags
- `-I` (`--head`): Fetch response headers only (`Server`, `Via`, `CSP`, `Location`).
- `-v`: Expose TLS handshake negotiation, ALPN (`h2` vs `http/1.1`), presented certificate CN/SAN, and HTTP headers together.
- `--resolve host:443:127.0.0.1`: Force SNI + TLS `Host` resolution to an isolated lab container without modifying `/etc/hosts`!

```bash
# External network request (read-only header trace on reserved example.org):
curl -sSI https://example.org
```

## Limitations & Safety
Some origin servers handle `HEAD` differently from `GET` (returning `405` or stripping security headers); verify status codes carefully and restrict `-L` / active probes strictly to authorized targets (`08-13`).
