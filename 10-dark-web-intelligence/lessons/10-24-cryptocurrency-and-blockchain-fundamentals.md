# Lesson 10-24: Cryptocurrency and Blockchain Fundamentals

**Lesson ID:** `10-24` | **Estimated Study Duration:** 90 minutes | **Prerequisites:** `10-16` | **Classification:** Financial Intelligence Specialization

## Learning Objectives
1. Explain public distributed ledgers (cryptographic hash-chained blocks, Merkle transaction trees, Proof of Work vs Proof of Stake validation, confirmation depth, transaction fees).
2. Contrast **Bitcoin's `UTXO` (Unspent Transaction Output)** model cleanly against **Ethereum's Account-Balance + Smart Contract / ERC-20 Token** model.
3. Explain why public blockchains are **pseudonymous (`transparent ledgers`), NOT anonymous**, alongside architectural differences of privacy coins cleanly.

---

## 1. Transparent Ledgers: Public Keys Are Not Secret Names
Contrary to popular myth, Bitcoin and Ethereum do **not** encrypt transaction amounts or counterparty addresses on-chain! Every valid block sits mirrored publicly worldwide containing:
- Exact sending & receiving public address hashes (`Base58Check`, `Bech32 bc1q...`, `0x...`).
- Exact transferred quantities, UTC block timestamps, transaction fees, and cryptographic ECDSA/Schnorr authorizations.

![UTXO vs Account Blockchain Architecture](../assets/utxo-vs-account-blockchain.svg)

## 2. Comparing `UTXO` (Bitcoin) vs. `Account` (Ethereum) Models

| Property | Bitcoin `UTXO` Model | Ethereum `Account` Model |
|---|---|---|
| **State Unit** | Discrete immutable coin chunks (`UTXOs`) spent **in full** (`change output` returns remainder!) | Global mutable balance per `0x...` address incremented/decremented per `nonce` |
| **Multi-Sender Batching** | Single transaction consumes multiple distinct UTXO inputs (`[in1, in2] -> [payee, change]`) | Each Externally Owned Account signs one transaction from one `from` address (plus Smart Contract internal token transfers!) |
| **Stablecoins & Tokens** | Minimal base-layer tokens | `ERC-20` smart-contract `Transfer(from, to, value)` logs (`USDT`, `USDC` — heavily frozen/tracked by issuers!) |
| **Privacy Coins (Concept)** | Zero-knowledge / ring-signature protocols (`Zcash` shielded, `Monero` stealth/RingCT) obscure public graph edges relative to transparent Bitcoin/EVM ledgers | N/A |

## 3. References & Next Steps
- Bitcoin Developer Guide ([https://developer.bitcoin.org/devguide/](https://developer.bitcoin.org/devguide/)) & FATF Virtual Assets Guidance (`SOURCES.md`).
- **Next Lesson:** [10-25: Blockchain Transaction and Graph Analysis](10-25-blockchain-transaction-and-graph-analysis.md)
