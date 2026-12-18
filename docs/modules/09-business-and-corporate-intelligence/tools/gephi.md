# Tool Guide: `Gephi` (Corporate Ownership & Sanctions Graphs)

*Extends [Module 06 Gephi Guide](../../06-social-media-intelligence/tools/gephi.md) for weighted equity trees.*

- **Official Documentation**: [Gephi Documentation](https://gephi.org/users/) | **License**: CDDL / GPLv3 | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing`.

## Corporate Graph Styling Rules
Import `.graphml` outputs produced by `.venv/bin/osint-corp-graph`, run *ForceAtlas 2* keeping edge weights proportional to shareholding percentage, and size nodes by *In-Degree* cleanly so multi-client registered-agent supernodes (`Suite 400`) stand out visually for analyst exclusion (`09-06`).
