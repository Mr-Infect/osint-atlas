# LAB-04-03 Assessment Rubric

| Criterion | Weight | Verification |
|---|---|---|
| Rejects unauthenticated `401` immediately without retry loop | 40% | `verify_lab.py` |
| Collects all cursor pages after `429` + writes raw SHA-256 logs | 60% | `verify_lab.py` |
