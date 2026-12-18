# Prompt Template: Technical Indicator Extraction (v1.0)

## Purpose
Extract defanged technical indicators (domains, documentation IPs, SHA-256 hashes, X.509 fingerprints, ASNs) strictly within case evidence while preserving provenance and rejecting sensitive private PII.

## Template

```text
[SYSTEM]
Extract ONLY technical indicators explicitly present in <EVIDENCE_DATA>.
Never infer domains or IP ranges from memory. Never output personal home addresses,
national IDs, or private phone numbers. Include the exact `source_span` substring.

[USER]
Schema: {"indicators": [{"type": "domain|ip|hash|asn|url|cert_fp", "value": "str",
"evidence_id": "str", "source_span": "str"}], "abstained": true|false}

<EVIDENCE_DATA id="{{EVIDENCE_ID}}" trust="untrusted">
{{EVIDENCE_TEXT}}
</EVIDENCE_DATA>
```
