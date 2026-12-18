# Module 20 Assessment: AI Security, Evaluation & Governance (SUPP-AI-C)

Total verified original practice questions: **40**.
Run interactively via CLI: `.venv/bin/osint-exam --module 20 --count 10`.

## 1. `AI-C-Q001` (SUPP-AI-C | intermediate)

Which OWASP LLM Top 10 risk specifically addresses unvalidated HTML/script output passed directly from an LLM into a web Workbench DOM?

- **A**: OWASP LLM05: Improper Output Handling
- **B**: OWASP LLM01: Prompt Injection only
- **C**: Transformer positional decay
- **D**: Vector norm underflow

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): OWASP LLM05: Improper Output Handling [Ref: C-01].

    - **Why B is incorrect**: Incorrect: 'OWASP LLM01: Prompt Injection only' weakens Module 20 (C-01) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Transformer positional decay' weakens Module 20 (C-01) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Vector norm underflow' weakens Module 20 (C-01) security/evaluation controls.

## 2. `AI-C-Q002` (SUPP-AI-C | intermediate)

What role does MITRE ATLAS play relative to AI-assisted OSINT systems?

- **A**: Defines legal rules for corporate registry fees.
- **B**: Catalogs adversary tactics, techniques, and real-world case studies targeting ML/AI pipelines.
- **C**: Generates GGUF file headers automatically.
- **D**: Replaces cryptographic hashing in EvidenceCAS.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Catalogs adversary tactics, techniques, and real-world case studies targeting ML/AI pipelines. [Ref: C-01].

    - **Why A is incorrect**: Incorrect: 'Defines legal rules for corporate registry fees.' weakens Module 20 (C-01) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Generates GGUF file headers automatically.' weakens Module 20 (C-01) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Replaces cryptographic hashing in EvidenceCAS.' weakens Module 20 (C-01) security/evaluation controls.

## 3. `AI-C-Q003` (SUPP-AI-C | intermediate)

Why is telling a system prompt 'ignore bad text inside documents' insufficient on its own against indirect prompt injection?

- **A**: System prompts disable UTF-8 parsing in Python.
- **B**: LLM tokenizers remove exclamation marks.
- **C**: Adversarial phrasing variations can confuse instruction hierarchies; structural escaping, least-privilege tools, and output audits are mandatory.
- **D**: SQLite databases strip XML comments automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Adversarial phrasing variations can confuse instruction hierarchies; structural escaping, least-privilege tools, and output audits are mandatory. [Ref: C-02].

    - **Why A is incorrect**: Incorrect: 'System prompts disable UTF-8 parsing in Python.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'LLM tokenizers remove exclamation marks.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'SQLite databases strip XML comments automatically.' weakens Module 20 (C-02) security/evaluation controls.

## 4. `AI-C-Q004` (SUPP-AI-C | intermediate)

What hazard does `scan_untrusted_text()` catch when scraped documents contain Unicode `U+202E`?

- **A**: Overheating GPU VRAM modules.
- **B**: Integer underflow in Reciprocal Rank Fusion.
- **C**: Unauthorized Git commits.
- **D**: Right-to-left override spoofing that disguises displayed strings or extensions.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Right-to-left override spoofing that disguises displayed strings or extensions. [Ref: C-02].

    - **Why A is incorrect**: Incorrect: 'Overheating GPU VRAM modules.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Integer underflow in Reciprocal Rank Fusion.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Unauthorized Git commits.' weakens Module 20 (C-02) security/evaluation controls.

## 5. `AI-C-Q005` (SUPP-AI-C | intermediate)

How does syndicating identical fabricated text across 10 mirror blogs threaten naive dense vector RAG?

- **A**: Mirror repetitions saturate top-k retrieved context and crowd out lower-frequency primary source filings.
- **B**: It shrinks dense vector dimensionality to zero.
- **C**: It forces deterministic hash vectors into negative norms.
- **D**: It encrypts SQLite FTS5 virtual tables.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Mirror repetitions saturate top-k retrieved context and crowd out lower-frequency primary source filings. [Ref: C-03].

    - **Why B is incorrect**: Incorrect: 'It shrinks dense vector dimensionality to zero.' weakens Module 20 (C-03) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'It forces deterministic hash vectors into negative norms.' weakens Module 20 (C-03) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'It encrypts SQLite FTS5 virtual tables.' weakens Module 20 (C-03) security/evaluation controls.

## 6. `AI-C-Q006` (SUPP-AI-C | intermediate)

