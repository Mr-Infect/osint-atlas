# Tool Guide: SpiderFoot

- **Official Repository / Docs:** https://github.com/smicallef/spiderfoot
- **License:** MIT License (Open-source core; SpiderFoot HX is commercial cloud offering)
- **Maintenance Status:** Open-source core largely stable / slower upstream cadence following HX acquisition (Last verified: `2026-12-17`; verify fork/container provenance)
- **Supported OS:** Linux, macOS, Windows (Python 3 web UI + CLI)
- **Associated Module & Labs:** Module 05 (`05-02`, `05-09`), Module 08 (infrastructure correlation)

## 1. Purpose & Architecture
SpiderFoot is a modular **event-driven OSINT collection orchestrator** (~200+ modules, `sfp_*.py`). Given a starting target (`Domain`, `Email`, `Username`, `IPv4`), an event bus routes each emitted `SpiderFootEvent` recursively into subscribed modules (DNS lookups, RDAP, passive breach metadata APIs, username probes) and stores correlations in an embedded SQLite database.

## 2. Installation & Local Inspection Pattern
```bash
# Command Type: Environment modification (optional isolated venv install; offline labs use fixtures instead)
# Inspect SpiderFoot options inside an isolated venv/container only when external authorized targets are scoped:
# python3 -m pip install spiderfoot  # (Optional - NOT required by OSINT-ATLAS labs)
# python3 sf.py -l 127.0.0.1:5001
```
- **What `-l 127.0.0.1:5001` does**: Binds SpiderFoot's local web UI strictly to loopback (`127.0.0.1`), preventing LAN/internet exposure of your scan history.

## 3. Output Interpretation & False-Positive Mechanics
- SpiderFoot records **raw events** + **correlation rules** (e.g., `"Email address found in public paste & WHOIS"`).
- **Critical Caveat**: Because recursive chaining feeds unverified outputs from Module A directly into Module B (`Username` -> `Full Name guess` -> `Domain` -> `IP`), a **single early collision propagates across the entire scan database**!
- Always audit the `Source Data Element` chain back to its root selector before trusting any correlation alert.

## 4. When NOT to Use SpiderFoot
- Do **not** launch unconstrained recursive ("All Modules") scans on low-entropy usernames or generic `@example.com` emails—it floods external rate limits, generates noisy traffic, and drowns real signal in false collisions.
- Do **not** treat raw SpiderFoot module hits without manual archival verification (`HTTP` status check + timestamp) as reportable intelligence.

## 5. Free Alternatives & Related Tools
- Targeted Python CLI workflows (`osint-collect`, `osint-resolve`, `dig` + `curl` on owned scope) provide full determinism, zero unintended external API blasts, and lower memory overhead on 4–8 GB RAM laptops.
