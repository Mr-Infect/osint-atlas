# Methodology: Pre-Investigation OPSEC Assessment

```mermaid
flowchart TD
    S["New Intelligence Requirement"] --> A["1. List Critical Assets (Identity, Org, Intent, Evidence)"]
    A --> B{"Does target control any source server/DNS?"}
    B -- No --> T1["Tier 1 Posture (Dedicated Browser + Passive Registries)"]
    B -- Yes --> C{"Untrusted Docs or Hostile Target?"}
    C -- No --> T2["Tier 2 Posture (Clean VM Snapshot + Verified VPN/Tor)"]
    C -- Yes --> T3["Tier 3 Posture (Hardened VM + Tor Safest + --network=none Triage)"]
```
*Caption: Threat-Based Pre-Investigation OPSEC Decision Tree (original diagram).*

1. Never choose tools before identifying **assets** and **adversary sensors**.
2. Document chosen OPSEC controls in `00-scope-and-opsec.md` using `osint-opsec`.
