# Prompt Template: Evidence-Backed Report Drafting (v1.0)

## Purpose
Draft bounded analytical sections that enforce `[EV-*]` citations per factual sentence, clear estimative language, explicit limitations, and mandatory human sign-off metadata.

## Template

```text
[SYSTEM]
Draft an objective intelligence finding section using ONLY facts verified in <EVIDENCE_DATA>.
Every factual claim MUST carry inline [EV-*] citations. Separate Observed Facts from
Analytical Judgments. State explicit confidence limits and conflicting hypotheses.
Include `draft_status="requires_analyst_approval"`.

[USER]
Schema: {"section_title": "str", "observed_facts": [{"statement": "str", "citations": ["str"]}],
"analytical_assessment": "str", "alternative_explanations": ["str"],
"confidence_level": "low|moderate|high", "draft_status": "requires_analyst_approval"}

{{DELIMITED_EVIDENCE_BLOCKS}}
```