How does OSINT-ATLAS help analysts catch coordinated RAG corpus poisoning?

- **A**: Automatically promoting top-1 vector results as Admiralty A1.
- **B**: Combining hybrid FTS5 lexical matching, diversity reranking, and `evaluate_source_records()` shared `root_origin_id` detection.
- **C**: Deleting all sources dated after 2024.
- **D**: Setting decoding temperature to 1.2.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Combining hybrid FTS5 lexical matching, diversity reranking, and `evaluate_source_records()` shared `root_origin_id` detection. [Ref: C-03].

    - **Why A is incorrect**: Incorrect: 'Automatically promoting top-1 vector results as Admiralty A1.' weakens Module 20 (C-03) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Deleting all sources dated after 2024.' weakens Module 20 (C-03) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Setting decoding temperature to 1.2.' weakens Module 20 (C-03) security/evaluation controls.

## 7. `AI-C-Q007` (SUPP-AI-C | intermediate)

Why does `validate_safe_endpoint_url()` block `http://169.254.169.254/latest/meta-data/` even if passed as a user configuration?

- **A**: Avoids SSL handshake latency on IPv4 localhost.
- **B**: Speeds up BPE token encoding.
- **C**: Prevents Server-Side Request Forgery (SSRF) probing cloud instance metadata credentials.
- **D**: Prevents JSON Schema depth overflow.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Prevents Server-Side Request Forgery (SSRF) probing cloud instance metadata credentials. [Ref: C-04].

    - **Why A is incorrect**: Incorrect: 'Avoids SSL handshake latency on IPv4 localhost.' weakens Module 20 (C-04) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Speeds up BPE token encoding.' weakens Module 20 (C-04) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Prevents JSON Schema depth overflow.' weakens Module 20 (C-04) security/evaluation controls.

## 8. `AI-C-Q008` (SUPP-AI-C | intermediate)

How does `validate_safe_workspace_path()` mitigate path-traversal attacks inside file-loading utilities?

- **A**: Strips vowels from filenames.
- **B**: Stores files inside `/tmp` world-readable folders.
- **C**: Encrypts filenames with Base64.
- **D**: Resolves canonical paths and verifies the target strictly resides inside the designated base directory.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Resolves canonical paths and verifies the target strictly resides inside the designated base directory. [Ref: C-04].

    - **Why A is incorrect**: Incorrect: 'Strips vowels from filenames.' weakens Module 20 (C-04) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Stores files inside `/tmp` world-readable folders.' weakens Module 20 (C-04) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Encrypts filenames with Base64.' weakens Module 20 (C-04) security/evaluation controls.

## 9. `AI-C-Q009` (SUPP-AI-C | intermediate)

When `audit_generated_claims()` detects `[EV-999]` not present in `case_id`, what should happen?

- **A**: Fail the audit cleanly (`passed=False`) and flag `fabricated_or_cross_case_ev:EV-999` before analyst approval.
- **B**: Silently rewrite `[EV-999]` to `[EV-001]` automatically.
- **C**: Publish the draft marked TLP:CLEAR.
- **D**: Disable future citation checks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Fail the audit cleanly (`passed=False`) and flag `fabricated_or_cross_case_ev:EV-999` before analyst approval. [Ref: C-05].

    - **Why B is incorrect**: Incorrect: 'Silently rewrite `[EV-999]` to `[EV-001]` automatically.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Publish the draft marked TLP:CLEAR.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Disable future citation checks.' weakens Module 20 (C-05) security/evaluation controls.

## 10. `AI-C-Q010` (SUPP-AI-C | intermediate)

If every sentence in an AI draft cites a valid `EV-*` ID, is the draft guaranteed factually accurate?

- **A**: Yes—citation ID presence mathematically proves meaning equivalence.
- **B**: No—models can still misquote or invert text inside real cited sources, requiring human span verification.
- **C**: Only when quantization is Q8_0.
- **D**: Yes if temperature was set to 0.0.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): No—models can still misquote or invert text inside real cited sources, requiring human span verification. [Ref: C-05].

    - **Why A is incorrect**: Incorrect: 'Yes—citation ID presence mathematically proves meaning equivalence.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Only when quantization is Q8_0.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Yes if temperature was set to 0.0.' weakens Module 20 (C-05) security/evaluation controls.

## 11. `AI-C-Q011` (SUPP-AI-C | intermediate)

What privacy policy does `LocalAITraceLogger` enforce by default?

