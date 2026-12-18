# Lesson 10-25: Blockchain Transaction and Graph Analysis

**Lesson ID:** `10-25` | **Estimated Study Duration:** 100 minutes | **Prerequisites:** `06-04`, `10-24` | **Classification:** Financial Intelligence Specialization

## Learning Objectives
1. Trace value flows across directed synthetic UTXO and account transaction graphs (`osint-dw-chain`), computing net inflows, outflows, change-address candidates, and indirect hops.
2. Explain foundational clustering heuristics (**Common Input Ownership / Co-Spend** and **Change-Output Detection**) alongside exact technical exceptions (`CoinJoin`, `PayJoin`, `Exchange Batch Payouts`).
3. Evaluate off-chain address attribution labels strictly by provenance and corroborate before reporting.

---

## 1. Heuristic Clustering vs. Confirmed Attribution
When tracing synthetic extortion proceeds (`LAB-10-13`), investigators distinguish **certain on-chain mathematics** from **probabilistic clustering heuristics**:
- **Observed Fact (`100% Certainty`)**: Transaction `TX_02` consumed `UTXO A1 (3.0)` and `UTXO A2 (1.5)` paying `4.1` to `addr_extort` and `0.399` to `addr_change` (`0.001` implicit fee).
- **Heuristic Inference (`Co-Spend / Common Input Ownership`)**: Historically, combining `A1` and `A2` into one transaction suggested the same wallet controlled both keys to sign both inputs.
- **Change-Address Heuristics**: An output returning an odd fractional decimal to a **brand-new unspent address** alongside a round payment output often marks wallet change returning cleanly back to sender control.

## 2. Where Heuristics Break Catastrophically
1. **Collaborative Transactions (`CoinJoin`, `PayJoin`)**: Unrelated privacy-wallet participants combine inputs inside *one* transaction intentionally—falsely merging innocent strangers if naive co-spend clustering runs unchecked!
2. **Custodial Exchange Hot Wallets & Payment Processors**: Regulated exchanges bundle withdrawals for dozens of separate users into massive multi-input/multi-output transactions; connecting an address to an exchange *deposit hot wallet* terminates direct entity tracing at that regulated off-ramp boundary!
3. **Unverified Crowd Labels**: Never assert real-world identity on a wallet solely from an anonymous user tag inside public explorers without verified advisory or exchange disclosure provenance (`10-26`).

## 3. Safe Synthetic Graph Tracing (`Local processing`)

```bash
# Local processing: analyze synthetic UTXO transaction flows & flag CoinJoin ambiguity cleanly
.venv/bin/osint-dw-chain 10-dark-web-intelligence/datasets/synthetic_blockchain.json --graphml /tmp/m10_chain.graphml
```

## 4. References & Next Steps
- [`SOP-DW-12: Blockchain Intelligence Analysis`](../methodologies/sop-dw-12-blockchain-intelligence-analysis.md) & `SOURCES.md`.
- **Next Lesson:** [10-26: Financial Intelligence and Attribution Limitations](10-26-financial-intelligence-and-attribution-limitations.md)
