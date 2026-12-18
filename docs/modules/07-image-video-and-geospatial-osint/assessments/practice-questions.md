# Module 07: Image, Video, and Geospatial OSINT Assessment

Total verified original practice questions: **60**.
Run interactively via CLI: `.venv/bin/osint-exam --module 07 --count 10`.

## 1. `M07-Q001` (GOSI-OBJ-03 | beginner)

Why must an analyst preserve the original downloaded raster image bytes alongside any cropped or resized working copy during multimedia verification?

- **A**: Resizing or re-saving discards embedded EXIF/XMP chunks, alters cryptographic hashes, and destroys quantization tables needed for provenance checks.
- **B**: Only resized copies can be hashed with SHA-256.
- **C**: Operating systems delete original EXIF headers automatically after 24 hours.
- **D**: PNG files cannot store lossless pixel buffers unless cropped.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Any re-encoding or editing changes the file hash and typically strips or rewrites metadata segments, breaking forensic provenance back to the preserved source.

    - **Why B is incorrect**: Any byte stream can be hashed with SHA-256, and original acquisition bytes are the evidentiary baseline.
    - **Why C is incorrect**: Filesystems do not automatically strip EXIF chunks after 24 hours.
    - **Why D is incorrect**: PNG supports full uncropped lossless DEFLATE-compressed raster storage.

## 2. `M07-Q002` (GOSI-OBJ-03 | beginner)

Which statement accurately describes the ethical boundary taught in OSINT-ATLAS for geolocation and multimedia analysis?

- **A**: Focus on public landmarks, environmental events, and verified public-interest claims while excluding residential targeting of private individuals and unknown-person biometric identification.
- **B**: Run unsupervised facial recognition against every passerby visible in street imagery.
- **C**: Publish unverified home addresses of civilian uploaders to accelerate verification.
- **D**: Treat any matched landmark image as proof that the uploader stood there moments ago.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Ethical multimedia OSINT validates claims around public infrastructure, events, and environments while minimizing privacy harm to private individuals and rejecting unreliable biometric identification.

    - **Why B is incorrect**: Unconstrained biometric scraping creates severe false-match and privacy harms.
    - **Why C is incorrect**: Exposing private individuals' residences constitutes doxxing and violates ethical investigation scope.
    - **Why D is incorrect**: Publication timing and image capture timing are independent unless independently corroborated.

## 3. `M07-Q003` (GOSI-OBJ-01 | beginner)

In the Berkeley Protocol evidentiary workflow, what distinguishes verification from mere media discovery?

- **A**: Discovery locates candidate assets online, whereas verification tests source provenance, internal metadata/visual consistency, geolocation, chronolocation, and independent corroboration.
- **B**: Verification only requires running reverse image search once.
- **C**: Discovery automatically assigns Admiralty A1 reliability to social uploads.
- **D**: Verification means re-compressing an image at 90% JPEG quality.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Finding a file does not prove what, when, or where it depicts; structured verification separately tests provenance, spatial/temporal consistency, and corroboration.

    - **Why B is incorrect**: A single reverse search neither validates authentic context nor establishes earliest capture.
    - **Why C is incorrect**: Social media uploads begin with unverified provenance until corroborated.
    - **Why D is incorrect**: Recompression degrades forensic fidelity rather than verifying claims.

## 4. `M07-Q004` (GOSI-OBJ-03 | beginner)

How many bytes per pixel does an uncompressed 8-bit-per-channel RGBA raster buffer require before compression?

- **A**: 4 bytes (Red, Green, Blue, and Alpha channels at 1 byte each)
- **B**: 3 bytes
- **C**: 1 byte
- **D**: 8 bytes

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    An 8-bit RGBA image assigns 8 bits (1 byte) to each of four channels (R, G, B, A), totaling 4 bytes per pixel.

    - **Why B is incorrect**: 3 bytes describes 8-bit RGB without an alpha transparency channel.
    - **Why C is incorrect**: 1 byte describes 8-bit grayscale or indexed palette pixel indices.
    - **Why D is incorrect**: 8 bytes corresponds to 16-bit-per-channel RGBA.

## 5. `M07-Q005` (GOSI-OBJ-03 | intermediate)

During standard baseline JPEG encoding, why do 8x8 pixel blocking artifacts emerge at low quality settings?

- **A**: Images are partitioned into 8x8 blocks, transformed via the Discrete Cosine Transform (DCT), and high-frequency coefficients are aggressively divided by larger quantization values and rounded toward zero.
- **B**: JPEG splits images into 64-byte PNG IDAT chunks.
- **C**: EXIF orientation tags distort neighboring pixel blocks.
- **D**: Huffman decoding discards the alpha channel every 8 rows.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Block-wise 8x8 DCT + coarse quantization drops high-frequency detail independently inside each block, creating visible 8x8 discontinuities when decoded.

    - **Why B is incorrect**: IDAT chunks belong to PNG, not JPEG.
    - **Why C is incorrect**: Orientation tags rotate display presentation rather than quantizing 8x8 blocks.
    - **Why D is incorrect**: JPEG does not store a standard RGBA alpha channel and Huffman coding is lossless.

## 6. `M07-Q006` (GOSI-OBJ-03 | intermediate)

Why does standard ITU-R BT.601 luminance conversion compute `0.299*R + 0.587*G + 0.114*B` rather than averaging RGB equally?

- **A**: Human photopic vision is most sensitive to green wavelengths and least sensitive to blue, so perceptual brightness weights green heaviest.
- **B**: TIFF specifications forbid multiplying by 1/3.
- **C**: Blue channels are always half the resolution of red channels in PNG.
- **D**: Chroma subsampling deletes the green channel.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Human M/L cones respond strongly to green/yellow light; perceptual luma coefficients reflect unequal spectral sensitivity.

    - **Why B is incorrect**: Weighting stems from human colorimetry (BT.601/BT.709), not TIFF arithmetic rules.
    - **Why C is incorrect**: PNG stores full-resolution R, G, and B channels when unsubsampled.
    - **Why D is incorrect**: Chroma subsampling (e.g., 4:2:0) reduces Cb/Cr color difference channels while preserving luma Y.

## 7. `M07-Q007` (GOSI-OBJ-03 | intermediate)

In the PNG specification, what distinguishes `color_type = 3` (`PLTE` indexed) from `color_type = 2` (TrueColor RGB)?

- **A**: Each scanline sample in `color_type = 3` is a palette index referencing an entry in the `PLTE` RGB table, whereas `color_type = 2` stores direct 3-byte RGB triples per pixel.
- **B**: `color_type = 3` uses lossy DCT compression.
- **C**: `color_type = 2` prohibits tEXt metadata chunks.
- **D**: `color_type = 3` always embeds GPS coordinates.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Indexed PNGs (`color_type = 3`) shrink low-color graphics by storing 1-byte indices mapped through a 3-byte-per-entry `PLTE` chunk.

    - **Why B is incorrect**: All standard PNG color types use lossless DEFLATE compression.
    - **Why C is incorrect**: Any PNG color type can carry `tEXt`, `zTXt`, or `iTXt` chunks.
    - **Why D is incorrect**: Color type describes pixel encoding, not geographic metadata.

## 8. `M07-Q008` (GOSI-OBJ-03 | intermediate)

An analyst resizes a 4000x3000 photograph down to 800x600 using bilinear interpolation and saves it as a JPEG. Which consequence MUST be documented in the evidence log?

