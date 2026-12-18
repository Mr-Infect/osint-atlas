# Module 07 — Multimedia & GEOINT Formula Cheat Sheet

## 1. Perceptual Hashing & Hamming Distance ($d_H \in [0, 64]$)
- **aHash**: Resize 8x8 grayscale -> bit `1` if `pixel >= mean(pixels)` else `0`.
- **dHash**: Resize 9x8 grayscale -> 8 horizontal diffs per row -> `1` if `pixel[x] < pixel[x+1]`.
- **pHash**: Resize 32x32 -> 2D DCT -> keep top-left `8x8` low-frequency block (exclude DC `(0,0)` or keep median) -> `1` if `coeff > median`.
- **Similarity Rule of Thumb**: `d_H <= 5` tight near-duplicate; `6 <= d_H <= 12` visual candidate requiring inspection; `> 15` distinct. *Never proof of tampering/ownership!*

## 2. Transcription & OCR Error Metrics
$$\text{CER} = \frac{S_c + D_c + I_c}{N_{\text{chars}}}, \qquad \text{WER} = \frac{S_w + D_w + I_w}{N_{\text{words}}}$$

## 3. Haversine Spherical Distance ($R \approx 6371.0088\text{ km}$)
$$a = \sin^2\left(\frac{\Delta\phi}{2}\right) + \cos\phi_1\cos\phi_2\sin^2\left(\frac{\Delta\lambda}{2}\right), \qquad d = 2R\operatorname{atan2}(\sqrt{a}, \sqrt{1 - a})$$

## 4. Satellite Spectral Index (NDVI)
$$\text{NDVI} = \frac{\text{NIR} - \text{Red}}{\text{NIR} + \text{Red}} \in [-1.0, +1.0]$$
- Dense healthy vegetation: `+0.4` to `+0.9`; bare soil/urban concrete: `-0.05` to `+0.2`; open clear water: `< 0.0`.
