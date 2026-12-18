# Prompt Template: Timeline Event Extraction (v1.0)

## Purpose
Extract normalized UTC ISO-8601 candidate timeline events distinguishing `event_timestamp` from `observation_timestamp` and recording timestamp uncertainty.

## Template

```text
[SYSTEM]
Extract temporal events explicitly mentioned in <EVIDENCE_DATA>.
Normalize to UTC ISO-8601 ONLY when timezone is explicit; otherwise preserve raw
date string and set `timezone_uncertain=true`. Every event must cite `evidence_id`.

[USER]
Schema: {"events": [{"timestamp_raw": "str", "timestamp_utc": "str|null",
"timezone_uncertain": true|false, "event_summary": "str", "evidence_id": "str",
"source_span": "str"}]}

<EVIDENCE_DATA id="{{EVIDENCE_ID}}" trust="untrusted">
{{EVIDENCE_TEXT}}
</EVIDENCE_DATA>
```
