# Tasks — LAB-07-02

1. Run `.venv/bin/osint-phash lab-work/lab-07-02/corpus/orig.png`.
2. Run `.venv/bin/osint-img-dup lab-work/lab-07-02/corpus --metric phash --max-hamming 8`.
3. Inspect why `resized_50pct.png`, `recompressed_q45.jpg`, and `grayscale.png` match cleanly (`d_H <= 8`), while `cropped_35pct.png` exhibits a much larger Hamming jump!
4. Run `verify_lab.py`.
