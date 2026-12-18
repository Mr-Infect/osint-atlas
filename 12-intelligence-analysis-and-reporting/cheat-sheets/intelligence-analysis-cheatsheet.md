# Module 12 Intelligence Analysis Cheat Sheet

## Data -> Decision Progression
1. **Raw Data**: Unprocessed HTML/PCAP/JSON bytes.
2. **Information**: Parsed records with schema fields.
3. **Evidence**: Hashed immutable excerpt linked to provenance (`evidence_ref`).
4. **Intelligence**: Validated, graded, contextualized assessment answering a `PIR`.
5. **Recommendation**: Actionable defensive or business mitigation.

## Module 12 Analytical CLIs (`Local processing`)
```bash
.venv/bin/osint-source-eval sources.json --markdown worksheet.md
.venv/bin/osint-ach case_ach.json --markdown ach_matrix.md
.venv/bin/osint-bayes update --prior 0.01 --sensitivity 0.98 --fpr 0.02
.venv/bin/osint-intel-graph kg.json --graphml kg.graphml
.venv/bin/osint-timeline events.json --html timeline.html
```
