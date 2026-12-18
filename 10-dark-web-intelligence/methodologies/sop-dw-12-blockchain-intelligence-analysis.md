# SOP-DW-12: Blockchain Intelligence Analysis

- **Purpose**: Reconstruct synthetic or public UTXO/account ledger flows, isolate CoinJoin/exchange batching boundaries, and verify address label provenance.
- **Scope & Authorization**: Authorized internal security/OSINT scope only (`ETHICS.md`).
- **Prerequisites**: Ledger export or synthetic fixture (`synthetic_blockchain.json`).
- **Recommended Tools**: `osint-dw-chain`

## Decision Workflow

```mermaid
flowchart LR
    A["Start: SOP-DW-12"] --> B["Map UTXO Inputs/Outputs -> Check Co-Spend vs CoinJoin Break -> Stop At Regulated VASP -> Report Confidence"] --> C["Quality & Manifest Audit"]
```

## Mandatory Quality Checks & Limitations

- Verify provenance timestamps (`UTC`), `SHA-256` manifest integrity, and separation of facts vs inference.
- **Stop Condition / Limitation**: Never infer real civilian identities or teach transaction concealment/sanctions evasion.
