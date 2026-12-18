# Case Study CS-10-07: Synthetic Blockchain Transaction Graph Analysis

**Case ID:** `CS-10-07` | **Status:** Fictional Educational Ledger Scenario | **Related Lessons:** `10-24`, `10-25`, `10-26`

## 1. Scenario & Requirements
Using offline synthetic ledger `synthetic_blockchain.json` (`LAB-10-13`), trace a fictional `4.10 BTC` extortion payment (`addr_extort_1`) through intermediate UTXO consolidations while accurately accounting for CoinJoin and regulated exchange boundaries.

## 2. Graph Reconstruction (`osint-dw-chain`)
- **Hop 1 (`TX_101`)**: `addr_extort_1` (`4.10`) merged via multi-input spending with `addr_extort_2` (`1.40`) into `TX_102`, transferring `5.20` toward `addr_inter_9` (`change: 0.299` to `addr_chg_1`). -> Supports moderate co-spend linkage between `extort_1`, `extort_2`, and `chg_1`.
- **Hop 2 (`TX_205`)**: `addr_inter_9` enters a **5-input / 5-output equal-denomination CoinJoin transaction (`1.00` each)**! Any downstream co-spend merge across `TX_205` participants yields false attribution (`blocked cleanly by osint-dw-chain heuristic guard!`).
- **Off-Chain Exit (`TX_300` alternative path)**: Parallel `0.299` trace enters labeled custodial hub `VASP_Exchange_Deposit_77` (`KYCed exchange` boundary).

## 3. Findings & Boundaries
- Document pre-CoinJoin co-spend cluster confidently (`Moderate–High Confidence`), explicitly terminate naive co-spend tracing at collaborative CoinJoin `TX_205`, and hand off regulated `VASP` cluster reference solely through lawful compliance channels (`10-26`).
