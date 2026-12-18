# Tasks — LAB-07-04

1. Run `.venv/bin/osint-video inspect lab-work/lab-07-04/synthetic_event.mp4`.
2. Run `.venv/bin/osint-video keyframes lab-work/lab-07-04/synthetic_event.mp4 -o lab-work/lab-07-04/out`.
3. Verify `keyframes-manifest.json` integrity (`osint-manifest verify`) and observe Hamming distance jump between Scene A (`keyframe_0001.png`) and Scene B (`keyframe_0002.png` / later keyframe).
4. Execute `verify_lab.py`.