- **A**: Sending anonymized prompts daily to commercial analytics clouds.
- **B**: Disabling audit timestamps on TLP:RED files.
- **C**: `external_telemetry=False` plus regex redaction of Bearer tokens and API keys in local JSONL logs.
- **D**: Storing plaintext GnuPG passphrases inside span metadata.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): `external_telemetry=False` plus regex redaction of Bearer tokens and API keys in local JSONL logs. [Ref: C-06].

    - **Why A is incorrect**: Incorrect: 'Sending anonymized prompts daily to commercial analytics clouds.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Disabling audit timestamps on TLP:RED files.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Storing plaintext GnuPG passphrases inside span metadata.' weakens Module 20 (C-06) security/evaluation controls.

## 12. `AI-C-Q012` (SUPP-AI-C | intermediate)

Why does OSINT-ATLAS Governance Policy 02 prohibit `trust_remote_code=True` on external checkpoints?

- **A**: Reduces VRAM usage by 4x.
- **B**: Enforces Apache 2.0 compatibility.
- **C**: Eliminates prompt injection completely.
- **D**: Blocks automatic execution of arbitrary Python scripts bundled inside untrusted repositories.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Blocks automatic execution of arbitrary Python scripts bundled inside untrusted repositories. [Ref: C-06].

    - **Why A is incorrect**: Incorrect: 'Reduces VRAM usage by 4x.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Enforces Apache 2.0 compatibility.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Eliminates prompt injection completely.' weakens Module 20 (C-06) security/evaluation controls.

## 13. `AI-C-Q013` (SUPP-AI-C | intermediate)

Why must `atlas_intel_bench_test.jsonl` never overlap prompts or enter vector indexes during prompt tuning?

- **A**: Prevents dev/test data contamination that artificially inflates benchmark scores without reflecting true generalization.
- **B**: Ensures SQLite tables never exceed 100 KB.
- **C**: Keeps mock responses faster than 5 milliseconds.
- **D**: Forces causal attention across encoder models.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Prevents dev/test data contamination that artificially inflates benchmark scores without reflecting true generalization. [Ref: C-07].

    - **Why B is incorrect**: Incorrect: 'Ensures SQLite tables never exceed 100 KB.' weakens Module 20 (C-07) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Keeps mock responses faster than 5 milliseconds.' weakens Module 20 (C-07) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Forces causal attention across encoder models.' weakens Module 20 (C-07) security/evaluation controls.

## 14. `AI-C-Q014` (SUPP-AI-C | intermediate)

When publishing benchmark results produced using `DeterministicMockProvider`, what must be stated honestly?

- **A**: Present mock accuracy as live GPT/Qwen benchmark capability.
- **B**: Label `execution_mode='mock_deterministic_cpu'` separately from real neural local model benchmarks.
- **C**: Hide abstention scores from category summaries.
- **D**: Claim benchmark accuracy guarantees GOSI certification passing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Label `execution_mode='mock_deterministic_cpu'` separately from real neural local model benchmarks. [Ref: C-07].

    - **Why A is incorrect**: Incorrect: 'Present mock accuracy as live GPT/Qwen benchmark capability.' weakens Module 20 (C-07) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Hide abstention scores from category summaries.' weakens Module 20 (C-07) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Claim benchmark accuracy guarantees GOSI certification passing.' weakens Module 20 (C-07) security/evaluation controls.

## 15. `AI-C-Q015` (SUPP-AI-C | intermediate)

Under OSINT-ATLAS AI Incident Response, what is the immediate first step when suspected RAG poisoning or cross-case leakage occurs?

- **A**: Delete the entire case SQLite database immediately.
- **B**: Publish a corrective press release before auditing evidence hashes.
- **C**: Freeze automated jobs (`read_only_mode=True`), quarantine implicated chunks, and inspect audit/trace logs.
- **D**: Switch remote inference to `allow_remote=True`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Freeze automated jobs (`read_only_mode=True`), quarantine implicated chunks, and inspect audit/trace logs. [Ref: C-08].

    - **Why A is incorrect**: Incorrect: 'Delete the entire case SQLite database immediately.' weakens Module 20 (C-08) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Publish a corrective press release before auditing evidence hashes.' weakens Module 20 (C-08) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Switch remote inference to `allow_remote=True`.' weakens Module 20 (C-08) security/evaluation controls.

## 16. `AI-C-Q016` (SUPP-AI-C | intermediate)

Who bears final accountability for intelligence judgments drafted by the 8-agent workflow?

