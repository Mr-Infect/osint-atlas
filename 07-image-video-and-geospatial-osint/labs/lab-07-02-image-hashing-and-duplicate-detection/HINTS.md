# Hints — LAB-07-02

- Passing `--metric dhash` or `--metric phash` at `--max-hamming 8` delivers `Precision = 1.0` against `unrelated_scene.png` while highlighting `FN = 1` on `cropped_35pct.png`—demonstrating why global hashes alone need ORB keypoints or sub-crops (`07-04`).
