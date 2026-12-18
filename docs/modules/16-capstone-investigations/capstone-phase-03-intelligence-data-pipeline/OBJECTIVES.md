# Objectives — CAP-P3-01

1. Define PIR scope, OPSEC safeguards, and authorized collection boundaries before execution.
2. Execute authenticated paginated HTTP/JSON/HTML collection cleanly against local simulated targets (`capstone_server.py`) with retry/rate discipline.
3. Preserve raw evidence and verify `SHA-256` chain-of-custody manifests (`osint-manifest`).
4. Clean and normalize multi-format records (`osint-csv-clean`, `osint-time`, `osint-extract`) into a unified local SQLite ledger.
5. Execute conflict-aware entity resolution (`osint-resolve`) rejecting the innocent collision while flagging lookalike impersonation.
6. Analyze social graphs (`osint-graph`), UTC burst timelines (`osint-temporal`), and TF-IDF narrative similarity (`osint-narrative`).
7. Synthesize an executive & technical intelligence report evaluating competing hypotheses (`H1`, `H0`, `H2`), intelligence gaps, and confidence ratings.
