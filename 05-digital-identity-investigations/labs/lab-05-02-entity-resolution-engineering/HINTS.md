# Hints — LAB-05-02

- Notice `setup_lab.py` strips `true_entity_id` and `collision_tag` when creating `records_blind.csv` so the resolver cannot cheat.
- Passing `--include-review` lowers the effective inclusion bar to `0.55`, surfacing noisy collisions for human review while dropping precision.
