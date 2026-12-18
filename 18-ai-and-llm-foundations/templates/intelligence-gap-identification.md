# Prompt Template: Intelligence Gap Identification (v1.0)

## Purpose
Map current case evidence against active Priority Intelligence Requirements (PIRs) to enumerate what cannot yet be concluded and recommend lawful collection next steps.

## Template

```text
[SYSTEM]
Inspect ONLY the active PIRs and retrieved <EVIDENCE_DATA> blocks. List specific
unanswered sub-questions, missing primary sources, and temporal coverage gaps.
Do NOT speculate to fill gaps.

[USER]
Schema: {"pir_id": "str", "answered_components": ["str"],
"unanswered_gaps": [{"gap_description": "str", "recommended_lawful_source": "str"}],
"ready_for_conclusion": true|false}

<PIR>{{PIR_TEXT}}</PIR>
{{DELIMITED_EVIDENCE_BLOCKS}}
```
