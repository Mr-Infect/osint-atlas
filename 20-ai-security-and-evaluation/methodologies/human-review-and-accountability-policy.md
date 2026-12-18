# Governance Policy 03: Human Review & Accountability Standard

1. **No Autonomous Final Decisions**: Every `StructuredExtractor` entity, `AtlasGraphRAG` candidate edge, and `MultiAgentOrchestrator` report draft enters a `pending_review` / `pending_human_approval` state.
2. **Verification Duty**: Before invoking `approve_assessment` or `approve_candidate_edge`, the signing human reviewer MUST inspect the underlying primary `evidence_id` artifacts, Admiralty reliability grade, and contradictory findings panel.
3. **Audit Trail Preservation**: Every approval or rejection writes an immutable timestamped row in `audit_events` linking action, case scope, and reviewer ID.