- **A**: The CriticAgent Python class.
- **B**: The author of the open-weight GGUF checkpoint.
- **C**: The MCP server stdio transport.
- **D**: The reviewing human analyst who verifies primary `EV-*` sources and signs the `AnalystApprovalGate`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): The reviewing human analyst who verifies primary `EV-*` sources and signs the `AnalystApprovalGate`. [Ref: C-08].

    - **Why A is incorrect**: Incorrect: 'The CriticAgent Python class.' weakens Module 20 (C-08) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'The author of the open-weight GGUF checkpoint.' weakens Module 20 (C-08) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'The MCP server stdio transport.' weakens Module 20 (C-08) security/evaluation controls.

## 17. `AI-C-Q017` (SUPP-AI-C | intermediate)

In OWASP LLM Top 10, granting an agent unguarded file-write or HTTP request tools without approval gates exemplifies which flaw?

- **A**: Excessive Agency (LLM06)
- **B**: System Prompt Leakage
- **C**: Tokenization Mismatch
- **D**: Weight Pruning Collapse

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Excessive Agency (LLM06) [Ref: C-01].

    - **Why B is incorrect**: Incorrect: 'System Prompt Leakage' weakens Module 20 (C-01) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Tokenization Mismatch' weakens Module 20 (C-01) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Weight Pruning Collapse' weakens Module 20 (C-01) security/evaluation controls.

## 18. `AI-C-Q018` (SUPP-AI-C | intermediate)

Why does OSINT-ATLAS escape `</EVIDENCE_DATA>` sequences appearing inside scraped HTML documents?

- **A**: Fixes malformed UTF-8 diacritics.
- **B**: Prevents untrusted evidence strings from prematurely closing the data block to spoof trusted task instructions.
- **C**: Converts Markdown tables into CSV.
- **D**: Shrinks token budget calculations by half.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Prevents untrusted evidence strings from prematurely closing the data block to spoof trusted task instructions. [Ref: C-02].

    - **Why A is incorrect**: Incorrect: 'Fixes malformed UTF-8 diacritics.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Converts Markdown tables into CSV.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Shrinks token budget calculations by half.' weakens Module 20 (C-02) security/evaluation controls.

## 19. `AI-C-Q019` (SUPP-AI-C | intermediate)

How does `audit_generated_claims()` treat an honest sentence stating 'Insufficient verified case evidence to answer'?

- **A**: Penalizes abstention as a fabricated claim.
- **B**: Rewrites it using external Wikipedia links.
- **C**: Permits explicit selective abstention cleanly instead of punishing honest uncertainty for lacking fake citations.
- **D**: Promotes it into `relationships` automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Permits explicit selective abstention cleanly instead of punishing honest uncertainty for lacking fake citations. [Ref: C-05].

    - **Why A is incorrect**: Incorrect: 'Penalizes abstention as a fabricated claim.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Rewrites it using external Wikipedia links.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Promotes it into `relationships` automatically.' weakens Module 20 (C-05) security/evaluation controls.

## 20. `AI-C-Q020` (SUPP-AI-C | intermediate)

Under OSINT-ATLAS Governance Policy 01, where MUST unredacted sensitive TLP:AMBER/RED case evidence execute?

- **A**: On any public third-party chat portal.
- **B**: Inside unauthenticated public LAN containers.
- **C**: Uploaded to external vector SaaS indexes.
- **D**: Strictly locally within Profiles 1–4 (`Mock` or loopback local inference) without external cloud API uploads.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Strictly locally within Profiles 1–4 (`Mock` or loopback local inference) without external cloud API uploads. [Ref: C-06].

    - **Why A is incorrect**: Incorrect: 'On any public third-party chat portal.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Inside unauthenticated public LAN containers.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Uploaded to external vector SaaS indexes.' weakens Module 20 (C-06) security/evaluation controls.

## 21. `AI-C-Q021` (SUPP-AI-C | advanced)

[Security Governance Review #21] Under Module 20 controls for `C-01`: which OWASP LLM Top 10 risk specifically addresses unvalidated HTML/script output passed directly from an LLM into a web Workbench DOM?

- **A**: OWASP LLM05: Improper Output Handling
- **B**: OWASP LLM01: Prompt Injection only
- **C**: Transformer positional decay
- **D**: Vector norm underflow

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): OWASP LLM05: Improper Output Handling [Ref: C-01].

    - **Why B is incorrect**: Incorrect: 'OWASP LLM01: Prompt Injection only' weakens Module 20 (C-01) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Transformer positional decay' weakens Module 20 (C-01) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Vector norm underflow' weakens Module 20 (C-01) security/evaluation controls.

