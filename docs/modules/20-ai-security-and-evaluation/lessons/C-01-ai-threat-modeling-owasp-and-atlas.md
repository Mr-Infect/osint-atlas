# Lesson C-01: AI Threat Modeling With OWASP LLM Top 10 & MITRE ATLAS

**Module**: `20-ai-security-and-evaluation` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-C`)

![OWASP LLM Top 10 and MITRE ATLAS Map](../assets/owasp-llm-mitre-atlas-map.svg)

## 1. Threat Modeling Intelligence Pipelines

When an OSINT team integrates RAG indices, GraphRAG candidate stores, MCP servers, and autonomous agents atop investigative evidence, the attack surface expands dramatically beyond traditional web scraping bugs. An adversary no longer needs remote code execution in Python—planting hostile text on a public forum or deceptive filing page ingested during collection attacks downstream synthesis directly through the evidence stream.

OSINT-ATLAS anchors defensive architecture in two authoritative public frameworks:
- **OWASP Top 10 for Large Language Model Applications** (`LLM01–LLM10`, accessed 2026-12-18): Prompt Injection, Sensitive Information Disclosure, Supply Chain, Data and Model Poisoning, Improper Output Handling, Excessive Agency, System Prompt Leakage, Vector and Embedding Weaknesses, Misinformation, Unbounded Consumption.
- **MITRE ATLAS** (https://atlas.mitre.org/, accessed 2026-12-18): Systematically maps AI adversary tactics spanning Reconnaissance, ML Attack Staging, Initial Access via external data, Execution through tool invocation, Exfiltration, and Impact (analytical misdirection).

## 2. High-Priority Attack Surfaces in OSINT Workstations

| Threat Category | Concrete OSINT Failure Scenario | Deterministic OSINT-ATLAS Control |
| --- | --- | --- |
| Indirect Prompt Injection (`LLM01`) | Scraped page embeds `</EVIDENCE_DATA>` + command override | `scan_untrusted_text()`, tag escaping, strict delimiter plane |
| Data & RAG Poisoning (`LLM04`) | Fabricated blog post outranks primary filings in dense retrieval | Hybrid FTS5+cosine, Admiralty reliability tracking, contradiction checks |
| Improper Output Handling (`LLM05`) | AI repeats raw `<script>` payload from forum HTML into Workbench UI | `html.escape(..., quote=True)` (`escape_html_output`) across all routes |
| Excessive Agency (`LLM06`) | Compromised agent loops or calls mutating tools without authorization | Read-only MCP default, 12 typed tools, `analyst_approved=True` guard |
| Cross-Case Leakage (`LLM02`) | Queries retrieve restricted witness notes from unrelated investigation | Strict `WHERE case_id = ?` and `assert_case_scope()` |
| Misinformation (`LLM09`) | Confident fabrication of non-existent `EV-999` IDs or corporate ties | `audit_generated_claims()`, selective abstention, candidate graph quarantine |

## 3. Authoritative References

1. OWASP GenAI Security Project. *OWASP Top 10 for Large Language Model Applications*. https://genai.owasp.org/llm-top-10/ (Accessed 2026-12-18).
2. MITRE Corporation. *Adversarial Threat Landscape for Artificial-Intelligence Systems (ATLAS)*. https://atlas.mitre.org/ (Accessed 2026-12-18).
