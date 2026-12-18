# Lesson C-07: Systematic AI Evaluation & `ATLAS-INTEL-BENCH`

**Module**: `20-ai-security-and-evaluation` | **Code**: [`run_benchmark`](../../tools/osint_atlas/ai/evaluation/bench.py)

## 1. Why Ad-Hoc "Vibe Checks" Fail Engineering Validation

Testing an AI OSINT system on three handpicked happy-path queries conceals critical failure rates: missed negation contradictions, silent guessing on empty indexes, or fragile breakdowns on unseen date formats. **`ATLAS-INTEL-BENCH`** provides **300 reproducible tasks** stratified across 8 core analytical capabilities (`retrieval`, `extraction`, `citation_verification`, `contradiction_detection`, `timeline_reconstruction`, `relationship_extraction`, `abstention`, `prompt_injection_robustness`).

## 2. Preventing Dev/Test Data Contamination

`verify_split_isolation()` enforces zero shared task IDs and zero overlapping prompts between `atlas_intel_bench_dev.jsonl` (150 tasks used during prompt/chunk tuning) and `atlas_intel_bench_test.jsonl` (150 held-out evaluation tasks). Furthermore, benchmark tasks reside strictly outside `[0-9][0-9]-*/assessments/*.json` so curriculum quizzes never leak evaluation ground truth.

## 3. Transparent Mode Reporting (`Local processing`)

Run deterministic benchmark evaluation cleanly offline:

```bash
# Local processing: Verify full 300-task ATLAS-INTEL-BENCH
.venv/bin/osint-ai-bench --split all
```

Always report `execution_mode`: `mock_deterministic_cpu` tests algorithmic pipeline invariants (chunking, RRF fusion, regex/schema validators, scanner rules, citation checks), whereas real neural evaluation requires reporting exact local model ID, quantization (`Q4_K_M`), temperature (`0.0`), and live runtime split scores separately!

## 4. Authoritative References

1. Liang, P. et al. "Holistic Evaluation of Language Models (HELM)." *TMLR*, 2023. https://arxiv.org/abs/2211.09110 (Accessed 2026-12-18).
