# Tool Guide: `Neo4j Community Edition`

- **Official Documentation**: [Neo4j Cypher Manual](https://neo4j.com/docs/) | **License**: GPLv3 (Community Edition) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing`.

## CTI Knowledge Graph Role & Lightweight Alternative
Graph databases power `OpenCTI` and actor-campaign link exploration via declarative **Cypher** path queries (`MATCH (a:ThreatActor)-[:USES]->(t:Technique) RETURN a, t`). Lightweight 4 GB RAM systems achieve full graph traversal and Gephi export cleanly with zero Java JVM footprint via `NetworkX` or `.venv/bin/osint-dw-actors` (`GraphML` + `SVG`).
