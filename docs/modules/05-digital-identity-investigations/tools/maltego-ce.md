# Tool Guide: Maltego Community Edition (CE)

- **Official Documentation / Portal:** https://docs.maltego.com/
- **Vendor / License:** Maltego Technologies (Proprietary EULA; Community Edition free tier with transform/entity limits)
- **Maintenance Status:** Actively maintained (Last verified: `2026-12-17`)
- **Supported OS:** Linux, Windows, macOS (requires Java runtime + free community account login)
- **Associated Module & Labs:** Module 05 (`05-02`, `05-06`), `LAB-05-01` (offline CSV/JSON graph alternative)

## 1. Purpose & Architecture
Maltego CE is an interactive **entity-transform link-analysis desktop client**. Rather than storing raw tabular records, it models an investigation as a typed graph (`EmailAddress`, `Person`, `Alias`, `Domain`, `PhoneNumber`) where right-click **Transforms** query local scripts or remote Transform Hub APIs (`TRX` servers) and return derived entities onto the canvas.

```
[Local Canvas: Seed Entity] --(Transform Request XML/JSON)--> [Remote Hub / Local Python Transform]
         ^                                                                    |
         +---------------[Emitted Derived Entities & Link Labels]-------------+
```

## 2. Internal Working Principles & Free-Tier Limits
- **Community Edition Limits**: Historically capped around **12 returned entities per transform** on built-in public transforms and rate-limited against commercial Hub transforms; suitable for small-scale learning graphs, **not** 100k-row entity resolution.
- **Local Transforms (`OSINT-ATLAS Pattern`)**: You can write Python scripts returning Maltego XML/CSV schemas locally without transmitting case selectors to external cloud transform servers!
- **Import/Export (`CSV` / `GraphML`)**: Export resolved edges from `osint-resolve` or `osint-graph` as CSV/GraphML and open locally inside Maltego CE strictly as a read-only visualization layer.

## 3. Common Investigation Errors & When NOT to Use Maltego CE
- **Unbounded Transform Chaining ("Hairball Explosion")**: Running "All Transforms" on a common webmail address or generic domain produces thousands of unrelated hubs and leaks case selectors to dozens of third-party transform servers simultaneously!
- **When NOT to use Maltego CE**:
  - Do **not** run remote cloud Hub transforms on sensitive client/corporate PII without checking data-processing agreements (transforms transmit query strings externally).
  - Do **not** use Maltego CE for batch probabilistic matching across 10,000+ rows—use `osint-resolve` + `SQLite` / `RapidFuzz` first, then visualize only confirmed/review clusters.

## 4. Free Open-Source Alternatives
- `osint-resolve` + `NetworkX` (`Local processing`, zero account required, deterministic scripts)
- **Gephi** (`GPLv3`, scalable desktop graph rendering) and **Cytoscape** (`LGPLv2.1`).

## 5. Verification Command (`Local processing` Alternative)
```bash
# Command Type: Local processing (builds entity links locally without external cloud transform leakage)
.venv/bin/osint-resolve \
  05-digital-identity-investigations/datasets/synthetic-identities-small/identities.csv \
  --threshold 0.72 \
  -o /tmp/maltego-alt-links.json
```
