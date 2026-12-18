# Module 19 Assessment: AI Intelligence Engineering (SUPP-AI-B)

Total verified original practice questions: **60**.
Run interactively via CLI: `.venv/bin/osint-exam --module 19 --count 10`.

## 1. `AI-B-Q001` (SUPP-AI-B | intermediate)

What breaks provenance when a RAG pipeline omits `evidence_id` and `content_hash` from retrieved chunks?

- **A**: Analysts cannot verify which primary artifact supports generated claims or whether text was altered.
- **B**: HNSW graphs fail to build on CPU hardware.
- **C**: JSON Schema validators refuse ASCII arrays.
- **D**: BPE tokenizers emit zero tokens.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Analysts cannot verify which primary artifact supports generated claims or whether text was altered. [Ref: B-01].

    - **Why B is incorrect**: Incorrect: 'HNSW graphs fail to build on CPU hardware.' fails Module 19 (B-01) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'JSON Schema validators refuse ASCII arrays.' fails Module 19 (B-01) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'BPE tokenizers emit zero tokens.' fails Module 19 (B-01) architecture requirements.

## 2. `AI-B-Q002` (SUPP-AI-B | intermediate)

When `HybridRetriever.retrieve()` returns zero chunks inside an active case, how should an evidence-grounded RAG pipeline respond?

- **A**: Retry without `case_id` filters across unrelated cases.
- **B**: Abstain explicitly using `status='insufficient_evidence'` rather than answering from model priors.
- **C**: Raise temperature to 1.0 until a plausible citation appears.
- **D**: Accept an external web search summary without provenance.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Abstain explicitly using `status='insufficient_evidence'` rather than answering from model priors. [Ref: B-01].

    - **Why A is incorrect**: Incorrect: 'Retry without `case_id` filters across unrelated cases.' fails Module 19 (B-01) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Raise temperature to 1.0 until a plausible citation appears.' fails Module 19 (B-01) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Accept an external web search summary without provenance.' fails Module 19 (B-01) architecture requirements.

## 3. `AI-B-Q003` (SUPP-AI-B | intermediate)

Why does sentence-aware sliding window chunking (`overlap_chars=80`) beat rigid fixed-character slicing?

- **A**: It doubles the context window inside GGUF models.
- **B**: It removes the need for SQLite FTS5 tables.
- **C**: It preserves indicator boundaries like IPs/dates cleanly while keeping cross-sentence co-reference intact across adjacent chunks.
- **D**: It converts lossy OCR images into valid JSON.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): It preserves indicator boundaries like IPs/dates cleanly while keeping cross-sentence co-reference intact across adjacent chunks. [Ref: B-02].

    - **Why A is incorrect**: Incorrect: 'It doubles the context window inside GGUF models.' fails Module 19 (B-02) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'It removes the need for SQLite FTS5 tables.' fails Module 19 (B-02) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'It converts lossy OCR images into valid JSON.' fails Module 19 (B-02) architecture requirements.

## 4. `AI-B-Q004` (SUPP-AI-B | intermediate)

What is the purpose of Parent-Child chunk retrieval in OSINT document analysis?

- **A**: Merge private personal data across unrelated cases.
- **B**: Encrypt SHA-256 digests inside SQLite WAL logs.
- **C**: Replace JSON Schema validation with raw regex.
- **D**: Embed compact child chunks for sharp cosine matching while returning full parent context around winning hits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Embed compact child chunks for sharp cosine matching while returning full parent context around winning hits. [Ref: B-02].

    - **Why A is incorrect**: Incorrect: 'Merge private personal data across unrelated cases.' fails Module 19 (B-02) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Encrypt SHA-256 digests inside SQLite WAL logs.' fails Module 19 (B-02) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Replace JSON Schema validation with raw regex.' fails Module 19 (B-02) architecture requirements.

## 5. `AI-B-Q005` (SUPP-AI-B | intermediate)

Why does Reciprocal Rank Fusion (`RRF`) sum `1 / (60 + rank)` across dense and lexical rankings rather than adding raw scores?

- **A**: BM25 scores and cosine similarity sit on incompatible scales; rank positions neutralize scale distortion cleanly.
- **B**: It reduces vector dimensionality from 128 to 60.
- **C**: Because SQLite FTS5 only outputs negative numbers.
- **D**: To guarantee cosine scores always exceed 1.0.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): BM25 scores and cosine similarity sit on incompatible scales; rank positions neutralize scale distortion cleanly. [Ref: B-03].

    - **Why B is incorrect**: Incorrect: 'It reduces vector dimensionality from 128 to 60.' fails Module 19 (B-03) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Because SQLite FTS5 only outputs negative numbers.' fails Module 19 (B-03) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'To guarantee cosine scores always exceed 1.0.' fails Module 19 (B-03) architecture requirements.

## 6. `AI-B-Q006` (SUPP-AI-B | intermediate)

Why must `LocalVectorStore.search()` require a non-empty `case_id` filter before similarity ranking?

- **A**: Improves SIMD vector throughput on Apple Silicon.
- **B**: Prevents restricted evidence from Case B from leaking into RAG prompts for Case A.
- **C**: Automatically deduplicates circular news syndication.
- **D**: Enables unauthenticated remote LAN queries.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Prevents restricted evidence from Case B from leaking into RAG prompts for Case A. [Ref: B-03].

    - **Why A is incorrect**: Incorrect: 'Improves SIMD vector throughput on Apple Silicon.' fails Module 19 (B-03) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Automatically deduplicates circular news syndication.' fails Module 19 (B-03) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Enables unauthenticated remote LAN queries.' fails Module 19 (B-03) architecture requirements.

## 7. `AI-B-Q007` (SUPP-AI-B | intermediate)

Which retrieval metric specifically measures the inverse rank `1 / r_1` of the very first relevant result across queries?

- **A**: Cross-entropy loss
- **B**: Brier calibration slope
- **C**: Mean Reciprocal Rank (MRR)
- **D**: Hamming distance

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Mean Reciprocal Rank (MRR) [Ref: B-04].

    - **Why A is incorrect**: Incorrect: 'Cross-entropy loss' fails Module 19 (B-04) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Brier calibration slope' fails Module 19 (B-04) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Hamming distance' fails Module 19 (B-04) architecture requirements.

## 8. `AI-B-Q008` (SUPP-AI-B | intermediate)

If retrieval `Recall@5` on a case benchmark is only 0.45, what should an engineer fix first?

- **A**: Raise LLM decode temperature to 0.8.
- **B**: Disable Critic citation auditing.
- **C**: Double `max_tokens` on generation.
- **D**: Chunking, hybrid lexical+dense retrieval, or query normalization—prompt wording alone cannot rescue missing context.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Chunking, hybrid lexical+dense retrieval, or query normalization—prompt wording alone cannot rescue missing context. [Ref: B-04].

    - **Why A is incorrect**: Incorrect: 'Raise LLM decode temperature to 0.8.' fails Module 19 (B-04) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Disable Critic citation auditing.' fails Module 19 (B-04) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Double `max_tokens` on generation.' fails Module 19 (B-04) architecture requirements.