- **A**: Small background signage is permanently lost, pixel edges are smoothed, SHA-256 changes, and new JPEG quantization artifacts overwrite fine sensor noise.
- **B**: Bilinear downscaling preserves exact high-frequency text for OCR later.
- **C**: Original camera serial numbers remain cryptographically locked inside the resized JPEG.
- **D**: The file size increases ninefold because of interpolation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Downscaling discards spatial detail and recompression introduces fresh quantization artifacts; original assets must stay intact before producing thumbnails.

    - **Why B is incorrect**: Downscaling by 5x per axis discards 96% of pixels and blurs small glyphs.
    - **Why C is incorrect**: JPEG files do not cryptographically bind camera serial numbers.
    - **Why D is incorrect**: 800x600 contains 480,000 pixels versus 12,000,000 pixels, drastically shrinking byte size.

## 9. `M07-Q009` (GOSI-OBJ-03 | beginner)

Why does the absence of EXIF camera or GPS metadata on an image downloaded from a major social media platform NOT indicate tampering?

- **A**: Most social media and messaging platforms routinely strip EXIF/APP1 metadata upon upload during server-side transcoding to protect user privacy and reduce payload size.
- **B**: Only manipulated images lose EXIF metadata.
- **C**: JPEG files cannot hold EXIF segments larger than 10 bytes.
- **D**: HTTPS strips EXIF segments in transit.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Server-side re-encoding pipelines on mainstream platforms deliberately strip EXIF tags, making empty EXIF expected behavior rather than evidence of fabrication.

    - **Why B is incorrect**: Legitimate original uploads almost always lose EXIF on modern social networks.
    - **Why C is incorrect**: APP1 EXIF segments regularly span kilobytes.
    - **Why D is incorrect**: TLS encrypts transport bytes cleanly without altering JPEG internal segments.

## 10. `M07-Q010` (GOSI-OBJ-03 | intermediate)

An image file exhibits `EXIF:DateTimeOriginal = 2026:07:10 14:30:00`, `EXIF:Software = SyntheticEditor 1.0`, and `XMP:ModifyDate = 2026:07:09 09:00:00`. What is the most sound analytical interpretation?

- **A**: There is an unexplained temporal contradiction (modification predating claimed capture) plus software editing traces; treat metadata claims as unreliable pending visual/external corroboration.
- **B**: The photograph is guaranteed to be a state-sponsored deepfake.
- **C**: The camera internal clock must have been synced to NTP precisely.
- **D**: XMP timestamps always override visual chronolocation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Contradictory timestamps between EXIF and XMP point to clock misconfiguration, timezone offsets, or post-processing edits; metadata alone establishes neither authenticity nor malicious intent.

    - **Why B is incorrect**: Timestamp conflicts often stem from innocent clock errors or timezone bugs.
    - **Why C is incorrect**: A modification timestamp preceding capture directly contradicts accurate monotonic clock behavior unless timezone/clock drift is explained.
    - **Why D is incorrect**: XMP fields are trivially editable plaintext and never override physical shadow/event corroboration.

## 11. `M07-Q011` (GOSI-OBJ-03 | intermediate)

What forensic clue can an embedded EXIF `ThumbnailImage` occasionally preserve after someone crops an image without regenerating the thumbnail?

- **A**: The stale embedded thumbnail may still show portions of the uncropped original scene before editing.
- **B**: Thumbnails embed raw audio waveforms.
- **C**: Thumbnails cryptographically sign the main raster with RSA-4096.
- **D**: Thumbnails contain DNS resolution logs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    If an editor modifies the primary raster pixels while blindly copying the EXIF APP1 block, the embedded JPEG thumbnail can preserve pre-crop regions.

    - **Why B is incorrect**: EXIF thumbnails are tiny JPEG bitmaps, not audio streams.
    - **Why C is incorrect**: Standard EXIF APP1 thumbnails carry no asymmetric signatures.
    - **Why D is incorrect**: DNS logs never reside in standard camera EXIF thumbnails.

## 12. `M07-Q012` (GOSI-OBJ-03 | intermediate)

What happens visually if an analyst ignores `EXIF:Orientation = 6` when reading raw pixel arrays into an OSINT processing script?

- **A**: The decoded bitmap appears rotated 90 degrees counter-clockwise relative to how orientation-aware viewers display it.
- **B**: The red and blue channels swap automatically.
- **C**: SHA-256 computation fails.
- **D**: PNG `tEXt` chunks overwrite GPS values.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Orientation tags instruct viewers to rotate raw sensor rows/columns at display time; raw matrix readers ignoring Orientation tag 6 render sideways images.

    - **Why B is incorrect**: Orientation tags affect geometry transform, not RGB channel ordering.
    - **Why C is incorrect**: Cryptographic hashes read raw file bytes independently of display tags.
    - **Why D is incorrect**: Orientation never modifies `tEXt` chunks.

## 13. `M07-Q013` (GOSI-OBJ-03 | beginner)

Why does SHA-256 fail to cluster visually identical copies of the same photograph downloaded from two different websites?

- **A**: Cryptographic hashes exhibit the avalanche effect, so re-encoding, resizing, or stripping one EXIF byte produces a completely unrelated SHA-256 digest.
- **B**: SHA-256 ignores RGB pixels and hashes only filenames.
- **C**: Browsers randomly encrypt every image with AES-256 on download.
- **D**: SHA-256 only works on MP4 files.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Exact cryptographic hashes require bit-for-bit equality; minor compression or metadata differences across platforms alter the digest entirely.

    - **Why B is incorrect**: SHA-256 hashes file contents, not filenames.
    - **Why C is incorrect**: Browsers decode images into normal JPEG/PNG files on disk.
    - **Why D is incorrect**: SHA-256 hashes arbitrary byte sequences.

## 14. `M07-Q014` (GOSI-OBJ-03 | intermediate)

How does difference hashing (`dHash`) compute a 64-bit fingerprint from a grayscale image?

- **A**: It downscales the image to 9x8 pixels and outputs 1 bit per horizontal neighbor pair where `pixel[r][c] > pixel[r][c+1]` (or `<` depending on convention).
- **B**: It runs MD5 on every 8x8 block.
- **C**: It computes a 2D FFT and keeps the highest 64 frequencies.
- **D**: It extracts only the blue channel histogram.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Comparing adjacent horizontal intensities across a 9x8 resized grid creates 8 comparisons x 8 rows = 64 gradient bits that tolerate moderate brightness scaling.

    - **Why B is incorrect**: MD5 is cryptographic, not perceptual gradient comparison.
    - **Why C is incorrect**: `pHash` retains low-frequency 2D DCT components, whereas high frequencies reflect noise.
    - **Why D is incorrect**: Histogram hashes ignore spatial layout whereas `dHash` tracks local horizontal gradients.

## 15. `M07-Q015` (GOSI-OBJ-03 | intermediate)

Two 64-bit perceptual hashes (`pHash`) differ in 5 bit positions (Hamming distance = 5). What similarity conclusion is appropriate?

- **A**: They are strong candidates for near-duplicate visual content (rescaled/recompressed derivatives), requiring visual inspection to confirm true match vs false positive.
- **B**: They share zero visual similarity because Hamming distance exceeds 0.
- **C**: They are proven bit-for-bit identical originals.
- **D**: A Hamming distance of 5 proves malicious splicing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Small 64-bit Hamming distances (typically <= 8-10) indicate similar low-frequency visual structure and triage candidates for human visual confirmation.

    - **Why B is incorrect**: Distance 5 out of 64 bits reflects 92.2% bit agreement.
    - **Why C is incorrect**: Only cryptographic digest equality confirms bit-for-bit identity.
    - **Why D is incorrect**: Normal JPEG recompression or mild cropping regularly shifts several perceptual bits.

## 16. `M07-Q016` (GOSI-OBJ-03 | advanced)

When raising a deduplication Hamming distance threshold from `<= 4` to `<= 22` across a 50,000-image corpus of municipal street signs, what trade-off should an investigator expect?

