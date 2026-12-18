# Tool Guide: University of Oregon `RouteViews`

- **Official Documentation**: [RouteViews Project](http://www.routeviews.org/) | **License**: Free Public Research Data (University of Oregon) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` (historical BGP RIBs & MRT update archives).

## Architecture & Investigative Value
Operating since 1995, RouteViews collects real-time BGP routing tables (`RIBs`, every 2 hours) and `UPDATE` streams (every 15 minutes) from hundreds of peering routers worldwide in binary **MRT format (`RFC 6396`)**—parsed cleanly with Python (`pybgpstream`) or `bgpdump`.
- Uncovers **historical prefix hijacks**, transient route leaks, and which transit ISPs carried traffic to a prefix on a past incident date.

## Limitations & Alternatives
MRT snapshots cover participating peer vantage points only; regional intra-country peering paths not exported to RouteViews remain unobserved. Complement with **RIPE RIS** and local offline checks via `osint-asn` (`08-09`, `LAB-08-04`).