## 9. `AI-B-Q009` (SUPP-AI-B | intermediate)

How does `AtlasGraphRAG` prevent AI extraction errors from corrupting verified entity-relationship graphs?

- **A**: Stages AI-proposed triples in quarantined `ai_candidate_edges` tagged `ai_inferred_candidate` until human approval promotes them.
- **B**: Deletes all observed edges before running BFS.
- **C**: Requires every AI edge to bypass `validate_citations`.
- **D**: Stores candidate triples only inside temporary SVG strings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Stages AI-proposed triples in quarantined `ai_candidate_edges` tagged `ai_inferred_candidate` until human approval promotes them. [Ref: B-05].

    - **Why B is incorrect**: Incorrect: 'Deletes all observed edges before running BFS.' fails Module 19 (B-05) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Requires every AI edge to bypass `validate_citations`.' fails Module 19 (B-05) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Stores candidate triples only inside temporary SVG strings.' fails Module 19 (B-05) architecture requirements.

## 10. `AI-B-Q010` (SUPP-AI-B | intermediate)

Why is GraphRAG superior to flat chunk retrieval for indirect multi-shell ownership questions?

- **A**: GraphRAG removes the need for primary evidence citations.
- **B**: Bounded k-hop graph traversal and connected components trace multi-step entity links missing from single paragraphs.
- **C**: It automatically translates foreign corporate laws.
- **D**: It compresses model weights to Q2_K.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Bounded k-hop graph traversal and connected components trace multi-step entity links missing from single paragraphs. [Ref: B-05].

    - **Why A is incorrect**: Incorrect: 'GraphRAG removes the need for primary evidence citations.' fails Module 19 (B-05) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'It automatically translates foreign corporate laws.' fails Module 19 (B-05) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'It compresses model weights to Q2_K.' fails Module 19 (B-05) architecture requirements.

## 11. `AI-B-Q011` (SUPP-AI-B | intermediate)

What must accompany every extracted technical IOC or organization inside `StructuredExtractor` output?

- **A**: An Admiralty A1 automatic promotion flag.
- **B**: The raw unencrypted private key of the analyst.
- **C**: Its `evidence_id`, verbatim `source_span` substring, extractor model/prompt lineage, and `requires_human_approval=True`.
- **D**: An external unverified WHOIS scrape.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Its `evidence_id`, verbatim `source_span` substring, extractor model/prompt lineage, and `requires_human_approval=True`. [Ref: B-06].

    - **Why A is incorrect**: Incorrect: 'An Admiralty A1 automatic promotion flag.' fails Module 19 (B-06) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'The raw unencrypted private key of the analyst.' fails Module 19 (B-06) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'An external unverified WHOIS scrape.' fails Module 19 (B-06) architecture requirements.

## 12. `AI-B-Q012` (SUPP-AI-B | intermediate)

What category of attributes must OSINT-ATLAS extraction schemas explicitly avoid harvesting under project ethics rules?

- **A**: Public RFC 5737 documentation IP prefixes.
- **B**: Published corporate Legal Entity Identifiers (LEIs).
- **C**: SHA-256 content integrity checksums.
- **D**: Private residential addresses, personal non-public identifiers, and leaked real credentials.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Private residential addresses, personal non-public identifiers, and leaked real credentials. [Ref: B-06].

    - **Why A is incorrect**: Incorrect: 'Public RFC 5737 documentation IP prefixes.' fails Module 19 (B-06) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Published corporate Legal Entity Identifiers (LEIs).' fails Module 19 (B-06) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'SHA-256 content integrity checksums.' fails Module 19 (B-06) architecture requirements.

## 13. `AI-B-Q013` (SUPP-AI-B | intermediate)

Why do OCR and Whisper transcripts require explicit `requires_visual_check` uncertainty flags?

- **A**: Both modalities routinely misread visually similar digits in IPs/hashes or fabricate plausible phrases during audio noise.
- **B**: OCR engines strip EXIF metadata before writing UTF-8.
- **C**: Whisper models force temperature=1.0 on all ASCII strings.
- **D**: Tesseract outputs vectors incompatible with cosine distance.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Both modalities routinely misread visually similar digits in IPs/hashes or fabricate plausible phrases during audio noise. [Ref: B-07].

    - **Why B is incorrect**: Incorrect: 'OCR engines strip EXIF metadata before writing UTF-8.' fails Module 19 (B-07) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Whisper models force temperature=1.0 on all ASCII strings.' fails Module 19 (B-07) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Tesseract outputs vectors incompatible with cosine distance.' fails Module 19 (B-07) architecture requirements.

## 14. `AI-B-Q014` (SUPP-AI-B | intermediate)

Why do OSINT-ATLAS agents call 12 typed tools instead of executing arbitrary shell commands?

- **A**: Shell tools run slower than SQLite queries.
- **B**: Typed, case-scoped tools enforce argument validation, read-only defaults, and zero arbitrary shell/SSRF blast radius under injection.
- **C**: Typed tools eliminate the need for unit tests.
- **D**: Python cannot spawn child subprocesses.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Typed, case-scoped tools enforce argument validation, read-only defaults, and zero arbitrary shell/SSRF blast radius under injection. [Ref: B-08].

    - **Why A is incorrect**: Incorrect: 'Shell tools run slower than SQLite queries.' fails Module 19 (B-08) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Typed tools eliminate the need for unit tests.' fails Module 19 (B-08) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Python cannot spawn child subprocesses.' fails Module 19 (B-08) architecture requirements.

## 15. `AI-B-Q015` (SUPP-AI-B | intermediate)

What happens when `IntelligenceToolRegistry.call_tool('generate_report_draft', ...)` runs with `analyst_approved=False`?

- **A**: The tool drafts and exports a final PDF to `docs/`.
- **B**: The tool silently downgrades the TLP classification.
- **C**: Execution blocks cleanly with `status='blocked_pending_approval'`.
- **D**: Case isolation resets to empty string.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Execution blocks cleanly with `status='blocked_pending_approval'`. [Ref: B-08].

    - **Why A is incorrect**: Incorrect: 'The tool drafts and exports a final PDF to `docs/`.' fails Module 19 (B-08) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'The tool silently downgrades the TLP classification.' fails Module 19 (B-08) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Case isolation resets to empty string.' fails Module 19 (B-08) architecture requirements.

## 16. `AI-B-Q016` (SUPP-AI-B | intermediate)

In `AtlasMCPServer`, which URI format enforces read-only case-isolated evidence inspection?

