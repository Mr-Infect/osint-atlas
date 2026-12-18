# AI-INT Specialization Assessment (AI Intelligence Engineering)

Total verified original practice questions: **30**.
Run interactively via CLI: `.venv/bin/osint-exam --module SPEC-AI-INT --count 10`.

## 1. `SPEC-AI-INT-Q001` (SPEC-AI-INT | beginner)

[AI-INT Foundation #1] In production AI engineering, why pair SQLite FTS5/BM25 lexical search with dense normalized vectors via RRF fusion?

- **A**: Dense vectors capture semantic paraphrases while FTS5 preserves exact indicators (IPs, hashes, EV-* tags) without brittle score calibration.
- **B**: RRF compresses neural weights into 4 bits dynamically.
- **C**: FTS5 trains Transformer attention layers automatically.
- **D**: Dense vectors guarantee zero factual hallucinations.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Dense vectors capture semantic paraphrases while FTS5 preserves exact indicators (IPs, hashes, EV-* tags) without brittle score calibration. [AIINT-01].

    - **Why B is incorrect**: Incorrect: 'RRF compresses neural weights into 4 bits dynamically.' conflicts with AI-INT standards (AIINT-01).
    - **Why C is incorrect**: Incorrect: 'FTS5 trains Transformer attention layers automatically.' conflicts with AI-INT standards (AIINT-01).
    - **Why D is incorrect**: Incorrect: 'Dense vectors guarantee zero factual hallucinations.' conflicts with AI-INT standards (AIINT-01).

## 2. `SPEC-AI-INT-Q002` (SPEC-AI-INT | beginner)

[AI-INT Foundation #2] Why measure `Recall@5`, `MRR`, and `nDCG@5` on held-out tasks BEFORE iterating on LLM synthesis prompts?

- **A**: BM25 scores require GPU CUDA streams.
- **B**: No prompt engineering can recover facts missing from retrieved top-k chunks.
- **C**: Evaluation metrics eliminate JSON Schema requirements.
- **D**: Recall@5 validates GGUF checksums.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): No prompt engineering can recover facts missing from retrieved top-k chunks. [AIINT-02].

    - **Why A is incorrect**: Incorrect: 'BM25 scores require GPU CUDA streams.' conflicts with AI-INT standards (AIINT-02).
    - **Why C is incorrect**: Incorrect: 'Evaluation metrics eliminate JSON Schema requirements.' conflicts with AI-INT standards (AIINT-02).
    - **Why D is incorrect**: Incorrect: 'Recall@5 validates GGUF checksums.' conflicts with AI-INT standards (AIINT-02).

## 3. `SPEC-AI-INT-Q003` (SPEC-AI-INT | beginner)

[AI-INT Foundation #3] How does OSINT-ATLAS prevent bounded 8-agent workflows from corrupting primary case graphs?

- **A**: Runs unconstrained ReAct loops without token budgets.
- **B**: Allows evidence text to invoke MCP shell scripts.
- **C**: Isolates AI triples inside `ai_candidate_edges`, validates citations via `CriticAgent`, and stops cleanly at `pending_human_approval`.
- **D**: Stores all candidate guesses straight into `relationships`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Isolates AI triples inside `ai_candidate_edges`, validates citations via `CriticAgent`, and stops cleanly at `pending_human_approval`. [AIINT-03].

    - **Why A is incorrect**: Incorrect: 'Runs unconstrained ReAct loops without token budgets.' conflicts with AI-INT standards (AIINT-03).
    - **Why B is incorrect**: Incorrect: 'Allows evidence text to invoke MCP shell scripts.' conflicts with AI-INT standards (AIINT-03).
    - **Why D is incorrect**: Incorrect: 'Stores all candidate guesses straight into `relationships`.' conflicts with AI-INT standards (AIINT-03).

## 4. `SPEC-AI-INT-Q004` (SPEC-AI-INT | beginner)

[AI-INT Foundation #4] What security defect triggers if an MCP server omits startup `active_case_id` scoping on `resources/read`?

- **A**: Increased BPE token compression ratio.
- **B**: Higher cosine similarity across contradictory docs.
- **C**: Slower local Ollama KV-cache warmup.
- **D**: Cross-case confidentiality breach where injected prompts read restricted evidence URIs belonging to another investigation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Cross-case confidentiality breach where injected prompts read restricted evidence URIs belonging to another investigation. [AIINT-04].

    - **Why A is incorrect**: Incorrect: 'Increased BPE token compression ratio.' conflicts with AI-INT standards (AIINT-04).
    - **Why B is incorrect**: Incorrect: 'Higher cosine similarity across contradictory docs.' conflicts with AI-INT standards (AIINT-04).
    - **Why C is incorrect**: Incorrect: 'Slower local Ollama KV-cache warmup.' conflicts with AI-INT standards (AIINT-04).

## 5. `SPEC-AI-INT-Q005` (SPEC-AI-INT | beginner)

[AI-INT Foundation #5] Why must benchmark test fixtures (`atlas_intel_bench_test.jsonl`) remain strictly separated from retrieval indexes and prompt development sets?

- **A**: Prevents contamination leakage that falsely inflates evaluation metrics.
- **B**: Reduces disk storage under 4 KB.
- **C**: Enables remote cloud telemetry uploads.
- **D**: Forces greedy `temperature=0.0` decoding.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Prevents contamination leakage that falsely inflates evaluation metrics. [AIINT-05].

    - **Why B is incorrect**: Incorrect: 'Reduces disk storage under 4 KB.' conflicts with AI-INT standards (AIINT-05).
    - **Why C is incorrect**: Incorrect: 'Enables remote cloud telemetry uploads.' conflicts with AI-INT standards (AIINT-05).
    - **Why D is incorrect**: Incorrect: 'Forces greedy `temperature=0.0` decoding.' conflicts with AI-INT standards (AIINT-05).

## 6. `SPEC-AI-INT-Q006` (SPEC-AI-INT | beginner)

[AI-INT Foundation #6] When running local AI inference on sensitive `TLP:AMBER/RED` cases, which deployment boundary is mandatory?

- **A**: Streaming unredacted witness drafts to unvetted external SaaS endpoints.
- **B**: Local CPU/GPU (`Profiles 1–4` / `Mock` / loopback `Ollama`) with `external_telemetry=False` and secret redaction.
- **C**: Loading external `.bin` pickle checkpoints with `trust_remote_code=True`.
- **D**: Binding `osint-workbench` publicly to `0.0.0.0` without authentication.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Local CPU/GPU (`Profiles 1–4` / `Mock` / loopback `Ollama`) with `external_telemetry=False` and secret redaction. [AIINT-06].

    - **Why A is incorrect**: Incorrect: 'Streaming unredacted witness drafts to unvetted external SaaS endpoints.' conflicts with AI-INT standards (AIINT-06).
    - **Why C is incorrect**: Incorrect: 'Loading external `.bin` pickle checkpoints with `trust_remote_code=True`.' conflicts with AI-INT standards (AIINT-06).
    - **Why D is incorrect**: Incorrect: 'Binding `osint-workbench` publicly to `0.0.0.0` without authentication.' conflicts with AI-INT standards (AIINT-06).

## 7. `SPEC-AI-INT-Q007` (SPEC-AI-INT | intermediate)

[AI-INT Technical #7] Analyzing telemetry for `AIINT-01`: what happens when `DeterministicMockProvider` receives an extraction query with empty case evidence (`strict_abstain`)?

- **A**: Fetches unverified results over external public internet.
- **B**: Promotes a candidate GraphRAG edge automatically.
- **C**: Returns `status='insufficient_evidence'` rather than inventing synthetic domain names or actors.
- **D**: Disables future citation checks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Returns `status='insufficient_evidence'` rather than inventing synthetic domain names or actors. [AIINT-01].

    - **Why A is incorrect**: Incorrect: 'Fetches unverified results over external public internet.' conflicts with AI-INT standards (AIINT-01).
    - **Why B is incorrect**: Incorrect: 'Promotes a candidate GraphRAG edge automatically.' conflicts with AI-INT standards (AIINT-01).
    - **Why D is incorrect**: Incorrect: 'Disables future citation checks.' conflicts with AI-INT standards (AIINT-01).

## 8. `SPEC-AI-INT-Q008` (SPEC-AI-INT | intermediate)

[AI-INT Technical #8] Analyzing telemetry for `AIINT-04`: how does `escape_html_output` protect analysts inspecting scraped adversarial evidence inside Workbench UI views?

- **A**: Converts Markdown chapters into binary GeoTIFFs.
- **B**: Compresses FTS5 virtual tables cleanly.
- **C**: Validates OASIS STIX UUIDv4 patterns.
- **D**: Escapes `<script>` and attribute delimiters (`html.escape(..., quote=True)`) blocking stored XSS execution.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Escapes `<script>` and attribute delimiters (`html.escape(..., quote=True)`) blocking stored XSS execution. [AIINT-04].

    - **Why A is incorrect**: Incorrect: 'Converts Markdown chapters into binary GeoTIFFs.' conflicts with AI-INT standards (AIINT-04).
    - **Why B is incorrect**: Incorrect: 'Compresses FTS5 virtual tables cleanly.' conflicts with AI-INT standards (AIINT-04).
    - **Why C is incorrect**: Incorrect: 'Validates OASIS STIX UUIDv4 patterns.' conflicts with AI-INT standards (AIINT-04).

## 9. `SPEC-AI-INT-Q009` (SPEC-AI-INT | intermediate)

[AI-INT Technical #9] Analyzing telemetry for `AIINT-03`: what safeguard terminates runaway agent repetition inside `MultiAgentOrchestrator`?

- **A**: Hard `max_steps`, `max_tokens`, and duplicate signature loop halting.
- **B**: Raising decoding `top_p` to 0.99.
- **C**: Executing raw shell `kill -9` inside tool handlers.
- **D**: Removing Critic citation audits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Hard `max_steps`, `max_tokens`, and duplicate signature loop halting. [AIINT-03].

    - **Why B is incorrect**: Incorrect: 'Raising decoding `top_p` to 0.99.' conflicts with AI-INT standards (AIINT-03).
    - **Why C is incorrect**: Incorrect: 'Executing raw shell `kill -9` inside tool handlers.' conflicts with AI-INT standards (AIINT-03).
    - **Why D is incorrect**: Incorrect: 'Removing Critic citation audits.' conflicts with AI-INT standards (AIINT-03).

## 10. `SPEC-AI-INT-Q010` (SPEC-AI-INT | intermediate)

[AI-INT Technical #10] Analyzing telemetry for `AIINT-05`: why report `mock_deterministic_cpu` vs live local neural benchmark scores separately?

- **A**: Mock tests run only on proprietary cloud GPUs.
- **B**: Synthetic mock verification tests software logic invariants, NOT live neural language model reasoning accuracy.
- **C**: Neural models cannot run JSON Schema outputs.
- **D**: Benchmark scores guarantee GIAC exam certification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Synthetic mock verification tests software logic invariants, NOT live neural language model reasoning accuracy. [AIINT-05].

    - **Why A is incorrect**: Incorrect: 'Mock tests run only on proprietary cloud GPUs.' conflicts with AI-INT standards (AIINT-05).
    - **Why C is incorrect**: Incorrect: 'Neural models cannot run JSON Schema outputs.' conflicts with AI-INT standards (AIINT-05).
    - **Why D is incorrect**: Incorrect: 'Benchmark scores guarantee GIAC exam certification.' conflicts with AI-INT standards (AIINT-05).

## 11. `SPEC-AI-INT-Q011` (SPEC-AI-INT | intermediate)

[AI-INT Technical #11] Analyzing telemetry for `AIINT-01`: in production AI engineering, why pair SQLite FTS5/BM25 lexical search with dense normalized vectors via RRF fusion?

- **A**: RRF compresses neural weights into 4 bits dynamically.
- **B**: FTS5 trains Transformer attention layers automatically.
- **C**: Dense vectors capture semantic paraphrases while FTS5 preserves exact indicators (IPs, hashes, EV-* tags) without brittle score calibration.
- **D**: Dense vectors guarantee zero factual hallucinations.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Dense vectors capture semantic paraphrases while FTS5 preserves exact indicators (IPs, hashes, EV-* tags) without brittle score calibration. [AIINT-01].

    - **Why A is incorrect**: Incorrect: 'RRF compresses neural weights into 4 bits dynamically.' conflicts with AI-INT standards (AIINT-01).
    - **Why B is incorrect**: Incorrect: 'FTS5 trains Transformer attention layers automatically.' conflicts with AI-INT standards (AIINT-01).
    - **Why D is incorrect**: Incorrect: 'Dense vectors guarantee zero factual hallucinations.' conflicts with AI-INT standards (AIINT-01).

## 12. `SPEC-AI-INT-Q012` (SPEC-AI-INT | intermediate)

[AI-INT Technical #12] Analyzing telemetry for `AIINT-02`: why measure `Recall@5`, `MRR`, and `nDCG@5` on held-out tasks BEFORE iterating on LLM synthesis prompts?

- **A**: BM25 scores require GPU CUDA streams.
- **B**: Evaluation metrics eliminate JSON Schema requirements.
- **C**: Recall@5 validates GGUF checksums.
- **D**: No prompt engineering can recover facts missing from retrieved top-k chunks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): No prompt engineering can recover facts missing from retrieved top-k chunks. [AIINT-02].

    - **Why A is incorrect**: Incorrect: 'BM25 scores require GPU CUDA streams.' conflicts with AI-INT standards (AIINT-02).
    - **Why B is incorrect**: Incorrect: 'Evaluation metrics eliminate JSON Schema requirements.' conflicts with AI-INT standards (AIINT-02).
    - **Why C is incorrect**: Incorrect: 'Recall@5 validates GGUF checksums.' conflicts with AI-INT standards (AIINT-02).

## 13. `SPEC-AI-INT-Q013` (SPEC-AI-INT | intermediate)

[AI-INT Technical #13] Analyzing telemetry for `AIINT-03`: how does OSINT-ATLAS prevent bounded 8-agent workflows from corrupting primary case graphs?

- **A**: Isolates AI triples inside `ai_candidate_edges`, validates citations via `CriticAgent`, and stops cleanly at `pending_human_approval`.
- **B**: Runs unconstrained ReAct loops without token budgets.
- **C**: Allows evidence text to invoke MCP shell scripts.
- **D**: Stores all candidate guesses straight into `relationships`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Isolates AI triples inside `ai_candidate_edges`, validates citations via `CriticAgent`, and stops cleanly at `pending_human_approval`. [AIINT-03].

    - **Why B is incorrect**: Incorrect: 'Runs unconstrained ReAct loops without token budgets.' conflicts with AI-INT standards (AIINT-03).
    - **Why C is incorrect**: Incorrect: 'Allows evidence text to invoke MCP shell scripts.' conflicts with AI-INT standards (AIINT-03).
    - **Why D is incorrect**: Incorrect: 'Stores all candidate guesses straight into `relationships`.' conflicts with AI-INT standards (AIINT-03).

## 14. `SPEC-AI-INT-Q014` (SPEC-AI-INT | intermediate)

[AI-INT Technical #14] Analyzing telemetry for `AIINT-04`: what security defect triggers if an MCP server omits startup `active_case_id` scoping on `resources/read`?

- **A**: Increased BPE token compression ratio.
- **B**: Cross-case confidentiality breach where injected prompts read restricted evidence URIs belonging to another investigation.
- **C**: Higher cosine similarity across contradictory docs.
- **D**: Slower local Ollama KV-cache warmup.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Cross-case confidentiality breach where injected prompts read restricted evidence URIs belonging to another investigation. [AIINT-04].

    - **Why A is incorrect**: Incorrect: 'Increased BPE token compression ratio.' conflicts with AI-INT standards (AIINT-04).
    - **Why C is incorrect**: Incorrect: 'Higher cosine similarity across contradictory docs.' conflicts with AI-INT standards (AIINT-04).
    - **Why D is incorrect**: Incorrect: 'Slower local Ollama KV-cache warmup.' conflicts with AI-INT standards (AIINT-04).

## 15. `SPEC-AI-INT-Q015` (SPEC-AI-INT | intermediate)

[AI-INT Technical #15] Analyzing telemetry for `AIINT-05`: why must benchmark test fixtures (`atlas_intel_bench_test.jsonl`) remain strictly separated from retrieval indexes and prompt development sets?

- **A**: Reduces disk storage under 4 KB.
- **B**: Enables remote cloud telemetry uploads.
- **C**: Prevents contamination leakage that falsely inflates evaluation metrics.
- **D**: Forces greedy `temperature=0.0` decoding.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Prevents contamination leakage that falsely inflates evaluation metrics. [AIINT-05].

    - **Why A is incorrect**: Incorrect: 'Reduces disk storage under 4 KB.' conflicts with AI-INT standards (AIINT-05).
    - **Why B is incorrect**: Incorrect: 'Enables remote cloud telemetry uploads.' conflicts with AI-INT standards (AIINT-05).
    - **Why D is incorrect**: Incorrect: 'Forces greedy `temperature=0.0` decoding.' conflicts with AI-INT standards (AIINT-05).

## 16. `SPEC-AI-INT-Q016` (SPEC-AI-INT | intermediate)

[AI-INT Case Scenario #16] During a live fictional audit referencing `AIINT-06`: when running local AI inference on sensitive `TLP:AMBER/RED` cases, which deployment boundary is mandatory?

- **A**: Streaming unredacted witness drafts to unvetted external SaaS endpoints.
- **B**: Loading external `.bin` pickle checkpoints with `trust_remote_code=True`.
- **C**: Binding `osint-workbench` publicly to `0.0.0.0` without authentication.
- **D**: Local CPU/GPU (`Profiles 1–4` / `Mock` / loopback `Ollama`) with `external_telemetry=False` and secret redaction.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Local CPU/GPU (`Profiles 1–4` / `Mock` / loopback `Ollama`) with `external_telemetry=False` and secret redaction. [AIINT-06].

    - **Why A is incorrect**: Incorrect: 'Streaming unredacted witness drafts to unvetted external SaaS endpoints.' conflicts with AI-INT standards (AIINT-06).
    - **Why B is incorrect**: Incorrect: 'Loading external `.bin` pickle checkpoints with `trust_remote_code=True`.' conflicts with AI-INT standards (AIINT-06).
    - **Why C is incorrect**: Incorrect: 'Binding `osint-workbench` publicly to `0.0.0.0` without authentication.' conflicts with AI-INT standards (AIINT-06).

## 17. `SPEC-AI-INT-Q017` (SPEC-AI-INT | intermediate)

[AI-INT Case Scenario #17] During a live fictional audit referencing `AIINT-01`: what happens when `DeterministicMockProvider` receives an extraction query with empty case evidence (`strict_abstain`)?

- **A**: Returns `status='insufficient_evidence'` rather than inventing synthetic domain names or actors.
- **B**: Fetches unverified results over external public internet.
- **C**: Promotes a candidate GraphRAG edge automatically.
- **D**: Disables future citation checks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Returns `status='insufficient_evidence'` rather than inventing synthetic domain names or actors. [AIINT-01].

    - **Why B is incorrect**: Incorrect: 'Fetches unverified results over external public internet.' conflicts with AI-INT standards (AIINT-01).
    - **Why C is incorrect**: Incorrect: 'Promotes a candidate GraphRAG edge automatically.' conflicts with AI-INT standards (AIINT-01).
    - **Why D is incorrect**: Incorrect: 'Disables future citation checks.' conflicts with AI-INT standards (AIINT-01).

## 18. `SPEC-AI-INT-Q018` (SPEC-AI-INT | intermediate)

[AI-INT Case Scenario #18] During a live fictional audit referencing `AIINT-04`: how does `escape_html_output` protect analysts inspecting scraped adversarial evidence inside Workbench UI views?

- **A**: Converts Markdown chapters into binary GeoTIFFs.
- **B**: Escapes `<script>` and attribute delimiters (`html.escape(..., quote=True)`) blocking stored XSS execution.
- **C**: Compresses FTS5 virtual tables cleanly.
- **D**: Validates OASIS STIX UUIDv4 patterns.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Escapes `<script>` and attribute delimiters (`html.escape(..., quote=True)`) blocking stored XSS execution. [AIINT-04].

    - **Why A is incorrect**: Incorrect: 'Converts Markdown chapters into binary GeoTIFFs.' conflicts with AI-INT standards (AIINT-04).
    - **Why C is incorrect**: Incorrect: 'Compresses FTS5 virtual tables cleanly.' conflicts with AI-INT standards (AIINT-04).
    - **Why D is incorrect**: Incorrect: 'Validates OASIS STIX UUIDv4 patterns.' conflicts with AI-INT standards (AIINT-04).

## 19. `SPEC-AI-INT-Q019` (SPEC-AI-INT | intermediate)

[AI-INT Case Scenario #19] During a live fictional audit referencing `AIINT-03`: what safeguard terminates runaway agent repetition inside `MultiAgentOrchestrator`?

- **A**: Raising decoding `top_p` to 0.99.
- **B**: Executing raw shell `kill -9` inside tool handlers.
- **C**: Hard `max_steps`, `max_tokens`, and duplicate signature loop halting.
- **D**: Removing Critic citation audits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Hard `max_steps`, `max_tokens`, and duplicate signature loop halting. [AIINT-03].

    - **Why A is incorrect**: Incorrect: 'Raising decoding `top_p` to 0.99.' conflicts with AI-INT standards (AIINT-03).
    - **Why B is incorrect**: Incorrect: 'Executing raw shell `kill -9` inside tool handlers.' conflicts with AI-INT standards (AIINT-03).
    - **Why D is incorrect**: Incorrect: 'Removing Critic citation audits.' conflicts with AI-INT standards (AIINT-03).

## 20. `SPEC-AI-INT-Q020` (SPEC-AI-INT | intermediate)

[AI-INT Case Scenario #20] During a live fictional audit referencing `AIINT-05`: why report `mock_deterministic_cpu` vs live local neural benchmark scores separately?

- **A**: Mock tests run only on proprietary cloud GPUs.
- **B**: Neural models cannot run JSON Schema outputs.
- **C**: Benchmark scores guarantee GIAC exam certification.
- **D**: Synthetic mock verification tests software logic invariants, NOT live neural language model reasoning accuracy.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Synthetic mock verification tests software logic invariants, NOT live neural language model reasoning accuracy. [AIINT-05].

    - **Why A is incorrect**: Incorrect: 'Mock tests run only on proprietary cloud GPUs.' conflicts with AI-INT standards (AIINT-05).
    - **Why B is incorrect**: Incorrect: 'Neural models cannot run JSON Schema outputs.' conflicts with AI-INT standards (AIINT-05).
    - **Why C is incorrect**: Incorrect: 'Benchmark scores guarantee GIAC exam certification.' conflicts with AI-INT standards (AIINT-05).

## 21. `SPEC-AI-INT-Q021` (SPEC-AI-INT | intermediate)

[AI-INT Case Scenario #21] During a live fictional audit referencing `AIINT-01`: in production AI engineering, why pair SQLite FTS5/BM25 lexical search with dense normalized vectors via RRF fusion?

- **A**: Dense vectors capture semantic paraphrases while FTS5 preserves exact indicators (IPs, hashes, EV-* tags) without brittle score calibration.
- **B**: RRF compresses neural weights into 4 bits dynamically.
- **C**: FTS5 trains Transformer attention layers automatically.
- **D**: Dense vectors guarantee zero factual hallucinations.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Dense vectors capture semantic paraphrases while FTS5 preserves exact indicators (IPs, hashes, EV-* tags) without brittle score calibration. [AIINT-01].

    - **Why B is incorrect**: Incorrect: 'RRF compresses neural weights into 4 bits dynamically.' conflicts with AI-INT standards (AIINT-01).
    - **Why C is incorrect**: Incorrect: 'FTS5 trains Transformer attention layers automatically.' conflicts with AI-INT standards (AIINT-01).
    - **Why D is incorrect**: Incorrect: 'Dense vectors guarantee zero factual hallucinations.' conflicts with AI-INT standards (AIINT-01).

## 22. `SPEC-AI-INT-Q022` (SPEC-AI-INT | intermediate)

[AI-INT Case Scenario #22] During a live fictional audit referencing `AIINT-02`: why measure `Recall@5`, `MRR`, and `nDCG@5` on held-out tasks BEFORE iterating on LLM synthesis prompts?

- **A**: BM25 scores require GPU CUDA streams.
- **B**: No prompt engineering can recover facts missing from retrieved top-k chunks.
- **C**: Evaluation metrics eliminate JSON Schema requirements.
- **D**: Recall@5 validates GGUF checksums.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): No prompt engineering can recover facts missing from retrieved top-k chunks. [AIINT-02].

    - **Why A is incorrect**: Incorrect: 'BM25 scores require GPU CUDA streams.' conflicts with AI-INT standards (AIINT-02).
    - **Why C is incorrect**: Incorrect: 'Evaluation metrics eliminate JSON Schema requirements.' conflicts with AI-INT standards (AIINT-02).
    - **Why D is incorrect**: Incorrect: 'Recall@5 validates GGUF checksums.' conflicts with AI-INT standards (AIINT-02).

## 23. `SPEC-AI-INT-Q023` (SPEC-AI-INT | intermediate)

[AI-INT Case Scenario #23] During a live fictional audit referencing `AIINT-03`: how does OSINT-ATLAS prevent bounded 8-agent workflows from corrupting primary case graphs?

- **A**: Runs unconstrained ReAct loops without token budgets.
- **B**: Allows evidence text to invoke MCP shell scripts.
- **C**: Isolates AI triples inside `ai_candidate_edges`, validates citations via `CriticAgent`, and stops cleanly at `pending_human_approval`.
- **D**: Stores all candidate guesses straight into `relationships`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Isolates AI triples inside `ai_candidate_edges`, validates citations via `CriticAgent`, and stops cleanly at `pending_human_approval`. [AIINT-03].

    - **Why A is incorrect**: Incorrect: 'Runs unconstrained ReAct loops without token budgets.' conflicts with AI-INT standards (AIINT-03).
    - **Why B is incorrect**: Incorrect: 'Allows evidence text to invoke MCP shell scripts.' conflicts with AI-INT standards (AIINT-03).
    - **Why D is incorrect**: Incorrect: 'Stores all candidate guesses straight into `relationships`.' conflicts with AI-INT standards (AIINT-03).

## 24. `SPEC-AI-INT-Q024` (SPEC-AI-INT | intermediate)

[AI-INT Case Scenario #24] During a live fictional audit referencing `AIINT-04`: what security defect triggers if an MCP server omits startup `active_case_id` scoping on `resources/read`?

- **A**: Increased BPE token compression ratio.
- **B**: Higher cosine similarity across contradictory docs.
- **C**: Slower local Ollama KV-cache warmup.
- **D**: Cross-case confidentiality breach where injected prompts read restricted evidence URIs belonging to another investigation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Cross-case confidentiality breach where injected prompts read restricted evidence URIs belonging to another investigation. [AIINT-04].

    - **Why A is incorrect**: Incorrect: 'Increased BPE token compression ratio.' conflicts with AI-INT standards (AIINT-04).
    - **Why B is incorrect**: Incorrect: 'Higher cosine similarity across contradictory docs.' conflicts with AI-INT standards (AIINT-04).
    - **Why C is incorrect**: Incorrect: 'Slower local Ollama KV-cache warmup.' conflicts with AI-INT standards (AIINT-04).

## 25. `SPEC-AI-INT-Q025` (SPEC-AI-INT | advanced)

[AI-INT Advanced Judgment #25] Resolving ambiguous evidence under `AIINT-05`: why must benchmark test fixtures (`atlas_intel_bench_test.jsonl`) remain strictly separated from retrieval indexes and prompt development sets?

- **A**: Prevents contamination leakage that falsely inflates evaluation metrics.
- **B**: Reduces disk storage under 4 KB.
- **C**: Enables remote cloud telemetry uploads.
- **D**: Forces greedy `temperature=0.0` decoding.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Prevents contamination leakage that falsely inflates evaluation metrics. [AIINT-05].

    - **Why B is incorrect**: Incorrect: 'Reduces disk storage under 4 KB.' conflicts with AI-INT standards (AIINT-05).
    - **Why C is incorrect**: Incorrect: 'Enables remote cloud telemetry uploads.' conflicts with AI-INT standards (AIINT-05).
    - **Why D is incorrect**: Incorrect: 'Forces greedy `temperature=0.0` decoding.' conflicts with AI-INT standards (AIINT-05).

## 26. `SPEC-AI-INT-Q026` (SPEC-AI-INT | advanced)

[AI-INT Advanced Judgment #26] Resolving ambiguous evidence under `AIINT-06`: when running local AI inference on sensitive `TLP:AMBER/RED` cases, which deployment boundary is mandatory?

- **A**: Streaming unredacted witness drafts to unvetted external SaaS endpoints.
- **B**: Local CPU/GPU (`Profiles 1–4` / `Mock` / loopback `Ollama`) with `external_telemetry=False` and secret redaction.
- **C**: Loading external `.bin` pickle checkpoints with `trust_remote_code=True`.
- **D**: Binding `osint-workbench` publicly to `0.0.0.0` without authentication.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Local CPU/GPU (`Profiles 1–4` / `Mock` / loopback `Ollama`) with `external_telemetry=False` and secret redaction. [AIINT-06].

    - **Why A is incorrect**: Incorrect: 'Streaming unredacted witness drafts to unvetted external SaaS endpoints.' conflicts with AI-INT standards (AIINT-06).
    - **Why C is incorrect**: Incorrect: 'Loading external `.bin` pickle checkpoints with `trust_remote_code=True`.' conflicts with AI-INT standards (AIINT-06).
    - **Why D is incorrect**: Incorrect: 'Binding `osint-workbench` publicly to `0.0.0.0` without authentication.' conflicts with AI-INT standards (AIINT-06).

## 27. `SPEC-AI-INT-Q027` (SPEC-AI-INT | advanced)

[AI-INT Advanced Judgment #27] Resolving ambiguous evidence under `AIINT-01`: what happens when `DeterministicMockProvider` receives an extraction query with empty case evidence (`strict_abstain`)?

- **A**: Fetches unverified results over external public internet.
- **B**: Promotes a candidate GraphRAG edge automatically.
- **C**: Returns `status='insufficient_evidence'` rather than inventing synthetic domain names or actors.
- **D**: Disables future citation checks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Returns `status='insufficient_evidence'` rather than inventing synthetic domain names or actors. [AIINT-01].

    - **Why A is incorrect**: Incorrect: 'Fetches unverified results over external public internet.' conflicts with AI-INT standards (AIINT-01).
    - **Why B is incorrect**: Incorrect: 'Promotes a candidate GraphRAG edge automatically.' conflicts with AI-INT standards (AIINT-01).
    - **Why D is incorrect**: Incorrect: 'Disables future citation checks.' conflicts with AI-INT standards (AIINT-01).

## 28. `SPEC-AI-INT-Q028` (SPEC-AI-INT | advanced)

[AI-INT Advanced Judgment #28] Resolving ambiguous evidence under `AIINT-04`: how does `escape_html_output` protect analysts inspecting scraped adversarial evidence inside Workbench UI views?

- **A**: Converts Markdown chapters into binary GeoTIFFs.
- **B**: Compresses FTS5 virtual tables cleanly.
- **C**: Validates OASIS STIX UUIDv4 patterns.
- **D**: Escapes `<script>` and attribute delimiters (`html.escape(..., quote=True)`) blocking stored XSS execution.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Escapes `<script>` and attribute delimiters (`html.escape(..., quote=True)`) blocking stored XSS execution. [AIINT-04].

    - **Why A is incorrect**: Incorrect: 'Converts Markdown chapters into binary GeoTIFFs.' conflicts with AI-INT standards (AIINT-04).
    - **Why B is incorrect**: Incorrect: 'Compresses FTS5 virtual tables cleanly.' conflicts with AI-INT standards (AIINT-04).
    - **Why C is incorrect**: Incorrect: 'Validates OASIS STIX UUIDv4 patterns.' conflicts with AI-INT standards (AIINT-04).

## 29. `SPEC-AI-INT-Q029` (SPEC-AI-INT | advanced)

[AI-INT Advanced Judgment #29] Resolving ambiguous evidence under `AIINT-03`: what safeguard terminates runaway agent repetition inside `MultiAgentOrchestrator`?

- **A**: Hard `max_steps`, `max_tokens`, and duplicate signature loop halting.
- **B**: Raising decoding `top_p` to 0.99.
- **C**: Executing raw shell `kill -9` inside tool handlers.
- **D**: Removing Critic citation audits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Hard `max_steps`, `max_tokens`, and duplicate signature loop halting. [AIINT-03].

    - **Why B is incorrect**: Incorrect: 'Raising decoding `top_p` to 0.99.' conflicts with AI-INT standards (AIINT-03).
    - **Why C is incorrect**: Incorrect: 'Executing raw shell `kill -9` inside tool handlers.' conflicts with AI-INT standards (AIINT-03).
    - **Why D is incorrect**: Incorrect: 'Removing Critic citation audits.' conflicts with AI-INT standards (AIINT-03).

## 30. `SPEC-AI-INT-Q030` (SPEC-AI-INT | advanced)

[AI-INT Advanced Judgment #30] Resolving ambiguous evidence under `AIINT-05`: why report `mock_deterministic_cpu` vs live local neural benchmark scores separately?

- **A**: Mock tests run only on proprietary cloud GPUs.
- **B**: Synthetic mock verification tests software logic invariants, NOT live neural language model reasoning accuracy.
- **C**: Neural models cannot run JSON Schema outputs.
- **D**: Benchmark scores guarantee GIAC exam certification.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Synthetic mock verification tests software logic invariants, NOT live neural language model reasoning accuracy. [AIINT-05].

    - **Why A is incorrect**: Incorrect: 'Mock tests run only on proprietary cloud GPUs.' conflicts with AI-INT standards (AIINT-05).
    - **Why C is incorrect**: Incorrect: 'Neural models cannot run JSON Schema outputs.' conflicts with AI-INT standards (AIINT-05).
    - **Why D is incorrect**: Incorrect: 'Benchmark scores guarantee GIAC exam certification.' conflicts with AI-INT standards (AIINT-05).