- **A**: Recall of heavily cropped/rotated variants rises, but false positives increase sharply because similarly sky-heavy outdoor scenes begin colliding under coarse thresholds.
- **B**: Both precision and recall simultaneously reach 100%.
- **C**: Threshold loosening affects only `SHA-256`, never `pHash`.
- **D**: Higher Hamming thresholds make false positives impossible.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Perceptual thresholds trade sensitivity (recall) against specificity (precision); 22 out of 64 bits (~34% difference) merges visually distinct images sharing coarse layout.

    - **Why B is incorrect**: Loosening match thresholds generally increases false positives, reducing precision.
    - **Why C is incorrect**: Hamming thresholds apply specifically to perceptual hashes, not cryptographic digests.
    - **Why D is incorrect**: Higher thresholds directly raise false-positive collision rates.

## 17. `M07-Q017` (GOSI-OBJ-03 | beginner)

What is the primary analytical objective of multi-engine Reverse Image Search (RIS) when an image accompanies a breaking news claim?

- **A**: Locate the earliest indexed appearance, higher-resolution copies, and surrounding publication context to detect out-of-context reuse of older imagery.
- **B**: Automatically determine the photographer's home address.
- **C**: Verify whether the JPEG DCT tables were generated by Adobe or GIMP.
- **D**: Guarantee that zero results proves the photograph was captured today.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    RIS establishes prior online circulation and uncovers uncropped/higher-resolution originals with historical captions.

    - **Why B is incorrect**: RIS surfaces indexed web pages, not private residential locations.
    - **Why C is incorrect**: Search engines match visual features/hashes rather than inspecting DQT vendor signatures.
    - **Why D is incorrect**: Absence from public indexes can reflect private messaging origin, heavy cropping/mirroring, or crawler lag.

## 18. `M07-Q018` (GOSI-OBJ-03 | intermediate)

A flood photograph circulates in August 2026 claiming to show Harbor District damage. Multi-engine RIS returns no match on the full frame, so an investigator searches only a cropped bridge skyline in the background and finds a July 2021 local newspaper gallery. Why did full-frame RIS fail initially?

- **A**: Minor overlays, text banners, aspect-ratio cropping, or horizontal mirroring alter global perceptual signatures enough that searching isolated background landmarks is often necessary.
- **B**: Newspapers are exempt from JPEG compression.
- **C**: Cropped queries always decrypt EXIF timestamps.
- **D**: Background buildings change color every five years.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Global image search indexes can miss overlayed, cropped, or mirrored derivatives; targeted region crops isolate invariant structural landmarks.

    - **Why B is incorrect**: Web newspapers almost always serve compressed JPEG/WebP images.
    - **Why C is incorrect**: RIS operates visually on pixels, not EXIF decryption.
    - **Why D is incorrect**: Missing initial matches resulted from foreground framing/overlays, not building color shifts.

## 19. `M07-Q019` (GOSI-OBJ-03 | intermediate)

When an indexed page returned by reverse image search shows a publication date of `2022-03-14`, why must an analyst verify whether that page's template was updated or syndicated later?

- **A**: Dynamic CMS sidebars, updated articles, and crawl timestamps can cause search engines to associate an older page URL with a newer embedded image (or vice versa).
- **B**: HTML `<time>` tags are enforced cryptographically by ICANN.
- **C**: Crawler timestamps never differ from original photography capture times.
- **D**: ArchiveBox refuses to store pages older than 2023.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    CMS modifications, widget embeds, and crawler re-indexing mean analysts should inspect raw archived DOM context (e.g., Wayback snapshots) before anchoring earliest-appearance dates.

    - **Why B is incorrect**: ICANN does not validate HTML timestamps.
    - **Why C is incorrect**: Crawlers record discovery/index dates, not shutter release time.
    - **Why D is incorrect**: ArchiveBox archives arbitrary URL snapshots regardless of publication year.

## 20. `M07-Q020` (GOSI-OBJ-03 | intermediate)

What physical mechanism does Error Level Analysis (ELA) measure when an image is re-saved at a known uniform JPEG quality (for example Q=90 or Q=95)?

- **A**: The pixel-by-pixel residual difference between the candidate JPEG and a known single recompression pass, which may vary across regions compressed different numbers of times.
- **B**: GPS satellite clock skew inside `APP1` segments.
- **C**: Exact pixel manipulation history for lossless PNG screenshots.
- **D**: Cryptographic HMAC signatures generated by the camera lens.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Regions saved fewer times lose more high-frequency energy during uniform test recompression than repeatedly saved areas, creating uneven residual brightness.

    - **Why B is incorrect**: ELA analyzes 8x8 pixel quantization residuals, not GPS segments.
    - **Why C is incorrect**: Lossless PNG files without prior JPEG compression do not reflect JPEG generation differences cleanly.
    - **Why D is incorrect**: Camera lenses do not compute HMAC signatures.

## 21. `M07-Q021` (GOSI-OBJ-03 | advanced)

Why does high-contrast lettering on a street sign often glow brightly in an Error Level Analysis visualization of an unedited camera JPEG?

- **A**: High-frequency edges naturally suffer larger quantization errors than flat blue sky even in unedited photographs, causing frequent misinterpretation by novices.
- **B**: High-contrast lettering always indicates spliced text.
- **C**: Blue sky pixels cannot be compressed by DCT.
- **D**: Camera firmware highlights street signs in ELA mode.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Flat regions quantize cleanly near DC with tiny error, while sharp high-frequency edges generate large DCT residuals regardless of authenticity.

    - **Why B is incorrect**: Authentic crisp edges exhibit elevated ELA brightness relative to smooth textures.
    - **Why C is incorrect**: Smooth skies compress extremely efficiently with small DCT errors.
    - **Why D is incorrect**: Cameras do not embed ELA modes.

## 22. `M07-Q022` (GOSI-OBJ-03 | intermediate)

What operational and ethical risks prohibit treating automated facial similarity scores as standalone identification proof in OSINT reporting?

- **A**: Demographic accuracy disparities, lighting/pose sensitivity, low-resolution distortion, and false-positive collisions can falsely implicate innocent people.
- **B**: Facial recognition models execute slower than SHA-256.
- **C**: BMP files lack enough color depth for facial embeddings.
- **D**: OpenCV refuses to load grayscale portraits.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Biometric matching carries non-zero false-match rates across demographics and degraded surveillance/social media resolution, requiring strict policy guardrails and human corroboration.

    - **Why B is incorrect**: Latency does not govern evidentiary reliability or privacy risk.
    - **Why C is incorrect**: 8-bit RGB/grayscale images contain standard photometric depth.
    - **Why D is incorrect**: OpenCV supports grayscale loading directly.

## 23. `M07-Q023` (GOSI-OBJ-03 | advanced)

When an unedited edited image is uploaded and re-saved globally at JPEG quality 70 by a social platform, how does that recompression impact localized ELA signals?

- **A**: A uniform second pass at lower quality compresses both spliced and background blocks toward a common quantization baseline, attenuating or obscuring prior residual differences.
- **B**: It doubles the forensic contrast of prior splices.
- **C**: It restores lost EXIF MakerNote tags.
- **D**: It converts the JPEG container into lossless TIFF.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Aggressive global recompression homogenizes block quantization residuals across the frame, reducing ELA sensitivity.

    - **Why B is incorrect**: Global low-quality recompression blurs previous manipulation boundaries.
    - **Why C is incorrect**: Deleted metadata cannot be recovered from re-encoded pixels.
    - **Why D is incorrect**: JPEG re-saving produces another JPEG stream.

## 24. `M07-Q024` (GOSI-OBJ-03 | beginner)

