# Assessment Rubric — LAB-05-02

| Criterion | Weight | Pass Condition |
|---|---|---|
| Blind Input Preparation | 25% | `true_entity_id` stripped before resolving |
| Multi-Threshold Evaluation | 50% | Precision, Recall, and F1 computed cleanly across >= 2 thresholds |
| Automated Verification | 25% | `verify_lab.py` exits `0` with Precision `>= 0.85` & F1 `>= 0.85` |