- **A**: `file:///etc/passwd` resolved via local shell.
- **B**: `http://0.0.0.0:11434/raw` without auth.
- **C**: `mcp://global/all-cases/*`.
- **D**: `atlas://case/{case_id}/evidence/{evidence_id}` validated against `active_case_id`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): `atlas://case/{case_id}/evidence/{evidence_id}` validated against `active_case_id`. [Ref: B-09].

    - **Why A is incorrect**: Incorrect: '`file:///etc/passwd` resolved via local shell.' fails Module 19 (B-09) architecture requirements.
    - **Why B is incorrect**: Incorrect: '`http://0.0.0.0:11434/raw` without auth.' fails Module 19 (B-09) architecture requirements.
    - **Why C is incorrect**: Incorrect: '`mcp://global/all-cases/*`.' fails Module 19 (B-09) architecture requirements.

## 17. `AI-B-Q017` (SUPP-AI-B | intermediate)

Why does `AtlasMCPServer` initialize with `read_only_mode=True` by default?

- **A**: Ensures connected MCP hosts/agents can inspect evidence and run analyses without modifying case records or staging reports unapproved.
- **B**: Prevents JSON-RPC 2.0 `initialize` handshakes.
- **C**: Disables JSONL audit logging on disk.
- **D**: Restricts `tools/list` to 3 tools.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Ensures connected MCP hosts/agents can inspect evidence and run analyses without modifying case records or staging reports unapproved. [Ref: B-09].

    - **Why B is incorrect**: Incorrect: 'Prevents JSON-RPC 2.0 `initialize` handshakes.' fails Module 19 (B-09) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Disables JSONL audit logging on disk.' fails Module 19 (B-09) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Restricts `tools/list` to 3 tools.' fails Module 19 (B-09) architecture requirements.

## 18. `AI-B-Q018` (SUPP-AI-B | intermediate)

How does OSINT-ATLAS avoid runaway token costs and infinite loops in multi-agent workflows?

- **A**: Allows unconstrained ReAct loops until local RAM exhausts.
- **B**: Executes an 8-stage finite state machine enforcing `max_steps`, `max_tokens`, and duplicate step-signature detection.
- **C**: Replaces `CriticAgent` with a creative poet agent.
- **D**: Clears trace history after step 3.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Executes an 8-stage finite state machine enforcing `max_steps`, `max_tokens`, and duplicate step-signature detection. [Ref: B-10].

    - **Why A is incorrect**: Incorrect: 'Allows unconstrained ReAct loops until local RAM exhausts.' fails Module 19 (B-10) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Replaces `CriticAgent` with a creative poet agent.' fails Module 19 (B-10) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Clears trace history after step 3.' fails Module 19 (B-10) architecture requirements.

## 19. `AI-B-Q019` (SUPP-AI-B | intermediate)

What specific flaw triggers `CriticAgent` to block `ReportDraftingAgent` from drafting a grounded claim?

- **A**: Having more than two independent sources corroborate a fact.
- **B**: Setting LLM temperature to 0.0.
- **C**: Missing or invalid `EV-*` citation IDs inside the active case database.
- **D**: Using `DeterministicHashEmbedder` on CPU.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Missing or invalid `EV-*` citation IDs inside the active case database. [Ref: B-11].

    - **Why A is incorrect**: Incorrect: 'Having more than two independent sources corroborate a fact.' fails Module 19 (B-11) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Setting LLM temperature to 0.0.' fails Module 19 (B-11) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Using `DeterministicHashEmbedder` on CPU.' fails Module 19 (B-11) architecture requirements.

## 20. `AI-B-Q020` (SUPP-AI-B | intermediate)

Why can two seemingly separate sources (`SRC-REG` and `SRC-BLOG`) still trigger circular-reporting alerts in `evaluate_source_records`?

- **A**: Their SHA-256 digests differ by two bits.
- **B**: Both exist inside the same SQLite database.
- **C**: Both contain RFC 2606 example domains.
- **D**: Both share an identical `root_origin_id`, indicating dependent downstream syndication rather than independent corroboration.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Both share an identical `root_origin_id`, indicating dependent downstream syndication rather than independent corroboration. [Ref: B-12].

    - **Why A is incorrect**: Incorrect: 'Their SHA-256 digests differ by two bits.' fails Module 19 (B-12) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Both exist inside the same SQLite database.' fails Module 19 (B-12) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Both contain RFC 2606 example domains.' fails Module 19 (B-12) architecture requirements.

## 21. `AI-B-Q021` (SUPP-AI-B | beginner)

