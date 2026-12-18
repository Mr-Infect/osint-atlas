# Chapter 12-01: The Intelligence Cycle and Requirements Engineering

- **Alignment**: `GOSI-OBJ-01` | **Execution Mode**: `Local processing` (pure-Python stdlib analytical engines)

![Architecture Diagram](../assets/intelligence-cycle.svg)

```mermaid
flowchart LR
    D["Direction & PIRs"] --> P["Collection Plan (EEIs/SIRs)"]
    P --> C["Raw Collection"]
    C --> PR["Normalization & Hashing"]
    PR --> A["Structured Analysis & SATs"]
    A --> PD["Tailored Dissemination"]
    PD --> FB["Consumer Feedback"] --> D
```

Intelligence is not a pile of collected files; it is **decision-ready validated insight** answering specific Priority Intelligence Requirements (`PIRs`) inside an iterative feedback loop: **Direction -> Collection -> Processing -> Analysis -> Production -> Dissemination -> Feedback**.

### From Raw Data to Consumer Decision
Consider an identical synthetic DNS/WHOIS discovery (`apex-cloud-login.test` resolving to `198.51.100.44` registered yesterday):
- **Cyber Defense Consumer (`CISO`)**: Asks *"Are employees exposed to active credential harvesting targeting SSO?"* -> Requires immediate blocklist validation and login-log hunting.
- **Corporate M&A Legal Team**: Asks *"Does our acquisition target suffer unmanaged trademark squatters creating statutory liability?"* -> Focuses on UDRP domain portfolio abuse history.
- **Humanitarian / Election Monitor**: Asks *"Are civil-society volunteer portals facing lookalike disruption prior to Saturday polling?"* -> Focuses on civic portal uptime and DNS warnings.

Each stage enforces strict evidentiary hygiene: **Raw Data** -> **Information** (parsed schema) -> **Evidence** (hashed immutable file with `evidence_ref`) -> **Intelligence** (corroborated judgment + gaps) -> **Recommendation** (proportional action) -> **Decision** (owner accountability).

## Authoritative References
- [Module 12 Sources](../references/SOURCES.md)