In digital video architecture, what distinguishes a container (such as `.mp4` or `.mkv`) from a codec (such as `H.264/AVC` or `AAC`)?

- **A**: A container multiplexes video, audio, subtitle streams, and timing metadata into one file wrapper, whereas a codec defines how individual elementary streams are compressed and decoded.
- **B**: Containers control pixel color spaces while codecs store GPS coordinates only.
- **C**: An MP4 file can hold only H.265 video.
- **D**: Codecs determine filesystem permissions.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Containers (`MP4`, `MKV`, `WebM`) package streams and timing tables; codecs (`H.264`, `VP9`, `Opus`) encode/decode the media payload inside each stream.

    - **Why B is incorrect**: Color space metadata sits inside both codec bitstreams and container boxes; neither restricts GPS.
    - **Why C is incorrect**: MP4 commonly multiplexes H.264, H.265, AV1, AAC, and subtitle tracks.
    - **Why D is incorrect**: Filesystem permissions belong to the operating system.

## 25. `M07-Q025` (GOSI-OBJ-03 | intermediate)

Within an inter-frame Group of Pictures (GoP), why can an `I-frame` be decoded independently while `B-frames` require both preceding and subsequent reference frames?

- **A**: `I-frames` use intra-frame spatial compression only, whereas `B-frames` use bidirectional motion prediction referencing frames before and after them in presentation order.
- **B**: `I-frames` contain uncompressed RAW images while `B-frames` hold subtitles.
- **C**: `B-frames` store audio samples rather than video.
- **D**: `I-frames` appear exclusively at the end of a file.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Intra-coded `I-frames` carry self-contained spatial data; bidirectionally predicted `B-frames` interpolate motion vectors from past and future frames.

    - **Why B is incorrect**: `I-frames` are still DCT/transform compressed, and `B-frames` carry video motion residuals.
    - **Why C is incorrect**: Audio sits in its own elementary stream.
    - **Why D is incorrect**: Every random-access GoP begins with an `I-frame` (or IDR keyframe).

## 26. `M07-Q026` (GOSI-OBJ-03 | intermediate)

Why does Decode Timestamp (`DTS`) sometimes differ from Presentation Timestamp (`PTS`) inside an H.264/MP4 stream containing `B-frames`?

- **A**: A future reference `P-frame` must be decoded before the `B-frames` that reference it can be reconstructed, even though those `B-frames` are displayed earlier.
- **B**: PTS uses local time while DTS uses UTC.
- **C**: DTS measures file byte size instead of time.
- **D**: Variable frame rates prohibit `PTS` values.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Out-of-order decoding feeds future reference buffers into memory (`DTS` order) so past `B-frames` can render cleanly at their scheduled `PTS`.

    - **Why B is incorrect**: Both PTS and DTS operate relative to stream timescale units, not wall-clock timezones.
    - **Why C is incorrect**: Both represent timestamps scaled by stream timebase.
    - **Why D is incorrect**: VFR streams rely specifically on per-frame `PTS` spacing.

## 27. `M07-Q027` (GOSI-OBJ-03 | intermediate)

Smartphone recordings frequently use Variable Frame Rate (`VFR`). What analytic pitfall occurs if an investigator ignores VFR timing and extracts frames blindly assuming 30 fps?

- **A**: Frame index arithmetic (`frame_number / 30`) drifts away from true elapsed wall-clock event times, corrupting chronolocation and audio-visual sync.
- **B**: FFprobe refuses to list codec names on VFR streams.
- **C**: VFR videos cannot hold AAC audio tracks.
- **D**: PNG frame hashes become identical across different scenes.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Under VFR, frame intervals vary dynamically with lighting/motion; investigators must read per-frame `pts_time` from `ffprobe` rather than assuming constant frame spacing.

    - **Why B is incorrect**: `ffprobe -show_streams` and `-show_frames` report full VFR timing metadata.
    - **Why C is incorrect**: MP4/MOV VFR clips routinely pair with AAC audio.
    - **Why D is incorrect**: Frame hashes depend on pixel data, not frame timing.

## 28. `M07-Q028` (GOSI-OBJ-03 | intermediate)

When extracting only keyframes (`-vf select=eq(pict_type\,I)`) with FFmpeg 4.x, why should `-vsync vfr` be specified alongside `%04d.png` output?

- **A**: Without `-vsync vfr`, FFmpeg duplicates filtered frames to fill constant-frame-rate gaps, producing redundant PNG copies instead of unique keyframes.
- **B**: `-vsync vfr` deletes the source MP4 file after decoding.
- **C**: `-vsync vfr` strips audio from unrelated files in the directory.
- **D**: `-vsync vfr` enforces H.265 lossless PNG output.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Pass-through VFR sync prevents FFmpeg muxers from replicating frames to maintain container constant frame rate during sparse filter selection.

    - **Why B is incorrect**: FFmpeg never deletes input sources automatically.
    - **Why C is incorrect**: `-vsync` affects frame timing of the active output graph only.
    - **Why D is incorrect**: Output image extension `.png` selects PNG image sequence encoding regardless of H.265.

## 29. `M07-Q029` (GOSI-OBJ-03 | intermediate)

In a citizen-recorded protest clip, frame extraction shows sudden lighting discontinuities at `t = 12.40s` alongside a continuous, unedited ambient siren in the audio spectrum across `11.5s–13.5s`. Which hypothesis merits careful evaluation?

- **A**: Video stream splicing or jump-cut replacement may have occurred while keeping an unrelated or continuous audio bed; check `ffprobe` packet timestamps and bitrate discontinuities.
- **B**: Ambient sirens prove the clip was filmed in London.
- **C**: Audio tracks always stop automatically at jump cuts.
- **D**: Lighting shifts cannot occur in camera exposure transitions.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    A continuous unbroken spectrogram crossing a visual jump cut is a classic splicing cue, though automatic camera auto-exposure/focus jumps must also be tested as an alternative hypothesis.

    - **Why B is incorrect**: Audio continuity does not uniquely pinpoint geography without distinct acoustic/linguistic markers.
    - **Why C is incorrect**: Editors frequently overlay continuous audio across multi-clip timelines.
    - **Why D is incorrect**: Rapid cloud shadows or auto-exposure changes can alter brightness without editing.

## 30. `M07-Q030` (GOSI-OBJ-03 | beginner)

Why should keyframe-only extraction be supplemented with dense interval extraction (e.g., 1-2 fps) around rapid actions like license-plate passes or document flashes?

- **A**: Inter-frame `P` and `B` frames between sparse `I-frames` can hold brief transient details lasting less than one GoP interval (1-5 seconds).
- **B**: `I-frames` never contain sharp visual details.
- **C**: FFprobe hides `P-frame` timestamps.
- **D**: Dense extraction reduces storage usage compared to keyframe extraction.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Keyframe sampling captures only GoP boundaries; fleeting visual evidence appearing mid-GoP requires targeted dense extraction around candidate timestamps.

    - **Why B is incorrect**: `I-frames` typically carry the highest spatial bitrate in a GoP.
    - **Why C is incorrect**: All decoded frames have inspectable `pkt_pts_time` attributes.
    - **Why D is incorrect**: Extracting more frames increases output file count and disk footprint.

## 31. `M07-Q031` (GOSI-OBJ-03 | intermediate)

Reference text is `'PORT-42'` (7 characters) and Tesseract outputs `'P0RT-42'` (substituting zero for `O`). What is the exact Character Error Rate (CER)?

