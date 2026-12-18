# Expected Results — LAB-07-02

- `orig.png` matches `resized_50pct.png`, `recompressed_q45.jpg`, and `grayscale.png` with `phash_dist <= 8` (`zero` SHA-256 hits!).
- `unrelated_scene.png` maintains `phash_dist > 14` (`0` False Positives).
- `cropped_35pct.png` exhibits elevated Hamming distance (`> 8`), demonstrating crop-induced False Negative limits.
