# Tool Guide: Public Blockchain Explorers, Bitcoin Core, Ethereum RPC & `Web3.py`

- **Official Documentation**: [Bitcoin Core RPC Docs](https://developer.bitcoin.org/reference/rpc/), [Web3.py](https://web3py.readthedocs.io/) | **License**: MIT | **Verified**: `2026-12-17`
- **Interaction Tier**: `Passive collection` / `Local processing` (synthetic JSON ledgers via `.venv/bin/osint-dw-chain`).

## Practical Guidelines & OPSEC Limits
- Never paste confidential client wallet addresses into random commercial SaaS explorers without authorization (third-party portals track analyst IP queries!).
- Use local fixtures (`LAB-10-13`, `osint-dw-chain`) to compute UTXO flows, change outputs, and GraphML transaction graphs cleanly without commercial API keys or running full 600 GB archive nodes (`10-24`, `10-25`).
