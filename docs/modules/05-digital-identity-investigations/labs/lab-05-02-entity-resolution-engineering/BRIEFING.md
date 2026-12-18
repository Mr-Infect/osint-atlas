# Briefing — LAB-05-02: Entity Resolution Engineering

You are handed a blind `500`-record synthetic intelligence feed (`records_blind.csv`, stripped of `true_entity_id`) alongside a held-out ground-truth key generated separately for evaluation (`ground_truth_links.json`). Your task is to run `osint-resolve`, tune threshold settings, inspect false-positive drivers, and verify threshold precision/recall behavior using `osint-eval-linkage`.
