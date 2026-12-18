# Cryptocurrency & Blockchain Analytics Guide

Supports Lessons `10-24`–`10-26`, `SOP-DW-12`, and `LAB-10-13`:

## 1. Transparent Ledger Graph Rules
- **UTXO Inputs vs. Outputs (`Bitcoin`)**: An outgoing transfer spends discrete input UTXOs cleanly in whole units returning leftover satoshis minus miner fee to a **change output**.
- **Account Nonce + Event Logs (`Ethereum / EVM`)**: Tracks native transfers plus `ERC-20` smart-contract `Transfer` event logs cleanly.

## 2. Clustering Heuristics vs. False Positives
1. *Multi-Input Co-Spend*: Breaks cleanly whenever **CoinJoin** or **custodial exchange batching** combines multiple distinct owners' inputs inside one transaction.
2. *Custodial Exchange Boundary*: Public on-chain attribution **terminates at the exchange deposit address** (`VASP KYC` boundary; `10-26`). Never assert personal civil identity directly from raw chain addresses!