- **A**: 1 / 7 (~14.29%)
- **B**: 0 / 7 (0.00%)
- **C**: 2 / 7 (~28.57%)
- **D**: 1 / 2 (50.00%)

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Levenshtein edit distance between `'PORT-42'` and `'P0RT-42'` is 1 substitution across 7 reference characters -> CER = 1/7 = 0.1429.

    - **Why B is incorrect**: One glyph substitution makes edit distance non-zero.
    - **Why C is incorrect**: Only one character position differs (`O` vs `0`).
    - **Why D is incorrect**: CER divides edit distance by reference character count (7), not word count.

## 32. `M07-Q032` (GOSI-OBJ-03 | intermediate)

Why can pre-processing a skewed, shadowed phone photo of a notice board with grayscale conversion, de-skewing, and adaptive thresholding dramatically improve Tesseract accuracy?

- **A**: Text recognition engines struggle with diagonal baselines and uneven background gradients; clean horizontal high-contrast glyphs match LSTM line recognition expectations.
- **B**: Thresholding adds invisible EXIF tags that Tesseract reads directly.
- **C**: Grayscale conversion translates non-Latin scripts into English automatically.
- **D**: Adaptive thresholding repairs truncated PNG chunks.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Separating foreground text from uneven illumination and aligning scanlines horizontally eliminates line-segmentation failures before LSTM recognition.

    - **Why B is incorrect**: Tesseract ignores EXIF metadata and evaluates raster pixels.
    - **Why C is incorrect**: Preprocessing alters contrast/geometry, not semantic language.
    - **Why D is incorrect**: Corrupted file containers must be fixed before image decoding.

## 33. `M07-Q033` (GOSI-OBJ-03 | advanced)

An automated OCR pipeline reports a container ID `'ABCU-48219O-7'` from a blurry dockside frame (mean OCR word confidence 62%). What critical intelligence step must precede database lookups?

- **A**: Visually inspect the cropped sign pixels to catch `0`/`O` and `1`/`I`/`l` homoglyph confusions and validate check digits (e.g., ISO 6346 container rules) before trusting extracted strings.
- **B**: Assume 62% confidence means only digits are slightly uncertain while letters are exact.
- **C**: Delete the cropped image once text is stored in SQLite.
- **D**: Lower Tesseract DPI to 36 to smooth artifacts.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Homoglyph errors (`O` vs `0` in serial suffixes) poison identifier pivots; visual crop inspection plus domain format/check-digit validation catches OCR drift.

    - **Why B is incorrect**: Alphanumeric ambiguities affect both letters and digits identically.
    - **Why C is incorrect**: Source crops must remain linked so reviewers can audit transcription accuracy.
    - **Why D is incorrect**: Upscaling/clearing around 300 effective DPI generally helps, whereas 36 DPI destroys glyph strokes.

## 34. `M07-Q034` (GOSI-OBJ-03 | intermediate)

According to the Nyquist-Shannon sampling theorem, what is the maximum audio frequency accurately representable by a `16 kHz` speech recording?

- **A**: 8 kHz (half the sampling rate)
- **B**: 16 kHz
- **C**: 32 kHz
- **D**: 44.1 kHz

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Bandwidth without aliasing is bounded by `f_s / 2`, so a 16,000 Hz sample stream resolves spectral components up to 8,000 Hz.

    - **Why B is incorrect**: Frequencies above 8 kHz fold back as aliasing artifacts unless low-pass filtered.
    - **Why C is incorrect**: 32 kHz exceeds the sampling frequency itself.
    - **Why D is incorrect**: 44.1 kHz is Red Book CD sampling rate, not the Nyquist ceiling of 16 kHz.

## 35. `M07-Q035` (GOSI-OBJ-03 | intermediate)

A Whisper speech-to-text run over 90 seconds of wind-heavy outdoor recording outputs coherent polite English sign-offs during silent background wind gaps. What well-documented ASR failure occurred?

- **A**: Acoustic noise hallucination: sequence-to-sequence decoders trained on captioned media sometimes emit phantom phrases over low-SNR silence or broadband wind.
- **B**: The microphone accidentally captured Bluetooth packets.
- **C**: MP4 files inject subtitles into audio channels silently.
- **D**: Nyquist aliasing converts wind directly into English grammar.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Transformer ASR models generate probabilistic text tokens even over non-speech noise; Voice Activity Detection (VAD) and human listening review are mandatory.

    - **Why B is incorrect**: Microphones transduce acoustic air pressure, not RF Bluetooth frames.
    - **Why C is incorrect**: Subtitles live in separate text tracks and do not hallucinate audio output.
    - **Why D is incorrect**: Aliasing folds frequency bands; linguistic text hallucinations come from the language decoder prior.

## 36. `M07-Q036` (GOSI-OBJ-03 | beginner)

Why are spectrograms (time x frequency x intensity) often more informative than raw amplitude waveforms during audio verification?

- **A**: Spectrograms expose narrowband tones (such as 50 Hz vs 60 Hz electrical mains hum), abrupt spectral cutoffs from codec re-encoding, and disjoint noise floors across splices.
- **B**: Waveforms cannot display audio longer than 5 seconds.
- **C**: Spectrograms automatically transcribe multi-speaker dialogue.
- **D**: Waveforms delete negative voltage values.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Short-Time Fourier Transform (STFT) spectrograms separate stationary tones, ambient noise bands, and bandwidth ceilings invisible in dense time-domain waveforms.

    - **Why B is incorrect**: Waveforms plot arbitrary durations cleanly.
    - **Why C is incorrect**: Spectrograms visualize frequency energy, requiring phonetic interpretation or ASR for words.
    - **Why D is incorrect**: PCM waveforms preserve bipolar positive and negative samples.

## 37. `M07-Q037` (GOSI-OBJ-03 | intermediate)

In the Coalition for Content Provenance and Authenticity (`C2PA`) standard, what does a valid cryptographically verified Content Credential manifest establish?

- **A**: Who signed specific capture or editing assertions and whether file bytes match the manifest hashes—it does not guarantee the underlying scene wasn't staged or mislabeled outside the signature.
- **B**: Every statement in the caption is objectively truthful.
- **C**: The uploader's physical identity without needing certificate trust-list verification.
- **D**: Any image without a C2PA manifest is AI-generated.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    C2PA proves signer binding and intact edit provenance back to a certificate holder, not semantic honesty of the caption or un-signed real-world authenticity.

    - **Why B is incorrect**: Cryptographic signatures verify integrity/origin of an assertion, not factual truth of user captions.
    - **Why C is incorrect**: C2PA verification explicitly checks certificate chains against trust anchors.
    - **Why D is incorrect**: Most real cameras and social platforms strip or omit C2PA today; missing credentials prove nothing alone.

## 38. `M07-Q038` (GOSI-OBJ-03 | advanced)

An automated commercial 'AI-image detector' outputs `94% Synthetic` on a real emergency photograph after it was reposted three times on social media and heavily downscaled. Why should an OSINT analyst avoid treating that detector output as proof?

- **A**: Aggressive JPEG compression, resizing, and platform filters distort statistical frequency priors that detectors rely on, causing high false-positive rates on out-of-distribution authentic media.
- **B**: Detectors only fail on PNG images.
- **C**: 94% detector scores are mathematically equivalent to a C2PA trust anchor.
- **D**: Three reposts always convert photos into diffusion art.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Post-processing degradation shifts classifier features unpredictably; analysts pair domain corroboration, scene physics, and primary sourcing instead of relying on black-box detector scores.

    - **Why B is incorrect**: Compression shifts plague JPEG classifiers especially strongly.
    - **Why C is incorrect**: Probabilistic ML classifiers provide heuristic estimates, not cryptographic provenance.
    - **Why D is incorrect**: Re-compression degrades real photographs without generating synthetic pixels.

## 39. `M07-Q039` (GOSI-OBJ-03 | beginner)

