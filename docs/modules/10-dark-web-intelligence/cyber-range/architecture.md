# Dark Web Cyber Range Architecture

```mermaid
flowchart LR
    A["Student / Safe Collector (127.0.0.1)"] --> B["Range Gateway (127.0.0.1:8780)"]
    B --> S1["1. Fictional Forum (/forum)"]
    B --> S2["2. Search Index (/search)"]
    B --> S3["3. Exposure Portal (/exposure)"]
    B --> S4["4. CTI STIX Feed (/feed)"]
    B --> S5["5. Advisory Mirror (/advisory)"]
    B --> S6["6. Historical Archive (/archive)"]
    B --> S7["7. Blockchain Simulator (/blockchain)"]
    B --> S8["8. Evidence & PGP Service (/evidence)"]
```

- **Isolation Guarantees**: No external outbound sockets, internal Docker bridge `internal: true` option when containerized, deterministic datasets resettable cleanly in `< 1s`, zero JavaScript tracking or external CDN assets.
