# Module 07 — Glossary

- **aHash (Average Hash)**: 64-bit perceptual digest thresholding an 8x8 grayscale block against its mean luminance.
- **Chronolocation**: Estimating a capture time window from environmental telemetry (shadows/solar geometry, weather, seasonal foliage, event clocks).
- **Codec vs. Container**: Codec compresses raw media streams (`H.264`, `Opus`); container multiplexes encoded streams + metadata (`MP4`, `MKV`, `WebM`).
- **CRS (Coordinate Reference System)**: Mathematical mapping connecting `(x, y)` coordinates to the Earth's surface (`EPSG:4326` WGS84 geographic vs `EPSG:3857` Web Mercator projected).
- **DCT (Discrete Cosine Transform)**: Spatial-to-frequency transform concentrating smooth pixel blocks into low-frequency coefficients quantized during JPEG compression.
- **dHash (Difference Hash)**: 64-bit perceptual hash encoding horizontal adjacent-pixel luminance gradients (`left > right`).
- **ELA (Error Level Analysis)**: Visualizing JPEG re-save error differences; highly sensitive to prior platform recompression, never standalone forgery proof.
- **GSD (Ground Sample Distance)**: Physical ground width represented by a single raster pixel center-to-center (`0.3m` commercial vs `10m` Sentinel-2).
- **Hamming Distance ($d_H$)**: Count of differing bit positions between two equal-length binary hashes.
- **Haversine Formula**: Great-circle spherical surface distance equation robust against small angular rounding errors.
- **I/P/B Frames**: Intra-coded standalone keyframe (`I`), forward-predicted (`P`), and bidirectionally predicted (`B`) frames forming a Group of Pictures (`GoP`).
- **NDVI**: Normalized Difference Vegetation Index $\frac{\text{NIR} - \text{Red}}{\text{NIR} + \text{Red}} \in [-1, +1]$.
- **pHash**: DCT-based perceptual hash comparing low-frequency cosine magnitudes against their median.
- **UTM (Universal Transverse Mercator)**: 60 longitudinal 6-degree zones measuring Easting/Northing in meters with low local distortion.
- **WGS84 (`EPSG:4326`)**: Global geodetic reference datum underlying GPS latitude/longitude coordinates.
