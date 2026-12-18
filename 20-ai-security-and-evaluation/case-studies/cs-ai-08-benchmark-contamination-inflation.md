# CS-AI-08: Unfiltered Vector Index Inflating Evaluation Scores (Fictional Scenario)

## Background & Investigative Requirements
A prototype team accidentally indexed held-out evaluation prompt answers into the retrieval SQLite table before benchmarking, inflating apparent `Recall@5` to 100%.

## Technical Root Cause & Evidence Analysis
Controlled synthetic reproduction demonstrated how naive black-box pipelines overlook boundary enforcement or source origin correlation.

## Implemented Controls & Verification
Enforcing `verify_split_isolation()` cleanly separated `atlas_intel_bench_dev.jsonl` from `atlas_intel_bench_test.jsonl` in `19-ai-intelligence-engineering/benchmarks/`.

## Lessons Learned & Operational Limitations
1. No single prompt instruction replaces structural sanitization, strict case isolation, or programmatic citation auditing.
2. Fictional scenario crafted strictly for OSINT-ATLAS educational analysis (`2026-12-18`).

## References
- OWASP GenAI Security Project (`LLM01`–`LLM10`, accessed 2026-12-18).
- MITRE ATLAS Framework (`https://atlas.mitre.org/`, accessed 2026-12-18).