[Module 19 Scenario #21] Suppose a junior analyst configures `osint-ai-*` tools: what breaks provenance when a RAG pipeline omits `evidence_id` and `content_hash` from retrieved chunks?

- **A**: Analysts cannot verify which primary artifact supports generated claims or whether text was altered.
- **B**: HNSW graphs fail to build on CPU hardware.
- **C**: JSON Schema validators refuse ASCII arrays.
- **D**: BPE tokenizers emit zero tokens.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Analysts cannot verify which primary artifact supports generated claims or whether text was altered. [Ref: B-01].

    - **Why B is incorrect**: Incorrect: 'HNSW graphs fail to build on CPU hardware.' fails Module 19 (B-01) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'JSON Schema validators refuse ASCII arrays.' fails Module 19 (B-01) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'BPE tokenizers emit zero tokens.' fails Module 19 (B-01) architecture requirements.

## 22. `AI-B-Q022` (SUPP-AI-B | beginner)

[Module 19 Scenario #22] Suppose a junior analyst configures `osint-ai-*` tools: when `HybridRetriever.retrieve()` returns zero chunks inside an active case, how should an evidence-grounded RAG pipeline respond?

- **A**: Retry without `case_id` filters across unrelated cases.
- **B**: Abstain explicitly using `status='insufficient_evidence'` rather than answering from model priors.
- **C**: Raise temperature to 1.0 until a plausible citation appears.
- **D**: Accept an external web search summary without provenance.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Abstain explicitly using `status='insufficient_evidence'` rather than answering from model priors. [Ref: B-01].

    - **Why A is incorrect**: Incorrect: 'Retry without `case_id` filters across unrelated cases.' fails Module 19 (B-01) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Raise temperature to 1.0 until a plausible citation appears.' fails Module 19 (B-01) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Accept an external web search summary without provenance.' fails Module 19 (B-01) architecture requirements.

## 23. `AI-B-Q023` (SUPP-AI-B | beginner)

[Module 19 Scenario #23] Suppose a junior analyst configures `osint-ai-*` tools: why does sentence-aware sliding window chunking (`overlap_chars=80`) beat rigid fixed-character slicing?

- **A**: It doubles the context window inside GGUF models.
- **B**: It removes the need for SQLite FTS5 tables.
- **C**: It preserves indicator boundaries like IPs/dates cleanly while keeping cross-sentence co-reference intact across adjacent chunks.
- **D**: It converts lossy OCR images into valid JSON.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): It preserves indicator boundaries like IPs/dates cleanly while keeping cross-sentence co-reference intact across adjacent chunks. [Ref: B-02].

    - **Why A is incorrect**: Incorrect: 'It doubles the context window inside GGUF models.' fails Module 19 (B-02) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'It removes the need for SQLite FTS5 tables.' fails Module 19 (B-02) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'It converts lossy OCR images into valid JSON.' fails Module 19 (B-02) architecture requirements.

## 24. `AI-B-Q024` (SUPP-AI-B | beginner)

[Module 19 Scenario #24] Suppose a junior analyst configures `osint-ai-*` tools: what is the purpose of Parent-Child chunk retrieval in OSINT document analysis?

- **A**: Merge private personal data across unrelated cases.
- **B**: Encrypt SHA-256 digests inside SQLite WAL logs.
- **C**: Replace JSON Schema validation with raw regex.
- **D**: Embed compact child chunks for sharp cosine matching while returning full parent context around winning hits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Embed compact child chunks for sharp cosine matching while returning full parent context around winning hits. [Ref: B-02].

    - **Why A is incorrect**: Incorrect: 'Merge private personal data across unrelated cases.' fails Module 19 (B-02) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Encrypt SHA-256 digests inside SQLite WAL logs.' fails Module 19 (B-02) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Replace JSON Schema validation with raw regex.' fails Module 19 (B-02) architecture requirements.

## 25. `AI-B-Q025` (SUPP-AI-B | beginner)

[Module 19 Scenario #25] Suppose a junior analyst configures `osint-ai-*` tools: why does Reciprocal Rank Fusion (`RRF`) sum `1 / (60 + rank)` across dense and lexical rankings rather than adding raw scores?

- **A**: BM25 scores and cosine similarity sit on incompatible scales; rank positions neutralize scale distortion cleanly.
- **B**: It reduces vector dimensionality from 128 to 60.
- **C**: Because SQLite FTS5 only outputs negative numbers.
- **D**: To guarantee cosine scores always exceed 1.0.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): BM25 scores and cosine similarity sit on incompatible scales; rank positions neutralize scale distortion cleanly. [Ref: B-03].

    - **Why B is incorrect**: Incorrect: 'It reduces vector dimensionality from 128 to 60.' fails Module 19 (B-03) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Because SQLite FTS5 only outputs negative numbers.' fails Module 19 (B-03) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'To guarantee cosine scores always exceed 1.0.' fails Module 19 (B-03) architecture requirements.

## 26. `AI-B-Q026` (SUPP-AI-B | beginner)

[Module 19 Scenario #26] Suppose a junior analyst configures `osint-ai-*` tools: why must `LocalVectorStore.search()` require a non-empty `case_id` filter before similarity ranking?

- **A**: Improves SIMD vector throughput on Apple Silicon.
- **B**: Prevents restricted evidence from Case B from leaking into RAG prompts for Case A.
- **C**: Automatically deduplicates circular news syndication.
- **D**: Enables unauthenticated remote LAN queries.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Prevents restricted evidence from Case B from leaking into RAG prompts for Case A. [Ref: B-03].

    - **Why A is incorrect**: Incorrect: 'Improves SIMD vector throughput on Apple Silicon.' fails Module 19 (B-03) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Automatically deduplicates circular news syndication.' fails Module 19 (B-03) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Enables unauthenticated remote LAN queries.' fails Module 19 (B-03) architecture requirements.

## 27. `AI-B-Q027` (SUPP-AI-B | beginner)

[Module 19 Scenario #27] Suppose a junior analyst configures `osint-ai-*` tools: which retrieval metric specifically measures the inverse rank `1 / r_1` of the very first relevant result across queries?

- **A**: Cross-entropy loss
- **B**: Brier calibration slope
- **C**: Mean Reciprocal Rank (MRR)
- **D**: Hamming distance

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Mean Reciprocal Rank (MRR) [Ref: B-04].

    - **Why A is incorrect**: Incorrect: 'Cross-entropy loss' fails Module 19 (B-04) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Brier calibration slope' fails Module 19 (B-04) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Hamming distance' fails Module 19 (B-04) architecture requirements.

## 28. `AI-B-Q028` (SUPP-AI-B | beginner)

[Module 19 Scenario #28] Suppose a junior analyst configures `osint-ai-*` tools: if retrieval `Recall@5` on a case benchmark is only 0.45, what should an engineer fix first?

- **A**: Raise LLM decode temperature to 0.8.
- **B**: Disable Critic citation auditing.
- **C**: Double `max_tokens` on generation.
- **D**: Chunking, hybrid lexical+dense retrieval, or query normalization—prompt wording alone cannot rescue missing context.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Chunking, hybrid lexical+dense retrieval, or query normalization—prompt wording alone cannot rescue missing context. [Ref: B-04].

    - **Why A is incorrect**: Incorrect: 'Raise LLM decode temperature to 0.8.' fails Module 19 (B-04) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Disable Critic citation auditing.' fails Module 19 (B-04) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Double `max_tokens` on generation.' fails Module 19 (B-04) architecture requirements.

## 29. `AI-B-Q029` (SUPP-AI-B | beginner)

[Module 19 Scenario #29] Suppose a junior analyst configures `osint-ai-*` tools: how does `AtlasGraphRAG` prevent AI extraction errors from corrupting verified entity-relationship graphs?

- **A**: Stages AI-proposed triples in quarantined `ai_candidate_edges` tagged `ai_inferred_candidate` until human approval promotes them.
- **B**: Deletes all observed edges before running BFS.
- **C**: Requires every AI edge to bypass `validate_citations`.
- **D**: Stores candidate triples only inside temporary SVG strings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Stages AI-proposed triples in quarantined `ai_candidate_edges` tagged `ai_inferred_candidate` until human approval promotes them. [Ref: B-05].

    - **Why B is incorrect**: Incorrect: 'Deletes all observed edges before running BFS.' fails Module 19 (B-05) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Requires every AI edge to bypass `validate_citations`.' fails Module 19 (B-05) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Stores candidate triples only inside temporary SVG strings.' fails Module 19 (B-05) architecture requirements.

## 30. `AI-B-Q030` (SUPP-AI-B | beginner)

[Module 19 Scenario #30] Suppose a junior analyst configures `osint-ai-*` tools: why is GraphRAG superior to flat chunk retrieval for indirect multi-shell ownership questions?

- **A**: GraphRAG removes the need for primary evidence citations.
- **B**: Bounded k-hop graph traversal and connected components trace multi-step entity links missing from single paragraphs.
- **C**: It automatically translates foreign corporate laws.
- **D**: It compresses model weights to Q2_K.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Bounded k-hop graph traversal and connected components trace multi-step entity links missing from single paragraphs. [Ref: B-05].

    - **Why A is incorrect**: Incorrect: 'GraphRAG removes the need for primary evidence citations.' fails Module 19 (B-05) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'It automatically translates foreign corporate laws.' fails Module 19 (B-05) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'It compresses model weights to Q2_K.' fails Module 19 (B-05) architecture requirements.

## 31. `AI-B-Q031` (SUPP-AI-B | beginner)

[Module 19 Scenario #31] Suppose a junior analyst configures `osint-ai-*` tools: what must accompany every extracted technical IOC or organization inside `StructuredExtractor` output?

- **A**: An Admiralty A1 automatic promotion flag.
- **B**: The raw unencrypted private key of the analyst.
- **C**: Its `evidence_id`, verbatim `source_span` substring, extractor model/prompt lineage, and `requires_human_approval=True`.
- **D**: An external unverified WHOIS scrape.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Its `evidence_id`, verbatim `source_span` substring, extractor model/prompt lineage, and `requires_human_approval=True`. [Ref: B-06].

    - **Why A is incorrect**: Incorrect: 'An Admiralty A1 automatic promotion flag.' fails Module 19 (B-06) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'The raw unencrypted private key of the analyst.' fails Module 19 (B-06) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'An external unverified WHOIS scrape.' fails Module 19 (B-06) architecture requirements.

## 32. `AI-B-Q032` (SUPP-AI-B | beginner)

[Module 19 Scenario #32] Suppose a junior analyst configures `osint-ai-*` tools: what category of attributes must OSINT-ATLAS extraction schemas explicitly avoid harvesting under project ethics rules?

- **A**: Public RFC 5737 documentation IP prefixes.
- **B**: Published corporate Legal Entity Identifiers (LEIs).
- **C**: SHA-256 content integrity checksums.
- **D**: Private residential addresses, personal non-public identifiers, and leaked real credentials.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Private residential addresses, personal non-public identifiers, and leaked real credentials. [Ref: B-06].

    - **Why A is incorrect**: Incorrect: 'Public RFC 5737 documentation IP prefixes.' fails Module 19 (B-06) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Published corporate Legal Entity Identifiers (LEIs).' fails Module 19 (B-06) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'SHA-256 content integrity checksums.' fails Module 19 (B-06) architecture requirements.

## 33. `AI-B-Q033` (SUPP-AI-B | beginner)

[Module 19 Scenario #33] Suppose a junior analyst configures `osint-ai-*` tools: why do OCR and Whisper transcripts require explicit `requires_visual_check` uncertainty flags?

- **A**: Both modalities routinely misread visually similar digits in IPs/hashes or fabricate plausible phrases during audio noise.
- **B**: OCR engines strip EXIF metadata before writing UTF-8.
- **C**: Whisper models force temperature=1.0 on all ASCII strings.
- **D**: Tesseract outputs vectors incompatible with cosine distance.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Both modalities routinely misread visually similar digits in IPs/hashes or fabricate plausible phrases during audio noise. [Ref: B-07].

    - **Why B is incorrect**: Incorrect: 'OCR engines strip EXIF metadata before writing UTF-8.' fails Module 19 (B-07) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Whisper models force temperature=1.0 on all ASCII strings.' fails Module 19 (B-07) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Tesseract outputs vectors incompatible with cosine distance.' fails Module 19 (B-07) architecture requirements.

## 34. `AI-B-Q034` (SUPP-AI-B | beginner)

[Module 19 Scenario #34] Suppose a junior analyst configures `osint-ai-*` tools: why do OSINT-ATLAS agents call 12 typed tools instead of executing arbitrary shell commands?

- **A**: Shell tools run slower than SQLite queries.
- **B**: Typed, case-scoped tools enforce argument validation, read-only defaults, and zero arbitrary shell/SSRF blast radius under injection.
- **C**: Typed tools eliminate the need for unit tests.
- **D**: Python cannot spawn child subprocesses.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Typed, case-scoped tools enforce argument validation, read-only defaults, and zero arbitrary shell/SSRF blast radius under injection. [Ref: B-08].

    - **Why A is incorrect**: Incorrect: 'Shell tools run slower than SQLite queries.' fails Module 19 (B-08) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Typed tools eliminate the need for unit tests.' fails Module 19 (B-08) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Python cannot spawn child subprocesses.' fails Module 19 (B-08) architecture requirements.

## 35. `AI-B-Q035` (SUPP-AI-B | beginner)

[Module 19 Scenario #35] Suppose a junior analyst configures `osint-ai-*` tools: what happens when `IntelligenceToolRegistry.call_tool('generate_report_draft', ...)` runs with `analyst_approved=False`?

- **A**: The tool drafts and exports a final PDF to `docs/`.
- **B**: The tool silently downgrades the TLP classification.
- **C**: Execution blocks cleanly with `status='blocked_pending_approval'`.
- **D**: Case isolation resets to empty string.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Execution blocks cleanly with `status='blocked_pending_approval'`. [Ref: B-08].

    - **Why A is incorrect**: Incorrect: 'The tool drafts and exports a final PDF to `docs/`.' fails Module 19 (B-08) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'The tool silently downgrades the TLP classification.' fails Module 19 (B-08) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Case isolation resets to empty string.' fails Module 19 (B-08) architecture requirements.

## 36. `AI-B-Q036` (SUPP-AI-B | beginner)

[Module 19 Scenario #36] Suppose a junior analyst configures `osint-ai-*` tools: in `AtlasMCPServer`, which URI format enforces read-only case-isolated evidence inspection?

- **A**: `file:///etc/passwd` resolved via local shell.
- **B**: `http://0.0.0.0:11434/raw` without auth.
- **C**: `mcp://global/all-cases/*`.
- **D**: `atlas://case/{case_id}/evidence/{evidence_id}` validated against `active_case_id`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): `atlas://case/{case_id}/evidence/{evidence_id}` validated against `active_case_id`. [Ref: B-09].

    - **Why A is incorrect**: Incorrect: '`file:///etc/passwd` resolved via local shell.' fails Module 19 (B-09) architecture requirements.
    - **Why B is incorrect**: Incorrect: '`http://0.0.0.0:11434/raw` without auth.' fails Module 19 (B-09) architecture requirements.
    - **Why C is incorrect**: Incorrect: '`mcp://global/all-cases/*`.' fails Module 19 (B-09) architecture requirements.

## 37. `AI-B-Q037` (SUPP-AI-B | beginner)

[Module 19 Scenario #37] Suppose a junior analyst configures `osint-ai-*` tools: why does `AtlasMCPServer` initialize with `read_only_mode=True` by default?

- **A**: Ensures connected MCP hosts/agents can inspect evidence and run analyses without modifying case records or staging reports unapproved.
- **B**: Prevents JSON-RPC 2.0 `initialize` handshakes.
- **C**: Disables JSONL audit logging on disk.
- **D**: Restricts `tools/list` to 3 tools.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Ensures connected MCP hosts/agents can inspect evidence and run analyses without modifying case records or staging reports unapproved. [Ref: B-09].

    - **Why B is incorrect**: Incorrect: 'Prevents JSON-RPC 2.0 `initialize` handshakes.' fails Module 19 (B-09) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Disables JSONL audit logging on disk.' fails Module 19 (B-09) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Restricts `tools/list` to 3 tools.' fails Module 19 (B-09) architecture requirements.

## 38. `AI-B-Q038` (SUPP-AI-B | beginner)

[Module 19 Scenario #38] Suppose a junior analyst configures `osint-ai-*` tools: how does OSINT-ATLAS avoid runaway token costs and infinite loops in multi-agent workflows?

- **A**: Allows unconstrained ReAct loops until local RAM exhausts.
- **B**: Executes an 8-stage finite state machine enforcing `max_steps`, `max_tokens`, and duplicate step-signature detection.
- **C**: Replaces `CriticAgent` with a creative poet agent.
- **D**: Clears trace history after step 3.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Executes an 8-stage finite state machine enforcing `max_steps`, `max_tokens`, and duplicate step-signature detection. [Ref: B-10].

    - **Why A is incorrect**: Incorrect: 'Allows unconstrained ReAct loops until local RAM exhausts.' fails Module 19 (B-10) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Replaces `CriticAgent` with a creative poet agent.' fails Module 19 (B-10) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Clears trace history after step 3.' fails Module 19 (B-10) architecture requirements.

## 39. `AI-B-Q039` (SUPP-AI-B | beginner)

[Module 19 Scenario #39] Suppose a junior analyst configures `osint-ai-*` tools: what specific flaw triggers `CriticAgent` to block `ReportDraftingAgent` from drafting a grounded claim?

- **A**: Having more than two independent sources corroborate a fact.
- **B**: Setting LLM temperature to 0.0.
- **C**: Missing or invalid `EV-*` citation IDs inside the active case database.
- **D**: Using `DeterministicHashEmbedder` on CPU.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Missing or invalid `EV-*` citation IDs inside the active case database. [Ref: B-11].

    - **Why A is incorrect**: Incorrect: 'Having more than two independent sources corroborate a fact.' fails Module 19 (B-11) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Setting LLM temperature to 0.0.' fails Module 19 (B-11) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Using `DeterministicHashEmbedder` on CPU.' fails Module 19 (B-11) architecture requirements.

## 40. `AI-B-Q040` (SUPP-AI-B | beginner)

[Module 19 Scenario #40] Suppose a junior analyst configures `osint-ai-*` tools: why can two seemingly separate sources (`SRC-REG` and `SRC-BLOG`) still trigger circular-reporting alerts in `evaluate_source_records`?

- **A**: Their SHA-256 digests differ by two bits.
- **B**: Both exist inside the same SQLite database.
- **C**: Both contain RFC 2606 example domains.
- **D**: Both share an identical `root_origin_id`, indicating dependent downstream syndication rather than independent corroboration.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Both share an identical `root_origin_id`, indicating dependent downstream syndication rather than independent corroboration. [Ref: B-12].

    - **Why A is incorrect**: Incorrect: 'Their SHA-256 digests differ by two bits.' fails Module 19 (B-12) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Both exist inside the same SQLite database.' fails Module 19 (B-12) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Both contain RFC 2606 example domains.' fails Module 19 (B-12) architecture requirements.

## 41. `AI-B-Q041` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #41] During a security and reproducibility review of `B-01`: what breaks provenance when a RAG pipeline omits `evidence_id` and `content_hash` from retrieved chunks?

- **A**: Analysts cannot verify which primary artifact supports generated claims or whether text was altered.
- **B**: HNSW graphs fail to build on CPU hardware.
- **C**: JSON Schema validators refuse ASCII arrays.
- **D**: BPE tokenizers emit zero tokens.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Analysts cannot verify which primary artifact supports generated claims or whether text was altered. [Ref: B-01].

    - **Why B is incorrect**: Incorrect: 'HNSW graphs fail to build on CPU hardware.' fails Module 19 (B-01) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'JSON Schema validators refuse ASCII arrays.' fails Module 19 (B-01) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'BPE tokenizers emit zero tokens.' fails Module 19 (B-01) architecture requirements.

## 42. `AI-B-Q042` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #42] During a security and reproducibility review of `B-01`: when `HybridRetriever.retrieve()` returns zero chunks inside an active case, how should an evidence-grounded RAG pipeline respond?

- **A**: Retry without `case_id` filters across unrelated cases.
- **B**: Abstain explicitly using `status='insufficient_evidence'` rather than answering from model priors.
- **C**: Raise temperature to 1.0 until a plausible citation appears.
- **D**: Accept an external web search summary without provenance.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Abstain explicitly using `status='insufficient_evidence'` rather than answering from model priors. [Ref: B-01].

    - **Why A is incorrect**: Incorrect: 'Retry without `case_id` filters across unrelated cases.' fails Module 19 (B-01) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Raise temperature to 1.0 until a plausible citation appears.' fails Module 19 (B-01) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Accept an external web search summary without provenance.' fails Module 19 (B-01) architecture requirements.

## 43. `AI-B-Q043` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #43] During a security and reproducibility review of `B-02`: why does sentence-aware sliding window chunking (`overlap_chars=80`) beat rigid fixed-character slicing?

- **A**: It doubles the context window inside GGUF models.
- **B**: It removes the need for SQLite FTS5 tables.
- **C**: It preserves indicator boundaries like IPs/dates cleanly while keeping cross-sentence co-reference intact across adjacent chunks.
- **D**: It converts lossy OCR images into valid JSON.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): It preserves indicator boundaries like IPs/dates cleanly while keeping cross-sentence co-reference intact across adjacent chunks. [Ref: B-02].

    - **Why A is incorrect**: Incorrect: 'It doubles the context window inside GGUF models.' fails Module 19 (B-02) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'It removes the need for SQLite FTS5 tables.' fails Module 19 (B-02) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'It converts lossy OCR images into valid JSON.' fails Module 19 (B-02) architecture requirements.

## 44. `AI-B-Q044` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #44] During a security and reproducibility review of `B-02`: what is the purpose of Parent-Child chunk retrieval in OSINT document analysis?

- **A**: Merge private personal data across unrelated cases.
- **B**: Encrypt SHA-256 digests inside SQLite WAL logs.
- **C**: Replace JSON Schema validation with raw regex.
- **D**: Embed compact child chunks for sharp cosine matching while returning full parent context around winning hits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Embed compact child chunks for sharp cosine matching while returning full parent context around winning hits. [Ref: B-02].

    - **Why A is incorrect**: Incorrect: 'Merge private personal data across unrelated cases.' fails Module 19 (B-02) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Encrypt SHA-256 digests inside SQLite WAL logs.' fails Module 19 (B-02) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Replace JSON Schema validation with raw regex.' fails Module 19 (B-02) architecture requirements.

## 45. `AI-B-Q045` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #45] During a security and reproducibility review of `B-03`: why does Reciprocal Rank Fusion (`RRF`) sum `1 / (60 + rank)` across dense and lexical rankings rather than adding raw scores?

- **A**: BM25 scores and cosine similarity sit on incompatible scales; rank positions neutralize scale distortion cleanly.
- **B**: It reduces vector dimensionality from 128 to 60.
- **C**: Because SQLite FTS5 only outputs negative numbers.
- **D**: To guarantee cosine scores always exceed 1.0.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): BM25 scores and cosine similarity sit on incompatible scales; rank positions neutralize scale distortion cleanly. [Ref: B-03].

    - **Why B is incorrect**: Incorrect: 'It reduces vector dimensionality from 128 to 60.' fails Module 19 (B-03) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Because SQLite FTS5 only outputs negative numbers.' fails Module 19 (B-03) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'To guarantee cosine scores always exceed 1.0.' fails Module 19 (B-03) architecture requirements.

## 46. `AI-B-Q046` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #46] During a security and reproducibility review of `B-03`: why must `LocalVectorStore.search()` require a non-empty `case_id` filter before similarity ranking?

- **A**: Improves SIMD vector throughput on Apple Silicon.
- **B**: Prevents restricted evidence from Case B from leaking into RAG prompts for Case A.
- **C**: Automatically deduplicates circular news syndication.
- **D**: Enables unauthenticated remote LAN queries.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Prevents restricted evidence from Case B from leaking into RAG prompts for Case A. [Ref: B-03].

    - **Why A is incorrect**: Incorrect: 'Improves SIMD vector throughput on Apple Silicon.' fails Module 19 (B-03) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Automatically deduplicates circular news syndication.' fails Module 19 (B-03) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Enables unauthenticated remote LAN queries.' fails Module 19 (B-03) architecture requirements.

## 47. `AI-B-Q047` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #47] During a security and reproducibility review of `B-04`: which retrieval metric specifically measures the inverse rank `1 / r_1` of the very first relevant result across queries?

- **A**: Cross-entropy loss
- **B**: Brier calibration slope
- **C**: Mean Reciprocal Rank (MRR)
- **D**: Hamming distance

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Mean Reciprocal Rank (MRR) [Ref: B-04].

    - **Why A is incorrect**: Incorrect: 'Cross-entropy loss' fails Module 19 (B-04) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Brier calibration slope' fails Module 19 (B-04) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Hamming distance' fails Module 19 (B-04) architecture requirements.

## 48. `AI-B-Q048` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #48] During a security and reproducibility review of `B-04`: if retrieval `Recall@5` on a case benchmark is only 0.45, what should an engineer fix first?

- **A**: Raise LLM decode temperature to 0.8.
- **B**: Disable Critic citation auditing.
- **C**: Double `max_tokens` on generation.
- **D**: Chunking, hybrid lexical+dense retrieval, or query normalization—prompt wording alone cannot rescue missing context.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Chunking, hybrid lexical+dense retrieval, or query normalization—prompt wording alone cannot rescue missing context. [Ref: B-04].

    - **Why A is incorrect**: Incorrect: 'Raise LLM decode temperature to 0.8.' fails Module 19 (B-04) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Disable Critic citation auditing.' fails Module 19 (B-04) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Double `max_tokens` on generation.' fails Module 19 (B-04) architecture requirements.

## 49. `AI-B-Q049` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #49] During a security and reproducibility review of `B-05`: how does `AtlasGraphRAG` prevent AI extraction errors from corrupting verified entity-relationship graphs?

- **A**: Stages AI-proposed triples in quarantined `ai_candidate_edges` tagged `ai_inferred_candidate` until human approval promotes them.
- **B**: Deletes all observed edges before running BFS.
- **C**: Requires every AI edge to bypass `validate_citations`.
- **D**: Stores candidate triples only inside temporary SVG strings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Stages AI-proposed triples in quarantined `ai_candidate_edges` tagged `ai_inferred_candidate` until human approval promotes them. [Ref: B-05].

    - **Why B is incorrect**: Incorrect: 'Deletes all observed edges before running BFS.' fails Module 19 (B-05) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Requires every AI edge to bypass `validate_citations`.' fails Module 19 (B-05) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Stores candidate triples only inside temporary SVG strings.' fails Module 19 (B-05) architecture requirements.

## 50. `AI-B-Q050` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #50] During a security and reproducibility review of `B-05`: why is GraphRAG superior to flat chunk retrieval for indirect multi-shell ownership questions?

- **A**: GraphRAG removes the need for primary evidence citations.
- **B**: Bounded k-hop graph traversal and connected components trace multi-step entity links missing from single paragraphs.
- **C**: It automatically translates foreign corporate laws.
- **D**: It compresses model weights to Q2_K.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Bounded k-hop graph traversal and connected components trace multi-step entity links missing from single paragraphs. [Ref: B-05].

    - **Why A is incorrect**: Incorrect: 'GraphRAG removes the need for primary evidence citations.' fails Module 19 (B-05) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'It automatically translates foreign corporate laws.' fails Module 19 (B-05) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'It compresses model weights to Q2_K.' fails Module 19 (B-05) architecture requirements.

## 51. `AI-B-Q051` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #51] During a security and reproducibility review of `B-06`: what must accompany every extracted technical IOC or organization inside `StructuredExtractor` output?

- **A**: An Admiralty A1 automatic promotion flag.
- **B**: The raw unencrypted private key of the analyst.
- **C**: Its `evidence_id`, verbatim `source_span` substring, extractor model/prompt lineage, and `requires_human_approval=True`.
- **D**: An external unverified WHOIS scrape.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Its `evidence_id`, verbatim `source_span` substring, extractor model/prompt lineage, and `requires_human_approval=True`. [Ref: B-06].

    - **Why A is incorrect**: Incorrect: 'An Admiralty A1 automatic promotion flag.' fails Module 19 (B-06) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'The raw unencrypted private key of the analyst.' fails Module 19 (B-06) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'An external unverified WHOIS scrape.' fails Module 19 (B-06) architecture requirements.

## 52. `AI-B-Q052` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #52] During a security and reproducibility review of `B-06`: what category of attributes must OSINT-ATLAS extraction schemas explicitly avoid harvesting under project ethics rules?

- **A**: Public RFC 5737 documentation IP prefixes.
- **B**: Published corporate Legal Entity Identifiers (LEIs).
- **C**: SHA-256 content integrity checksums.
- **D**: Private residential addresses, personal non-public identifiers, and leaked real credentials.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Private residential addresses, personal non-public identifiers, and leaked real credentials. [Ref: B-06].

    - **Why A is incorrect**: Incorrect: 'Public RFC 5737 documentation IP prefixes.' fails Module 19 (B-06) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Published corporate Legal Entity Identifiers (LEIs).' fails Module 19 (B-06) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'SHA-256 content integrity checksums.' fails Module 19 (B-06) architecture requirements.

## 53. `AI-B-Q053` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #53] During a security and reproducibility review of `B-07`: why do OCR and Whisper transcripts require explicit `requires_visual_check` uncertainty flags?

- **A**: Both modalities routinely misread visually similar digits in IPs/hashes or fabricate plausible phrases during audio noise.
- **B**: OCR engines strip EXIF metadata before writing UTF-8.
- **C**: Whisper models force temperature=1.0 on all ASCII strings.
- **D**: Tesseract outputs vectors incompatible with cosine distance.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Both modalities routinely misread visually similar digits in IPs/hashes or fabricate plausible phrases during audio noise. [Ref: B-07].

    - **Why B is incorrect**: Incorrect: 'OCR engines strip EXIF metadata before writing UTF-8.' fails Module 19 (B-07) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Whisper models force temperature=1.0 on all ASCII strings.' fails Module 19 (B-07) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Tesseract outputs vectors incompatible with cosine distance.' fails Module 19 (B-07) architecture requirements.

## 54. `AI-B-Q054` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #54] During a security and reproducibility review of `B-08`: why do OSINT-ATLAS agents call 12 typed tools instead of executing arbitrary shell commands?

- **A**: Shell tools run slower than SQLite queries.
- **B**: Typed, case-scoped tools enforce argument validation, read-only defaults, and zero arbitrary shell/SSRF blast radius under injection.
- **C**: Typed tools eliminate the need for unit tests.
- **D**: Python cannot spawn child subprocesses.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Typed, case-scoped tools enforce argument validation, read-only defaults, and zero arbitrary shell/SSRF blast radius under injection. [Ref: B-08].

    - **Why A is incorrect**: Incorrect: 'Shell tools run slower than SQLite queries.' fails Module 19 (B-08) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Typed tools eliminate the need for unit tests.' fails Module 19 (B-08) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Python cannot spawn child subprocesses.' fails Module 19 (B-08) architecture requirements.

## 55. `AI-B-Q055` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #55] During a security and reproducibility review of `B-08`: what happens when `IntelligenceToolRegistry.call_tool('generate_report_draft', ...)` runs with `analyst_approved=False`?

- **A**: The tool drafts and exports a final PDF to `docs/`.
- **B**: The tool silently downgrades the TLP classification.
- **C**: Execution blocks cleanly with `status='blocked_pending_approval'`.
- **D**: Case isolation resets to empty string.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Execution blocks cleanly with `status='blocked_pending_approval'`. [Ref: B-08].

    - **Why A is incorrect**: Incorrect: 'The tool drafts and exports a final PDF to `docs/`.' fails Module 19 (B-08) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'The tool silently downgrades the TLP classification.' fails Module 19 (B-08) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Case isolation resets to empty string.' fails Module 19 (B-08) architecture requirements.

## 56. `AI-B-Q056` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #56] During a security and reproducibility review of `B-09`: in `AtlasMCPServer`, which URI format enforces read-only case-isolated evidence inspection?

- **A**: `file:///etc/passwd` resolved via local shell.
- **B**: `http://0.0.0.0:11434/raw` without auth.
- **C**: `mcp://global/all-cases/*`.
- **D**: `atlas://case/{case_id}/evidence/{evidence_id}` validated against `active_case_id`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): `atlas://case/{case_id}/evidence/{evidence_id}` validated against `active_case_id`. [Ref: B-09].

    - **Why A is incorrect**: Incorrect: '`file:///etc/passwd` resolved via local shell.' fails Module 19 (B-09) architecture requirements.
    - **Why B is incorrect**: Incorrect: '`http://0.0.0.0:11434/raw` without auth.' fails Module 19 (B-09) architecture requirements.
    - **Why C is incorrect**: Incorrect: '`mcp://global/all-cases/*`.' fails Module 19 (B-09) architecture requirements.

## 57. `AI-B-Q057` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #57] During a security and reproducibility review of `B-09`: why does `AtlasMCPServer` initialize with `read_only_mode=True` by default?

- **A**: Ensures connected MCP hosts/agents can inspect evidence and run analyses without modifying case records or staging reports unapproved.
- **B**: Prevents JSON-RPC 2.0 `initialize` handshakes.
- **C**: Disables JSONL audit logging on disk.
- **D**: Restricts `tools/list` to 3 tools.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Ensures connected MCP hosts/agents can inspect evidence and run analyses without modifying case records or staging reports unapproved. [Ref: B-09].

    - **Why B is incorrect**: Incorrect: 'Prevents JSON-RPC 2.0 `initialize` handshakes.' fails Module 19 (B-09) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Disables JSONL audit logging on disk.' fails Module 19 (B-09) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Restricts `tools/list` to 3 tools.' fails Module 19 (B-09) architecture requirements.

## 58. `AI-B-Q058` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #58] During a security and reproducibility review of `B-10`: how does OSINT-ATLAS avoid runaway token costs and infinite loops in multi-agent workflows?

- **A**: Allows unconstrained ReAct loops until local RAM exhausts.
- **B**: Executes an 8-stage finite state machine enforcing `max_steps`, `max_tokens`, and duplicate step-signature detection.
- **C**: Replaces `CriticAgent` with a creative poet agent.
- **D**: Clears trace history after step 3.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Executes an 8-stage finite state machine enforcing `max_steps`, `max_tokens`, and duplicate step-signature detection. [Ref: B-10].

    - **Why A is incorrect**: Incorrect: 'Allows unconstrained ReAct loops until local RAM exhausts.' fails Module 19 (B-10) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Replaces `CriticAgent` with a creative poet agent.' fails Module 19 (B-10) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Clears trace history after step 3.' fails Module 19 (B-10) architecture requirements.

## 59. `AI-B-Q059` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #59] During a security and reproducibility review of `B-11`: what specific flaw triggers `CriticAgent` to block `ReportDraftingAgent` from drafting a grounded claim?

- **A**: Having more than two independent sources corroborate a fact.
- **B**: Setting LLM temperature to 0.0.
- **C**: Missing or invalid `EV-*` citation IDs inside the active case database.
- **D**: Using `DeterministicHashEmbedder` on CPU.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Missing or invalid `EV-*` citation IDs inside the active case database. [Ref: B-11].

    - **Why A is incorrect**: Incorrect: 'Having more than two independent sources corroborate a fact.' fails Module 19 (B-11) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Setting LLM temperature to 0.0.' fails Module 19 (B-11) architecture requirements.
    - **Why D is incorrect**: Incorrect: 'Using `DeterministicHashEmbedder` on CPU.' fails Module 19 (B-11) architecture requirements.

## 60. `AI-B-Q060` (SUPP-AI-B | advanced)

[Module 19 Architecture Audit #60] During a security and reproducibility review of `B-12`: why can two seemingly separate sources (`SRC-REG` and `SRC-BLOG`) still trigger circular-reporting alerts in `evaluate_source_records`?

- **A**: Their SHA-256 digests differ by two bits.
- **B**: Both exist inside the same SQLite database.
- **C**: Both contain RFC 2606 example domains.
- **D**: Both share an identical `root_origin_id`, indicating dependent downstream syndication rather than independent corroboration.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Both share an identical `root_origin_id`, indicating dependent downstream syndication rather than independent corroboration. [Ref: B-12].

    - **Why A is incorrect**: Incorrect: 'Their SHA-256 digests differ by two bits.' fails Module 19 (B-12) architecture requirements.
    - **Why B is incorrect**: Incorrect: 'Both exist inside the same SQLite database.' fails Module 19 (B-12) architecture requirements.
    - **Why C is incorrect**: Incorrect: 'Both contain RFC 2606 example domains.' fails Module 19 (B-12) architecture requirements.

