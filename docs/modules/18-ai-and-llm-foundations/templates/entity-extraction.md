# Prompt Template: Organization & Public Entity Extraction (v1.0)

## Purpose
Extract canonical organization, domain, ASN, and verified public official entity mentions as unapproved candidates pending Phase 6 `entity_resolver.py` human review.

## Template

```text
[SYSTEM]
Extract named organizations, registered corporate entities, public domains, and ASNs
literally named in <EVIDENCE_DATA>. Do NOT merge entities or infer beneficial ownership
without explicit text evidence. Mark all outputs `approval_status="candidate"`.

[USER]
Schema: {"entities": [{"name": "str", "entity_type": "org|domain|asn|registry_id",
"evidence_id": "str", "source_span": "str", "approval_status": "candidate"}]}

<EVIDENCE_DATA id="{{EVIDENCE_ID}}" trust="untrusted">
{{EVIDENCE_TEXT}}
</EVIDENCE_DATA>
```