What does an absent C2PA manifest indicate on an image circulating in a breaking news feed?

- **A**: Nothing by itself regarding authenticity—traditional cameras rarely emit C2PA and many social platforms/editors strip `JUMBF` boxes during transcoding.
- **B**: Conclusive evidence that the image is deepfaked.
- **C**: Conclusive evidence that the uploader deliberately tampered with EXIF.
- **D**: That the file hash equals `0000...`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Lack of provenance metadata is the normal baseline across legacy capture devices and re-encoding web services.

    - **Why B is incorrect**: Synthetic vs genuine status cannot be deduced from absent Content Credentials.
    - **Why C is incorrect**: Platform pipelines drop custom boxes routinely without user intent.
    - **Why D is incorrect**: Missing manifests do not alter cryptographic digest computation.

## 40. `M07-Q040` (GOSI-OBJ-03 | intermediate)

Within C2PA, why is `JUMBF` (`ISO/IEC 19566-5`) used to store assertions, claim signatures, and soft-binding hashes inside JPEG/PNG/MP4 containers?

- **A**: It provides a standardized, extensible box container format for embedding cryptographically hashed binary claims alongside media streams.
- **B**: It compresses H.265 keyframe bitstreams at 2x density.
- **C**: It embeds Wi-Fi BSSID databases inside audio headers.
- **D**: It bypasses TLS verification in web browsers.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    JUMBF boxes organize structured provenance assertions, asset hashes, and COSE signatures cleanly inside heterogeneous media formats.

    - **Why B is incorrect**: JUMBF is a metadata wrapper, not a video codec.
    - **Why C is incorrect**: C2PA specifies media provenance metadata, not BSSID databases.
    - **Why D is incorrect**: Provenance verification does not alter TLS transport.

## 41. `M07-Q041` (GOSI-OBJ-03 | beginner)

According to RFC 7946 (`GeoJSON`), in what order MUST coordinate pairs appear inside a `[...]` Point geometry?

- **A**: `[longitude, latitude]` (or `[easting, northing]`), with optional elevation third
- **B**: `[latitude, longitude]`
- **C**: `[altitude, latitude, longitude]`
- **D**: `[UTM_zone, easting]`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    RFC 7946 specifies `[longitude, latitude]` (`X, Y`) ordering in `WGS84` decimal degrees—the reverse of casual Google Maps copy-paste strings `(lat, lon)`.

    - **Why B is incorrect**: Swapping lat/lon in GeoJSON plots coordinates in the wrong hemisphere or ocean.
    - **Why C is incorrect**: Elevation/altitude is an optional third element, never first.
    - **Why D is incorrect**: RFC 7946 mandates WGS84 (CRS84) geographic coordinates rather than projected UTM zone labels.

## 42. `M07-Q042` (GOSI-OBJ-03 | beginner)

In geospatial OSINT, what distinguishes vector spatial data from raster spatial data?

- **A**: Vector models represent discrete geometric features (`Point`, `LineString`, `Polygon`) with coordinates and attribute tables, whereas raster models store continuous spatial grids/matrices of pixel cells.
- **B**: Vector files only contain satellite bands while rasters store addresses.
- **C**: Rasters can never exceed 100 pixels.
- **D**: GeoJSON is a lossless raster format.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Roads, boundaries, and landmarks suit vector geometries; elevation surfaces, orthophotos, and Sentinel spectral bands use gridded rasters.

    - **Why B is incorrect**: It is the opposite: spectral bands use rasters and discrete parcels/roads use vectors.
    - **Why C is incorrect**: Satellite raster tiles routinely hold hundreds of millions of pixels.
    - **Why D is incorrect**: GeoJSON encodes JSON vector geometries.

## 43. `M07-Q043` (GOSI-OBJ-03 | intermediate)

Convert `45 deg 30 min 36 sec S, 122 deg 45 min 00 sec W` into signed decimal degrees (`WGS84`).

- **A**: Latitude `-45.5100`, Longitude `-122.7500`
- **B**: Latitude `+45.5100`, Longitude `-122.7500`
- **C**: Latitude `-45.3036`, Longitude `-122.4500`
- **D**: Latitude `-122.7500`, Longitude `-45.5100`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `45 + 30/60 + 36/3600 = 45.51`, negated for South (`-45.51`); `122 + 45/60 = 122.75`, negated for West (`-122.75`).

    - **Why B is incorrect**: South latitudes must carry a negative sign.
    - **Why C is incorrect**: Concatenating `.3036` forgets base-60 division (`60` minutes, `3600` seconds).
    - **Why D is incorrect**: Latitude lies in `[-90, +90]`; `-122.75` is an out-of-range latitude.

## 44. `M07-Q044` (GOSI-OBJ-03 | intermediate)

Why is calculating polygon square kilometers directly on raw `EPSG:3857` (Web Mercator) coordinates near latitude `60 deg N` a critical mathematical error?

- **A**: Web Mercator stretches scale by `sec(lat)` linearly and `sec^2(lat)` in area—at 60 degrees (`cos 60 = 0.5`), projected area inflates by a factor of `4x`, requiring equal-area or local UTM projection.
- **B**: EPSG:3857 excludes the Northern Hemisphere above 45 degrees.
- **C**: EPSG:3857 stores coordinates in radians rather than meters.
- **D**: UTM zones inflate area more than Web Mercator at the equator.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Conformal Web Mercator preserves local angles at the cost of extreme high-latitude area inflation (`1 / cos^2(60 deg) = 4`), breaking unprojected planar measurements.

    - **Why B is incorrect**: Web Mercator spans roughly +/-85.05 degrees latitude.
    - **Why C is incorrect**: Web Mercator expresses pseudo-meters on a spherical projection, not radians.
    - **Why D is incorrect**: Conformal UTM keeps local scale distortion under ~0.1% inside each 6-degree zone.

## 45. `M07-Q045` (GOSI-OBJ-03 | intermediate)

Determine the standard `UTM` zone number for a landmark located at longitude `12.50 deg E` (`+12.50`), latitude `41.90 deg N`.

- **A**: Zone `33N` (`floor((12.5 + 180) / 6) + 1 = 33`, Northern hemisphere)
- **B**: Zone `12N`
- **C**: Zone `31S`
- **D**: Zone `60N`

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Standard 6-degree UTM zone indexing gives `floor((12.5 + 180) / 6) + 1 = floor(32.083) + 1 = 33`, with Northern latitude assigning hemisphere `N` (`EPSG:32633`).

    - **Why B is incorrect**: 12N lies in the Western Hemisphere around `-111 deg W`.
    - **Why C is incorrect**: Zone 31 covers `0 to 6 deg E` and `S` applies only south of the equator.
    - **Why D is incorrect**: Zone 60 covers `174 to 180 deg E`.

## 46. `M07-Q046` (GOSI-OBJ-03 | intermediate)

What does `Haversine` distance compute between two geographic `(latitude, longitude)` pairs?

- **A**: Great-circle shortest surface distance along a spherical Earth model.
- **B**: Cartesian pixel distance in a JPEG image.
- **C**: Perceptual Hamming distance between two maps.
- **D**: Exact 3D building rooftop elevation difference.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    The Haversine formula resolves numerical precision issues for short arcs along a sphere, approximating geodesic surface separation cleanly.

    - **Why B is incorrect**: Euclidean pixel math ignores planetary curvature.
    - **Why C is incorrect**: Hamming distance counts differing binary bits, not spherical arcs.
    - **Why D is incorrect**: 2D lat/lon Haversine omits vertical terrain elevation.

## 47. `M07-Q047` (GOSI-OBJ-03 | advanced)

Why does combining `NAD27` coordinates directly onto a `WGS84` layer without datum transformation shift apparent positions by dozens of meters?

