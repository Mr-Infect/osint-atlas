# Tool Guide: `Shodan`

- **Official Documentation**: [Shodan Help & API Docs](https://developer.shodan.io/api) | **License**: Commercial SaaS (Limited free web queries; paid membership/API credits for bulk filters) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (queries Shodan's cached internet scan corpus, *not* direct target scanning by the investigator).

## Search Filters & Investigative Value
Shodan indexes public IP banners, TLS certificates, HTTP titles, and `http.favicon.hash`:
- `net:198.51.100.0/24` / `asn:AS64520`: Inspect historical exposed banners inside an authorized CIDR/ASN.
- `ssl.cert.subject.cn:"org.example"`: Locate hosts presenting matching certificate subjects.

## Limitations & Free Alternatives
- **Staleness & Cloud Churn**: Shodan banner timestamps can trail live host decommissioning or elastic IP reassignments by days or weeks; always verify date metadata (`timestamp`) and treat old snapshots carefully (`08-16`, `08-17`).
- **Free Access**: Unauthenticated web/API search restricts filter depth (`net:`, `vuln:`) and pagination; local offline labs use mocked JSON banner schemas cleanly (`LAB-08-08`).
