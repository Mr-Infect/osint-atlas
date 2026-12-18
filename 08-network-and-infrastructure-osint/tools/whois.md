# Tool Guide: `whois` CLI Client

- **Official Documentation**: [Marco d'Itri `whois` (`RFC 3912`)](https://manpages.debian.org/unstable/whois/whois.1.en.html) | **License**: GPL-2.0 | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (queries TLD/RIR registry TCP port 43, *not* target hosts; note third-party logging!)
- **Host Status**: Optional OS package (`sudo apt install whois`; not pre-installed on minimal container hosts; `osint-rdap` provides full offline/RDAP parity).

## Architecture & Important Notes
`whois` connects over cleartext TCP port `43` to registry referrals (`whois.iana.org` -> registrar/RIR servers). Output is free-form unstructured text varying dramatically across registries (`Verisign`, `RIPE` RPSL objects, `ARIN` NetRange).

```bash
# External network request (read-only registry query against reserved domain):
whois example.org
```

## Limitations & Alternatives
- **Limitations**: Cleartext transport, inconsistent multi-line syntax, strict per-IP rate blocks, and heavy GDPR redaction on modern gTLDs (`08-07`).
- **Preferred Replacement**: HTTPS JSON **`RDAP`** (`curl` + `Accept: application/rdap+json`, or `.venv/bin/osint-rdap`) for structured `events`, `status`, and RIR parsing (`LAB-08-03`).