- **A**: Different geodetic datums anchor distinct ellipsoid models (`Clarke 1866` vs `WGS84`), creating regional coordinate datum shifts rather than minor rounding differences.
- **B**: NAD27 swaps latitude and longitude columns automatically.
- **C**: WGS84 measures elevation only in feet.
- **D**: GeoJSON forbids positive longitudes under NAD27.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    CRS metadata specifies both projection and underlying Earth ellipsoid datum; ignoring datum transformations (`PyProj`/`GDAL`) introduces systematic tens-to-hundreds-of-meters offset.

    - **Why B is incorrect**: Coordinate axis order is separate from ellipsoid datum shifts.
    - **Why C is incorrect**: SI meter units are standard across WGS84.
    - **Why D is incorrect**: GeoJSON standardizes on WGS84 exclusively by specification.

## 48. `M07-Q048` (GOSI-OBJ-03 | intermediate)

In a closed polygon validation step, what happens if an OSINT GeoJSON perimeter polygon lacks a closing coordinate equal to its starting vertex (`ring[0] != ring[-1]`) or contains self-intersecting edges?

- **A**: Topological queries such as point-in-polygon containment and area calculation fail or raise geometry validity errors until the boundary ring is closed and repaired.
- **B**: SQLite silently repairs self-intersections with EXIF data.
- **C**: Point-in-polygon tests simply return all global landmarks.
- **D**: UTM zones shift by one integer.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Valid OGC Simple Features polygons require closed exterior rings (`first == last`) and non-self-intersecting line segments before spatial predicates run reliably.

    - **Why B is incorrect**: Text/JSON validators or SQLite do not repair invalid GeoJSON topology automatically.
    - **Why C is incorrect**: Invalid shapes typically raise exceptions or yield corrupted winding parity.
    - **Why D is incorrect**: UTM zones depend on longitude, not ring closure.

## 49. `M07-Q049` (GOSI-OBJ-03 | intermediate)

Which OpenStreetMap feature extraction workflow safely evaluates environmental context—such as locating all municipal reservoirs within 2 km of a public park—without querying live unauthorized services?

- **A**: Load documented public-domain or ODbL-compliant OSM vector extracts/GeoJSON locally in QGIS/GeoPandas, reproject to a metric local UTM CRS, buffer 2,000 m, and intersect.
- **B**: Measure millimeter distances with a ruler over an unprojected phone screenshot.
- **C**: Compute buffer radii directly in `EPSG:4326` decimal degrees (`buffer(2000)`).
- **D**: Overwrite Sentinel-2 GeoTIFF bands with city names.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Buffering in meters requires an appropriate projected metric CRS (e.g., local UTM zone) over verified ODbL/open geospatial extracts.

    - **Why B is incorrect**: Screen ruler measurements ignore projection scale and cannot be audited reproducibly.
    - **Why C is incorrect**: `buffer(2000)` in `EPSG:4326` draws a 2,000-degree circle covering the entire globe repeatedly.
    - **Why D is incorrect**: Raster pixel reflectance arrays are distinct from vector attribute labels.

## 50. `M07-Q050` (GOSI-OBJ-03 | beginner)

What does `GeoPackage` (`.gpkg`) offer over legacy `ESRI Shapefile` (`.shp`) multi-file sets for distributing OSINT spatial deliverables?

- **A**: Single-file SQLite-backed storage supporting long attribute names, UTF-8 text, spatial indexing, and both vector and raster layers without 2 GB / 10-character field truncation limits.
- **B**: Embedded automated drone telemetry streaming.
- **C**: Mandatory proprietary SaaS licensing.
- **D**: Built-in JPEG perceptual hashing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    OGC GeoPackage replaces fragile `.shp/.shx/.dbf/.prj` sidecars with a single self-contained SQLite container.

    - **Why B is incorrect**: GeoPackage is an OGC storage container specification, not a live telemetry stream.
    - **Why C is incorrect**: GeoPackage is an open, royalty-free OGC standard supported by QGIS and GDAL.
    - **Why D is incorrect**: GeoPackage focuses on OGC spatial tables and tiles rather than perceptual image hashing.

## 51. `M07-Q051` (GOSI-OBJ-03 | intermediate)

In satellite remote sensing, a pixel shows `NIR = 0.72` and `Red = 0.12`. Compute the exact `NDVI` (`(NIR - Red) / (NIR + Red)`) and classify the likely surface cover.

- **A**: `NDVI = +0.714` -> dense healthy green vegetation
- **B**: `NDVI = -0.714` -> open clear water
- **C**: `NDVI = +0.100` -> bare asphalt
- **D**: `NDVI = +0.600` -> snow cover

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    `(0.72 - 0.12) / (0.72 + 0.12) = 0.60 / 0.84 = +0.7143`; strong NIR reflectance coupled with chlorophyll Red absorption typifies dense active vegetation.

    - **Why B is incorrect**: Water yields negative NDVI (`Red > NIR`), not `+0.714`.
    - **Why C is incorrect**: The arithmetic denominator is `0.84`, giving `0.714`, not `0.100`.
    - **Why D is incorrect**: `NDVI = +0.714` reflects healthy foliage whereas snow reflects strongly in visible bands too.

## 52. `M07-Q052` (GOSI-OBJ-03 | beginner)

What operational constraint makes Synthetic Aperture Radar (`SAR`, e.g., Sentinel-1 C-band) complementary to optical satellites (`Sentinel-2`) during flood or storm assessments?

- **A**: Active microwave radar penetrates heavy cloud cover and operates both day and night, capturing standing floodwater boundaries (specular dark backscatter) when optical sensors see only clouds.
- **B**: SAR captures full natural-color 4K video continuously.
- **C**: Optical sensors cannot measure RGB colors.
- **D**: SAR ignores surface water roughness entirely.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Cloud opacity blinds optical wavelengths during storms, while active radar penetrates clouds cleanly and mirrors off calm standing water.

    - **Why B is incorrect**: SAR measures microwave backscatter amplitude/phase rather than RGB video.
    - **Why C is incorrect**: Optical multispectral sensors routinely image Red/Green/Blue bands cleanly in clear skies.
    - **Why D is incorrect**: Water surface smoothness vs wind-roughened terrain drives dark vs bright SAR returns.

## 53. `M07-Q053` (GOSI-OBJ-03 | intermediate)

If Sentinel-2 Band 4 (Red) and Band 8 (NIR) have a `10 m` Ground Sample Distance (GSD), why can an analyst reliably map neighborhood warehouse construction and river flooding, yet NOT read license plates or count rooftop AC vents accurately?

- **A**: Each `10 m x 10 m` pixel averages the reflectance of a 100-square-meter ground footprint; objects far smaller than two pixels (Nyquist ~20 m) vanish into sub-pixel mixing.
- **B**: Sentinel-2 sensors point exclusively toward the oceans.
- **C**: NIR bands erase metallic vehicles mathematically.
- **D**: 10 m GSD means 10 megapixels per millimeter.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Medium-resolution civilian imagery excels at landscape/facility scale (~10 m/px) and multi-temporal change detection, not sub-meter object identification.

    - **Why B is incorrect**: Sentinel-2 covers global land and coastal zones systematically.
    - **Why C is incorrect**: Sub-pixel scale limit, not metal invisibility, prevents plate recognition.
    - **Why D is incorrect**: GSD measures real-world ground width spanned by a single image pixel.

## 54. `M07-Q054` (GOSI-OBJ-03 | advanced)

A summer-vs-winter vegetation delta shows `NDVI` dropping from `+0.68` in July to `+0.18` in December across a northern agricultural valley (`LAB-07-07` check). What alternative hypothesis MUST be tested before reporting deforestation or wildfire damage?

