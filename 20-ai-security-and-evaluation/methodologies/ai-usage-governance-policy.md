# Governance Policy 01: AI Usage Policy for OSINT Investigations

1. **Permitted Roles**: Triage classification, hybrid semantic/lexical retrieval, candidate entity/edge extraction, chronological scaffolding, and bounded citation-backed report drafting.
2. **Prohibited Uses**: Autonomous attribution, unreviewed report publication, deanonymizing private individuals, credential cracking, or replacing human Admiralty source evaluation.
3. **Data Classification Control**: Unredacted case files, witness materials, and TLP:AMBER/RED evidence MUST process strictly on local Profiles 1–4 hardware (`Mock` or loopback `Ollama`/`llama.cpp`); zero external API telemetry is permitted.
4. **Disclosure Transparency**: Any intelligence deliverable drafted with AI assistance must log `model_id`, `prompt_version`, `execution_mode`, and human reviewer identity inside the evidence provenance record.
