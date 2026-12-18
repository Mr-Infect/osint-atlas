# Tool Guide: OpenCV (`cv2` / `opencv-python-headless`)

- **Official Documentation:** https://docs.opencv.org/
- **License:** Apache License 2.0 (OpenCV >= 4.5) | **Last Verified:** `2026-12-17`
- **Associated Labs:** `LAB-07-02`, `LAB-07-04` (`optional` for 4–8 GB minimal installs; use `-headless` inside CLI environments)

## 1. Purpose & Investigative Applications
OpenCV handles vectorized NumPy image matrices for **local ORB keypoint matching** (detecting heavily cropped/rotated derivatives where `aHash`/`dHash` fail), adaptive binarization (`cv2.adaptiveThreshold`) before Tesseract OCR, and frame histogram distance scanning.

## 2. Memory & Safety Tradeoffs
- Install `opencv-python-headless` instead of full desktop `opencv-python` inside servers/containers so Qt/X11 libraries aren't pulled into `.venv`.
- Do **not** use Haar cascades or consumer OpenCV face matchers for identifying unknown real people (`07-06` ethics prohibition).
- Lightweight alternative for perceptual hashing & duplicates: `osint-phash` and `osint-img-dup`.
