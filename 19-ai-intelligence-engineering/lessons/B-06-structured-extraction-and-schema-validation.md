# Lesson B-06: Structured Extraction and Schema Validation

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`StructuredExtractor`](../../tools/osint_atlas/ai/extraction/extractor.py)

## 1. Transforming Unstructured OSINT Prose into Typed Records

Free-form bullet lists produced by chat models cannot safely feed relational databases, STIX bundles, or corporate ownership graphs. **`StructuredExtractor`** enforces a strict `jsonschema` contract (`EXTRACTION_SCHEMA`) producing deterministic JSON dictionaries containing:
- `evidence_id`: Exact `EV-*` source reference.
- `model_id` & `prompt_version`: Exact software/model lineage (`extract@1.0.0`).
- `entities`: Named organizations tagged `approval_status="candidate"`.
- `indicators`: Validated domains, documentation IPv4 prefixes (`192.0.2/24`, `198.51.100/24`, `203.0.113/24`), SHA-256 digests, and ASNs—each preserving its verbatim `source_span`.
- `timeline_events`: ISO-8601 dates flagging explicit UTC ambiguity (`timezone_uncertain`).
- `candidate_relationships`: Quarantined candidate triples defaulting `requires_human_approval=True`.

## 2. Privacy & Security Guardrails During Extraction

1. **Zero Private-Person PII Extraction**: Never configure extraction schemas to harvest unverified home addresses, private telephone numbers, or personal credentials of non-public individuals (`ETHICS.md`).
2. **Span Verification**: Reject extracted IOC strings or names that do not actually appear inside the source `evidence_id` excerpt, immediately blocking hallucinated domain names or SHA-256 strings!

## 3. CLI Usage (`Local processing`)

```bash
# Local processing: Extract structured entities and IOCs from an evidence excerpt
.venv/bin/python -m osint_atlas.ai.engineering_cli extract --help
```

## 4. Authoritative References

1. JSON Schema Specification (Draft 2020-12). https://json-schema.org/ (Accessed 2026-12-18).
2. Python `jsonschema` Library Documentation. https://python-jsonschema.readthedocs.io/ (Accessed 2026-12-18).