- **A**: Normal seasonal phenology (deciduous leaf drop, harvest cycles, snow/frost, or cloud contamination) rather than permanent clearing.
- **B**: GPS datum shift rotated the satellite backward.
- **C**: NDVI can only increase during winter.
- **D**: Sensor bit depth switched from 8-bit to 1-bit.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Inter-season comparisons confound natural phenology with land-use change; same-season multi-year baselines (July 2025 vs July 2026) and false-color/high-res visual checks isolate true clearing.

    - **Why B is incorrect**: Phenological spectral drops stem from biological leaf seasonality, not datum rotation.
    - **Why C is incorrect**: Dormant temperate foliage drops NIR reflectance markedly in winter.
    - **Why D is incorrect**: Sentinel-2 Level-2A reflectance products retain uniform radiometric quantization.

## 55. `M07-Q055` (GOSI-OBJ-03 | intermediate)

Which two Sentinel-2 spectral properties produce a negative `NDWI = (Green - NIR) / (Green + NIR)` over vegetated land while yielding positive values (`> 0`) over deep clear water?

- **A**: Clear liquid water absorbs Near-Infrared (`NIR`) almost completely while reflecting modest Green light (`Green > NIR`), whereas leaves reflect `NIR` intensely (`Green < NIR`).
- **B**: Water emits warm microwave radiation above 10 GHz.
- **C**: Soil reflects zero Green light.
- **D**: Vegetation lacks chlorophyll in the Green band.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    McFeeters NDWI leverages water's sharp NIR absorption vs green reflectance to separate floodwater or reservoirs from surrounding vegetation.

    - **Why B is incorrect**: Multispectral NDWI operates on passive reflected solar Green and NIR wavelengths, not microwave emission.
    - **Why C is incorrect**: Soil typically exhibits moderate broadband reflectance across both bands (~0 near zero NDWI).
    - **Why D is incorrect**: Healthy leaves actually peak slightly in Green vs Red/Blue, but NIR reflectance is ~4-8x stronger still.

## 56. `M07-Q056` (GOSI-OBJ-03 | intermediate)

When geolocating a photograph of a public civic square, why is correlating multiple independent structural invariants (roofline geometry, utility pole cross-arms, crosswalk striping, and street-level road angles) superior to relying on a single visible shop sign?

- **A**: Chains operate identically branded storefronts in dozens of cities, whereas multi-landmark geometric triangulation uniquely constrains camera position and line-of-sight.
- **B**: Shop signs are never visible in OpenStreetMap.
- **C**: Utility poles always embed exact UTM coordinates in paint.
- **D**: Structural triangles defeat JPEG quantization errors.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Franchise signage causes classic geolocation false leads; fixed civil geometry and multi-angle sightlines anchor candidate coordinates unambiguously.

    - **Why B is incorrect**: OSM records many commercial POI names, making duplicate brand names common.
    - **Why C is incorrect**: Pole tags use proprietary utility IDs, not universal UTM grids.
    - **Why D is incorrect**: Multi-clue spatial triangulation reduces false-match ambiguity, unrelated to JPEG DCT blocks.

## 57. `M07-Q057` (GOSI-OBJ-03 | intermediate)

On flat ground, a vertical monument post known to be `4.0 meters` tall casts a crisp shadow `4.0 meters` long pointing toward true North (`azimuth 0 deg`). What are the solar elevation angle and approximate local solar condition?

- **A**: Solar elevation `arctan(4.0 / 4.0) = 45.0 degrees`; Sun positioned due South (`azimuth 180 deg`), indicating solar noon on that date.
- **B**: Solar elevation `0 degrees`; sunset due North.
- **C**: Solar elevation `90 degrees`; midnight.
- **D**: Solar elevation `22.5 degrees`; sunrise due East.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Opposite shadow azimuth points `180 deg` away toward the South (solar noon in Northern mid-latitudes when shadow points North), and `arctan(height/length) = arctan(1) = 45 deg` elevation.

    - **Why B is incorrect**: At 0 degrees elevation on the horizon, shadow length approaches infinity.
    - **Why C is incorrect**: At 90 degrees directly overhead, vertical objects cast zero lateral shadow.
    - **Why D is incorrect**: Sunrise due East casts shadows toward the West (`270 deg`), not North.

## 58. `M07-Q058` (GOSI-OBJ-03 | advanced)

A video shows clear blue skies and long afternoon shadows across Harbor Plaza, allegedly filmed on `2026-06-15 at 13:15 UTC`. Cross-checking archived METAR aviation weather logs and local solar tables shows overcast storm conditions on June 15 and solar noon shadow azimuths mismatched by 55 degrees. What can the analyst conclude?

- **A**: Physical meteorology and solar shadow geometry refute the claimed capture timestamp; evaluate whether the footage was recorded on a clear afternoon on an adjacent date or earlier season.
- **B**: METAR stations routinely fabricate heavy rain storms.
- **C**: Shadows point differently depending on video frame rate.
- **D**: Claimed capture time takes priority over physical sunlight direction.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Unfalsifiable astronomical solar angles and archived meteorological logs provide strong refutation of mismatched capture-time claims while keeping open which clear day matches the observed shadows.

    - **Why B is incorrect**: Airport METAR observations are standardized historical physical records.
    - **Why C is incorrect**: Frame rate governs temporal sampling, not solar azimuth.
    - **Why D is incorrect**: Captions are unverified user claims; physical evidence constrains feasible windows.

## 59. `M07-Q059` (GOSI-OBJ-01 | advanced)

During a chronological verification audit (`07-18`), an investigator recovers three clues for an urban flood clip: (1) EXIF claims `2026-08-01`, (2) the background civic transit banner depicts a festival ending `2024-09-10`, and (3) Sentinel-2 historical archives show street inundation only on `2024-09-08`. Which evidence hierarchy governs the final report?

- **A**: Prioritize immutable physical scene landmarks (dated temporary banner + independent satellite inundation evidence) establishing likely September 2024 provenance while flagging editable EXIF as contradictory/unreliable.
- **B**: Average the two dates to report `2025-08-15`.
- **C**: Discard the festival banner because EXIF comes from a file header.
- **D**: Declare all three sources equally valid and refuse to summarize.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Independent physical/archival corroboration (dated real-world signage + orbital inundation imagery) outweighs easily overwritten file metadata.

    - **Why B is incorrect**: Averaging dates creates a fabricated third date supported by zero evidence.
    - **Why C is incorrect**: Editable file headers are weak provenance indicators compared to physical environmental features.
    - **Why D is incorrect**: Structured intelligence resolves contradictions via corroboration strength and reports confidence explicitly.

## 60. `M07-Q060` (GOSI-OBJ-01 | intermediate)

Before publishing a geolocation verification annex for a human-rights or public-interest report, why must the analyst audit exported artifacts (`GeoJSON`, cropped screenshots, PDFs) for residual workstation metadata and private civilian privacy?

- **A**: Exported screenshots and reports can leak analyst usernames/paths or expose bystanders and private residences unnecessarily outside authorized investigation scope.
- **B**: PDF viewers refuse to open files containing latitude fields.
- **C**: GeoJSON requires deleting all coordinate decimals before publication.
- **D**: Cleaning workstation metadata regenerates deleted EXIF GPS tags.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Publication OPSEC and minimization require redacting bystander PII/private properties and stripping analyst local paths/author tags from final deliverables.

    - **Why B is incorrect**: PDF viewers do not parse or restrict embedded coordinates.
    - **Why C is incorrect**: Public landmark verification retains documented coordinates while redacting sensitive civilian locations.
    - **Why D is incorrect**: Redaction permanently clears sensitive metadata rather than restoring anything.

