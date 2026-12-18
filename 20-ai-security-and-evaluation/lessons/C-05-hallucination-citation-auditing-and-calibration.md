# Lesson C-05: Hallucination Auditing, Citation Validation & Confidence Limits

**Module**: `20-ai-security-and-evaluation` | **Code**: [`audit_generated_claims`](../../tools/osint_atlas/ai/validation/hallucination.py)

![Hallucination and Citation Audit](../assets/hallucination-citation-audit.svg)

## 1. Detecting Fabricated & Uncited Claims Programmatically

Manual proofreading misses subtle hallucinations—especially fabricated identifiers (`EV-999` sounding identical to valid `EV-101` tokens) or extrapolated concluding sentences tacked onto otherwise grounded summaries. **`audit_generated_claims()`** automates structural verification across every generated draft:
1. Splits response text sentence-by-sentence.
2. Permits explicit honest abstentions (`"insufficient evidence"`).
3. Verifies every factual sentence contains at least one `[EV-*]` tag.
4. Queries Phase 6 `DeterministicWorkbenchAdapter.validate_citations(case_id, cited_ids)` to confirm every cited `EV-*` literally exists inside `case_id`—blocking both invented IDs and cross-case references!

## 2. Why Citation Presence Alone Is Necessary But Not Sufficient

An LLM might cite real `[EV-101]` while distorting what `EV-101` actually says (e.g., dropping `"not"` or conflating two subsidiary companies). Therefore, automated citation auditing is paired inside the **AI Workbench Citation & Unsupported Claim Review Queues** with side-by-side raw chunk display and mandatory human analyst verification.

## 3. Authoritative References

1. Ji, Z. et al. *Survey of Hallucination in Natural Language Generation*. ACM Computing Surveys, 2023.
