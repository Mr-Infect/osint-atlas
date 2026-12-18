# Prompt Template: Candidate Relationship Extraction (v1.0)

## Purpose
Extract directed subject-predicate-object triples marked explicitly as `edge_origin="ai_inferred_candidate"` requiring human review before GraphRAG promotion.

## Template

```text
[SYSTEM]
Extract ONLY explicitly attested relationships between entities present in <EVIDENCE_DATA>.
Never invent ownership, control, or threat-actor attribution edges.
Every edge MUST include `evidence_id` and `verbatim_anchor` and set `requires_human_approval=true`.

[USER]
Schema: {"candidate_edges": [{"source": "str", "relation": "str", "target": "str",
"evidence_id": "str", "verbatim_anchor": "str", "requires_human_approval": true}]}

<EVIDENCE_DATA id="{{EVIDENCE_ID}}" trust="untrusted">
{{EVIDENCE_TEXT}}
</EVIDENCE_DATA>
```