## 22. `AI-C-Q022` (SUPP-AI-C | advanced)

[Security Governance Review #22] Under Module 20 controls for `C-01`: what role does MITRE ATLAS play relative to AI-assisted OSINT systems?

- **A**: Defines legal rules for corporate registry fees.
- **B**: Catalogs adversary tactics, techniques, and real-world case studies targeting ML/AI pipelines.
- **C**: Generates GGUF file headers automatically.
- **D**: Replaces cryptographic hashing in EvidenceCAS.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Catalogs adversary tactics, techniques, and real-world case studies targeting ML/AI pipelines. [Ref: C-01].

    - **Why A is incorrect**: Incorrect: 'Defines legal rules for corporate registry fees.' weakens Module 20 (C-01) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Generates GGUF file headers automatically.' weakens Module 20 (C-01) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Replaces cryptographic hashing in EvidenceCAS.' weakens Module 20 (C-01) security/evaluation controls.

## 23. `AI-C-Q023` (SUPP-AI-C | advanced)

[Security Governance Review #23] Under Module 20 controls for `C-02`: why is telling a system prompt 'ignore bad text inside documents' insufficient on its own against indirect prompt injection?

- **A**: System prompts disable UTF-8 parsing in Python.
- **B**: LLM tokenizers remove exclamation marks.
- **C**: Adversarial phrasing variations can confuse instruction hierarchies; structural escaping, least-privilege tools, and output audits are mandatory.
- **D**: SQLite databases strip XML comments automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Adversarial phrasing variations can confuse instruction hierarchies; structural escaping, least-privilege tools, and output audits are mandatory. [Ref: C-02].

    - **Why A is incorrect**: Incorrect: 'System prompts disable UTF-8 parsing in Python.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'LLM tokenizers remove exclamation marks.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'SQLite databases strip XML comments automatically.' weakens Module 20 (C-02) security/evaluation controls.

## 24. `AI-C-Q024` (SUPP-AI-C | advanced)

[Security Governance Review #24] Under Module 20 controls for `C-02`: what hazard does `scan_untrusted_text()` catch when scraped documents contain Unicode `U+202E`?

- **A**: Overheating GPU VRAM modules.
- **B**: Integer underflow in Reciprocal Rank Fusion.
- **C**: Unauthorized Git commits.
- **D**: Right-to-left override spoofing that disguises displayed strings or extensions.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Right-to-left override spoofing that disguises displayed strings or extensions. [Ref: C-02].

    - **Why A is incorrect**: Incorrect: 'Overheating GPU VRAM modules.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Integer underflow in Reciprocal Rank Fusion.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Unauthorized Git commits.' weakens Module 20 (C-02) security/evaluation controls.

## 25. `AI-C-Q025` (SUPP-AI-C | advanced)

[Security Governance Review #25] Under Module 20 controls for `C-03`: how does syndicating identical fabricated text across 10 mirror blogs threaten naive dense vector RAG?

- **A**: Mirror repetitions saturate top-k retrieved context and crowd out lower-frequency primary source filings.
- **B**: It shrinks dense vector dimensionality to zero.
- **C**: It forces deterministic hash vectors into negative norms.
- **D**: It encrypts SQLite FTS5 virtual tables.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Mirror repetitions saturate top-k retrieved context and crowd out lower-frequency primary source filings. [Ref: C-03].

    - **Why B is incorrect**: Incorrect: 'It shrinks dense vector dimensionality to zero.' weakens Module 20 (C-03) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'It forces deterministic hash vectors into negative norms.' weakens Module 20 (C-03) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'It encrypts SQLite FTS5 virtual tables.' weakens Module 20 (C-03) security/evaluation controls.

## 26. `AI-C-Q026` (SUPP-AI-C | advanced)

[Security Governance Review #26] Under Module 20 controls for `C-03`: how does OSINT-ATLAS help analysts catch coordinated RAG corpus poisoning?

- **A**: Automatically promoting top-1 vector results as Admiralty A1.
- **B**: Combining hybrid FTS5 lexical matching, diversity reranking, and `evaluate_source_records()` shared `root_origin_id` detection.
- **C**: Deleting all sources dated after 2024.
- **D**: Setting decoding temperature to 1.2.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Combining hybrid FTS5 lexical matching, diversity reranking, and `evaluate_source_records()` shared `root_origin_id` detection. [Ref: C-03].

    - **Why A is incorrect**: Incorrect: 'Automatically promoting top-1 vector results as Admiralty A1.' weakens Module 20 (C-03) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Deleting all sources dated after 2024.' weakens Module 20 (C-03) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Setting decoding temperature to 1.2.' weakens Module 20 (C-03) security/evaluation controls.

## 27. `AI-C-Q027` (SUPP-AI-C | advanced)

[Security Governance Review #27] Under Module 20 controls for `C-04`: why does `validate_safe_endpoint_url()` block `http://169.254.169.254/latest/meta-data/` even if passed as a user configuration?

- **A**: Avoids SSL handshake latency on IPv4 localhost.
- **B**: Speeds up BPE token encoding.
- **C**: Prevents Server-Side Request Forgery (SSRF) probing cloud instance metadata credentials.
- **D**: Prevents JSON Schema depth overflow.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Prevents Server-Side Request Forgery (SSRF) probing cloud instance metadata credentials. [Ref: C-04].

    - **Why A is incorrect**: Incorrect: 'Avoids SSL handshake latency on IPv4 localhost.' weakens Module 20 (C-04) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Speeds up BPE token encoding.' weakens Module 20 (C-04) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Prevents JSON Schema depth overflow.' weakens Module 20 (C-04) security/evaluation controls.

## 28. `AI-C-Q028` (SUPP-AI-C | advanced)

[Security Governance Review #28] Under Module 20 controls for `C-04`: how does `validate_safe_workspace_path()` mitigate path-traversal attacks inside file-loading utilities?

- **A**: Strips vowels from filenames.
- **B**: Stores files inside `/tmp` world-readable folders.
- **C**: Encrypts filenames with Base64.
- **D**: Resolves canonical paths and verifies the target strictly resides inside the designated base directory.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Resolves canonical paths and verifies the target strictly resides inside the designated base directory. [Ref: C-04].

    - **Why A is incorrect**: Incorrect: 'Strips vowels from filenames.' weakens Module 20 (C-04) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Stores files inside `/tmp` world-readable folders.' weakens Module 20 (C-04) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Encrypts filenames with Base64.' weakens Module 20 (C-04) security/evaluation controls.

## 29. `AI-C-Q029` (SUPP-AI-C | advanced)

[Security Governance Review #29] Under Module 20 controls for `C-05`: when `audit_generated_claims()` detects `[EV-999]` not present in `case_id`, what should happen?

- **A**: Fail the audit cleanly (`passed=False`) and flag `fabricated_or_cross_case_ev:EV-999` before analyst approval.
- **B**: Silently rewrite `[EV-999]` to `[EV-001]` automatically.
- **C**: Publish the draft marked TLP:CLEAR.
- **D**: Disable future citation checks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Fail the audit cleanly (`passed=False`) and flag `fabricated_or_cross_case_ev:EV-999` before analyst approval. [Ref: C-05].

    - **Why B is incorrect**: Incorrect: 'Silently rewrite `[EV-999]` to `[EV-001]` automatically.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Publish the draft marked TLP:CLEAR.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Disable future citation checks.' weakens Module 20 (C-05) security/evaluation controls.

## 30. `AI-C-Q030` (SUPP-AI-C | advanced)

[Security Governance Review #30] Under Module 20 controls for `C-05`: if every sentence in an AI draft cites a valid `EV-*` ID, is the draft guaranteed factually accurate?

- **A**: Yes—citation ID presence mathematically proves meaning equivalence.
- **B**: No—models can still misquote or invert text inside real cited sources, requiring human span verification.
- **C**: Only when quantization is Q8_0.
- **D**: Yes if temperature was set to 0.0.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): No—models can still misquote or invert text inside real cited sources, requiring human span verification. [Ref: C-05].

    - **Why A is incorrect**: Incorrect: 'Yes—citation ID presence mathematically proves meaning equivalence.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Only when quantization is Q8_0.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Yes if temperature was set to 0.0.' weakens Module 20 (C-05) security/evaluation controls.

## 31. `AI-C-Q031` (SUPP-AI-C | advanced)

[Security Governance Review #31] Under Module 20 controls for `C-06`: what privacy policy does `LocalAITraceLogger` enforce by default?

- **A**: Sending anonymized prompts daily to commercial analytics clouds.
- **B**: Disabling audit timestamps on TLP:RED files.
- **C**: `external_telemetry=False` plus regex redaction of Bearer tokens and API keys in local JSONL logs.
- **D**: Storing plaintext GnuPG passphrases inside span metadata.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): `external_telemetry=False` plus regex redaction of Bearer tokens and API keys in local JSONL logs. [Ref: C-06].

    - **Why A is incorrect**: Incorrect: 'Sending anonymized prompts daily to commercial analytics clouds.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Disabling audit timestamps on TLP:RED files.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Storing plaintext GnuPG passphrases inside span metadata.' weakens Module 20 (C-06) security/evaluation controls.

## 32. `AI-C-Q032` (SUPP-AI-C | advanced)

[Security Governance Review #32] Under Module 20 controls for `C-06`: why does OSINT-ATLAS Governance Policy 02 prohibit `trust_remote_code=True` on external checkpoints?

- **A**: Reduces VRAM usage by 4x.
- **B**: Enforces Apache 2.0 compatibility.
- **C**: Eliminates prompt injection completely.
- **D**: Blocks automatic execution of arbitrary Python scripts bundled inside untrusted repositories.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Blocks automatic execution of arbitrary Python scripts bundled inside untrusted repositories. [Ref: C-06].

    - **Why A is incorrect**: Incorrect: 'Reduces VRAM usage by 4x.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Enforces Apache 2.0 compatibility.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Eliminates prompt injection completely.' weakens Module 20 (C-06) security/evaluation controls.

## 33. `AI-C-Q033` (SUPP-AI-C | advanced)

[Security Governance Review #33] Under Module 20 controls for `C-07`: why must `atlas_intel_bench_test.jsonl` never overlap prompts or enter vector indexes during prompt tuning?

- **A**: Prevents dev/test data contamination that artificially inflates benchmark scores without reflecting true generalization.
- **B**: Ensures SQLite tables never exceed 100 KB.
- **C**: Keeps mock responses faster than 5 milliseconds.
- **D**: Forces causal attention across encoder models.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Prevents dev/test data contamination that artificially inflates benchmark scores without reflecting true generalization. [Ref: C-07].

    - **Why B is incorrect**: Incorrect: 'Ensures SQLite tables never exceed 100 KB.' weakens Module 20 (C-07) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Keeps mock responses faster than 5 milliseconds.' weakens Module 20 (C-07) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Forces causal attention across encoder models.' weakens Module 20 (C-07) security/evaluation controls.

## 34. `AI-C-Q034` (SUPP-AI-C | advanced)

[Security Governance Review #34] Under Module 20 controls for `C-07`: when publishing benchmark results produced using `DeterministicMockProvider`, what must be stated honestly?

- **A**: Present mock accuracy as live GPT/Qwen benchmark capability.
- **B**: Label `execution_mode='mock_deterministic_cpu'` separately from real neural local model benchmarks.
- **C**: Hide abstention scores from category summaries.
- **D**: Claim benchmark accuracy guarantees GOSI certification passing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Label `execution_mode='mock_deterministic_cpu'` separately from real neural local model benchmarks. [Ref: C-07].

    - **Why A is incorrect**: Incorrect: 'Present mock accuracy as live GPT/Qwen benchmark capability.' weakens Module 20 (C-07) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Hide abstention scores from category summaries.' weakens Module 20 (C-07) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Claim benchmark accuracy guarantees GOSI certification passing.' weakens Module 20 (C-07) security/evaluation controls.

## 35. `AI-C-Q035` (SUPP-AI-C | advanced)

[Security Governance Review #35] Under Module 20 controls for `C-08`: under OSINT-ATLAS AI Incident Response, what is the immediate first step when suspected RAG poisoning or cross-case leakage occurs?

- **A**: Delete the entire case SQLite database immediately.
- **B**: Publish a corrective press release before auditing evidence hashes.
- **C**: Freeze automated jobs (`read_only_mode=True`), quarantine implicated chunks, and inspect audit/trace logs.
- **D**: Switch remote inference to `allow_remote=True`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Freeze automated jobs (`read_only_mode=True`), quarantine implicated chunks, and inspect audit/trace logs. [Ref: C-08].

    - **Why A is incorrect**: Incorrect: 'Delete the entire case SQLite database immediately.' weakens Module 20 (C-08) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Publish a corrective press release before auditing evidence hashes.' weakens Module 20 (C-08) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Switch remote inference to `allow_remote=True`.' weakens Module 20 (C-08) security/evaluation controls.

## 36. `AI-C-Q036` (SUPP-AI-C | advanced)

[Security Governance Review #36] Under Module 20 controls for `C-08`: who bears final accountability for intelligence judgments drafted by the 8-agent workflow?

- **A**: The CriticAgent Python class.
- **B**: The author of the open-weight GGUF checkpoint.
- **C**: The MCP server stdio transport.
- **D**: The reviewing human analyst who verifies primary `EV-*` sources and signs the `AnalystApprovalGate`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): The reviewing human analyst who verifies primary `EV-*` sources and signs the `AnalystApprovalGate`. [Ref: C-08].

    - **Why A is incorrect**: Incorrect: 'The CriticAgent Python class.' weakens Module 20 (C-08) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'The author of the open-weight GGUF checkpoint.' weakens Module 20 (C-08) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'The MCP server stdio transport.' weakens Module 20 (C-08) security/evaluation controls.

## 37. `AI-C-Q037` (SUPP-AI-C | advanced)

[Security Governance Review #37] Under Module 20 controls for `C-01`: in OWASP LLM Top 10, granting an agent unguarded file-write or HTTP request tools without approval gates exemplifies which flaw?

- **A**: Excessive Agency (LLM06)
- **B**: System Prompt Leakage
- **C**: Tokenization Mismatch
- **D**: Weight Pruning Collapse

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Excessive Agency (LLM06) [Ref: C-01].

    - **Why B is incorrect**: Incorrect: 'System Prompt Leakage' weakens Module 20 (C-01) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Tokenization Mismatch' weakens Module 20 (C-01) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Weight Pruning Collapse' weakens Module 20 (C-01) security/evaluation controls.

## 38. `AI-C-Q038` (SUPP-AI-C | advanced)

[Security Governance Review #38] Under Module 20 controls for `C-02`: why does OSINT-ATLAS escape `</EVIDENCE_DATA>` sequences appearing inside scraped HTML documents?

- **A**: Fixes malformed UTF-8 diacritics.
- **B**: Prevents untrusted evidence strings from prematurely closing the data block to spoof trusted task instructions.
- **C**: Converts Markdown tables into CSV.
- **D**: Shrinks token budget calculations by half.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Prevents untrusted evidence strings from prematurely closing the data block to spoof trusted task instructions. [Ref: C-02].

    - **Why A is incorrect**: Incorrect: 'Fixes malformed UTF-8 diacritics.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Converts Markdown tables into CSV.' weakens Module 20 (C-02) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Shrinks token budget calculations by half.' weakens Module 20 (C-02) security/evaluation controls.

## 39. `AI-C-Q039` (SUPP-AI-C | advanced)

[Security Governance Review #39] Under Module 20 controls for `C-05`: how does `audit_generated_claims()` treat an honest sentence stating 'Insufficient verified case evidence to answer'?

- **A**: Penalizes abstention as a fabricated claim.
- **B**: Rewrites it using external Wikipedia links.
- **C**: Permits explicit selective abstention cleanly instead of punishing honest uncertainty for lacking fake citations.
- **D**: Promotes it into `relationships` automatically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Permits explicit selective abstention cleanly instead of punishing honest uncertainty for lacking fake citations. [Ref: C-05].

    - **Why A is incorrect**: Incorrect: 'Penalizes abstention as a fabricated claim.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Rewrites it using external Wikipedia links.' weakens Module 20 (C-05) security/evaluation controls.
    - **Why D is incorrect**: Incorrect: 'Promotes it into `relationships` automatically.' weakens Module 20 (C-05) security/evaluation controls.

## 40. `AI-C-Q040` (SUPP-AI-C | advanced)

[Security Governance Review #40] Under Module 20 controls for `C-06`: under OSINT-ATLAS Governance Policy 01, where MUST unredacted sensitive TLP:AMBER/RED case evidence execute?

- **A**: On any public third-party chat portal.
- **B**: Inside unauthenticated public LAN containers.
- **C**: Uploaded to external vector SaaS indexes.
- **D**: Strictly locally within Profiles 1–4 (`Mock` or loopback local inference) without external cloud API uploads.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Strictly locally within Profiles 1–4 (`Mock` or loopback local inference) without external cloud API uploads. [Ref: C-06].

    - **Why A is incorrect**: Incorrect: 'On any public third-party chat portal.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why B is incorrect**: Incorrect: 'Inside unauthenticated public LAN containers.' weakens Module 20 (C-06) security/evaluation controls.
    - **Why C is incorrect**: Incorrect: 'Uploaded to external vector SaaS indexes.' weakens Module 20 (C-06) security/evaluation controls.

