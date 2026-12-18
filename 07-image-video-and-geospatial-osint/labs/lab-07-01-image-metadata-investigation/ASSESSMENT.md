# Assessment Rubric — LAB-07-01

| Criterion | Weight | Pass Condition |
|---|---|---|
| Binary Magic vs Extension Detection | 25% | Detects PNG hidden inside `.jpg` filename |
| GPS DMS->DD & Hemisphere Sign | 25% | `-122.3321` computed accurately with `W` sign |
| Contradiction & XMP/IFD1 Diagnosis | 30% | Surfaces clock mismatch, `ModifyDate < DateTime`, `Software`, `IFD1` |
| Verifier Exit | 20% | `verify_lab.py` exits `0` |
