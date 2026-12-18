# Lesson C-08: AI Governance, Accountability & Incident Response Operations

**Module**: `20-ai-security-and-evaluation` | **Policies**: [methodologies/](../methodologies/ai-usage-governance-policy.md)

## 1. Operationalizing Trustworthy AI Across the Intelligence Lifecycle

Technical controls succeed only when paired with clear institutional accountability:
1. **Before Collection**: Classify case sensitivity (TLP:CLEAR/GREEN vs AMBER/RED) to decide eligible hardware profiles (`Profiles 1–4` vs cleared `Profile 5`).
2. **During Analysis**: Monitor `LocalAITraceLogger` warnings and `SecurityEvent` feeds inside the AI Workbench UI; quarantine injection-flagged evidence without corrupting original raw artifacts.
3. **Before Dissemination**: Require explicit `AnalystApprovalGate` sign-off inspecting `observed_db` vs promoted `ai_candidate_edges`, unresolved contradiction flags, and `audit_generated_claims()` verification.
4. **Incident Response**: When faulty extraction, cross-case leakage, or corpus poisoning occurs, follow the 4-step containment playbook in `ai-incident-response-and-disclosure-policy.md`.

## 2. Authoritative References

1. NIST AI 600-1 (*Generative AI Profile*), July 2024.
2. OHCHR & UC Berkeley Human Rights Center (*Berkeley Protocol*), 2022.
