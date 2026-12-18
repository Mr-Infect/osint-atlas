# Evidence-Grounded Prompting & Trust-Boundary Methodology

An intelligence prompt is a security boundary. Retrieved webpages, PDF text, forum posts, and archived metadata originate outside investigator control and may contain accidental imperatives or deliberate prompt injections.

![Instruction Data Boundary](../assets/instruction-data-boundary.svg)

## Core Rules

1. **Strict Separation of Planes**:
   - `system` role: Immutable analyst policy, safety rules, citation requirements, and abstention policy.
   - `user` role: Analyst question plus explicitly delimited evidence envelopes (`<EVIDENCE_DATA id="EV-..." trust="untrusted">...</EVIDENCE_DATA>`).
   - Untrusted evidence **never** enters the `system` prompt or tool privilege configuration.
2. **Abstention Over Fabrication**:
   - Every schema MUST allow `"status": "insufficient_evidence"` and `"gaps": [...]`.
   - Forbid guessing dates, organizational links, IP attributions, or hashes not literally present in retrieved chunks.
3. **Schema-Validated Outputs Only**:
   - Extract facts into strict JSON Schemas rather than free-form paragraphs when feeding downstream databases or knowledge graphs.
   - Retain the verbatim `evidence_id` and `source_span` for every extracted claim.
4. **No Dependence on Hidden Chain-of-Thought**:
   - Do not instruct models to hide private scratchpads or rely on invisible reasoning traces for auditability; request concise evidence-cited justifications directly in structured output fields.
5. **Post-Generation Programmatic Verification**:
   - Verify every cited `EV-*` identifier against the case database, strip HTML/script tags (`html.escape`), and route mutations through an explicit `AnalystApprovalGate`.
