# Tool Guide: `RIPE RIS` (`Routing Information Service` & `RIS Live`)

- **Official Documentation**: [RIPE RIS Documentation](https://www.ripe.net/analyse/internet-measurements/routing-information-service-ris/) | **License**: RIPE NCC Open Research Data | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection`.

## Architecture & Use Cases
Complementing RouteViews with heavy European, Middle Eastern, and global Route Collector (`rrc00`–`rrc26`) coverage, **RIPE RIS** archives BGP dumps every 8 hours alongside real-time WebSocket streaming (**RIS Live**) for prefix/ASN anomaly research (`08-09`, `LAB-08-04`).

## Analytical Limitations
Like all BGP route collectors, RIS reflects control-plane reachability announcements rather than actual data-plane packet flow; an ISP might announce a route yet filter packets or alter forwarding via MPLS traffic engineering.
