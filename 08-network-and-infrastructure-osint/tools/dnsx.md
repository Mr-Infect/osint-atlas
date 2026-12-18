# Tool Guide: `DNSx` (ProjectDiscovery)

- **Official Documentation**: [ProjectDiscovery DNSx](https://github.com/projectdiscovery/dnsx) | **License**: MIT | **Verified**: `2026-12-17`
- **Interaction Tier**: `Authorized asset assessment` (`Direct network interaction`).

## Purpose & Safe Configuration
Fast multi-threaded DNS resolver supporting `A`, `AAAA`, `CNAME`, `MX`, `TXT`, `NS`, `PTR`, wildcard baseline elimination, and rate limits (`-rl`).

```bash
# Authorized scope ONLY: resolve candidate hostnames conservatively at 10 queries/sec
dnsx -l in_scope_hosts.txt -a -cname -resp -rl 10 -json -o validated_dns.json
```

## Critical Guardrails
- **Wildcard Baseline**: Ensure wildcard filtering (`-wd` / automated canary labels) is active so `*.org.example` doesn't pollute inventories (`08-12`).
- **Scope Enforcement**: Never point unrestricted `-w` wordlist brute-forcing at third-party infrastructure; restrict to authorized EASM scopes and conservative `-rl` limits (`08-16`).
