# LAB-02-05 Expected Results

- Raw PNG contains `text_chunk_keys: ["Author", "Comment"]`; clean PNG has none.
- Raw JPEG reports `has_exif_segment: true`, `has_xmp_segment: true`; clean JPEG reports `false` for both.
- Raw PDF exposes `/Author (Analyst-Workstation-09)` and `/URI (https://canary.example/doc-991)`.
- `verify_lab.py` prints `[PASS] LAB-02-05 checks succeeded.` and exits `0`.
