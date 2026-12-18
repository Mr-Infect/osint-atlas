# INFO-INT Specialization Assessment (Disinformation and Multimedia Intelligence)

Total verified original practice questions: **30**.
Run interactively via CLI: `.venv/bin/osint-exam --module SPEC-INFO-INT --count 10`.

## 1. `SPEC-INFO-INT-Q001` (SPEC-INFO-INT | beginner)

[INFO-INT Foundation #1] What distinguishes Misinformation, Disinformation, and Malinformation?

- **A**: False without deliberate harm intent (Mis), knowingly false created to deceive (Dis), and genuine private/contextual truth weaponized to harm (Mal).
- **B**: Encrypted Tor traffic vs HTTP plaintext.
- **C**: JPG lossy quantization vs PNG lossless DEFLATE.
- **D**: UTXO transaction inputs vs Ethereum gas fees.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): False without deliberate harm intent (Mis), knowingly false created to deceive (Dis), and genuine private/contextual truth weaponized to harm (Mal). [INFOINT-01].

    - **Why B is incorrect**: Incorrect: 'Encrypted Tor traffic vs HTTP plaintext.' conflicts with INFO-INT standards (INFOINT-01).
    - **Why C is incorrect**: Incorrect: 'JPG lossy quantization vs PNG lossless DEFLATE.' conflicts with INFO-INT standards (INFOINT-01).
    - **Why D is incorrect**: Incorrect: 'UTXO transaction inputs vs Ethereum gas fees.' conflicts with INFO-INT standards (INFOINT-01).

## 2. `SPEC-INFO-INT-Q002` (SPEC-INFO-INT | beginner)

[INFO-INT Foundation #2] Why can twenty articles across independent-looking news blogs fail circular reporting checks?

- **A**: HTTP servers cache identical ETags for 24 hours.
- **B**: All twenty syndicate or paraphrase a single unverified origin (`root_origin_id`), magnifying one assertion without independent evidence.
- **C**: Every newsroom uses identical BPE tokenizers.
- **D**: Perceptual hashes ignore image cropping completely.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): All twenty syndicate or paraphrase a single unverified origin (`root_origin_id`), magnifying one assertion without independent evidence. [INFOINT-02].

    - **Why A is incorrect**: Incorrect: 'HTTP servers cache identical ETags for 24 hours.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why C is incorrect**: Incorrect: 'Every newsroom uses identical BPE tokenizers.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why D is incorrect**: Incorrect: 'Perceptual hashes ignore image cropping completely.' conflicts with INFO-INT standards (INFOINT-02).

## 3. `SPEC-INFO-INT-Q003` (SPEC-INFO-INT | beginner)

[INFO-INT Foundation #3] Why are temporal spike detection and copy-paste similarity alone insufficient to prove state-backed coordinated inauthentic behavior?

- **A**: Centrality scores inside NetworkX prove malicious human intent mathematically.
- **B**: High degree centrality always identifies botnet operators.
- **C**: Organic breaking disasters, fan campaigns, and automated wire-syndication feeds also exhibit sudden bursty posting and identical hashtags.
- **D**: Temporal correlation automatically overrides source provenance.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Organic breaking disasters, fan campaigns, and automated wire-syndication feeds also exhibit sudden bursty posting and identical hashtags. [INFOINT-03].

    - **Why A is incorrect**: Incorrect: 'Centrality scores inside NetworkX prove malicious human intent mathematically.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why B is incorrect**: Incorrect: 'High degree centrality always identifies botnet operators.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why D is incorrect**: Incorrect: 'Temporal correlation automatically overrides source provenance.' conflicts with INFO-INT standards (INFOINT-03).

## 4. `SPEC-INFO-INT-Q004` (SPEC-INFO-INT | beginner)

[INFO-INT Foundation #4] How does perceptual image hashing (`dhash`/`phash` Hamming distance) handle compressed reposts better than cryptographic SHA-256?

- **A**: Perceptual hashes authenticate legal chain of custody cryptographically.
- **B**: SHA-256 tolerates 50% crop modifications cleanly.
- **C**: Hamming distance measures text readability.
- **D**: Small JPEG recompression or resizing flips binary SHA-256 completely (`avalanche effect`), whereas perceptual hashes preserve visual structure similarity.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Small JPEG recompression or resizing flips binary SHA-256 completely (`avalanche effect`), whereas perceptual hashes preserve visual structure similarity. [INFOINT-04].

    - **Why A is incorrect**: Incorrect: 'Perceptual hashes authenticate legal chain of custody cryptographically.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why B is incorrect**: Incorrect: 'SHA-256 tolerates 50% crop modifications cleanly.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why C is incorrect**: Incorrect: 'Hamming distance measures text readability.' conflicts with INFO-INT standards (INFOINT-04).

## 5. `SPEC-INFO-INT-Q005` (SPEC-INFO-INT | beginner)

[INFO-INT Foundation #5] If an archived image lacks C2PA Content Credentials, what valid conclusion follows?

- **A**: Zero cryptographic provenance metadata was present or survived platform stripping — it does NOT prove the media is AI-generated or fake.
- **B**: The image is guaranteed deepfake manipulation.
- **C**: The camera manufacturer hacked the archive.
- **D**: JPEG compression artifacts prove intentional forgery.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Zero cryptographic provenance metadata was present or survived platform stripping — it does NOT prove the media is AI-generated or fake. [INFOINT-05].

    - **Why B is incorrect**: Incorrect: 'The image is guaranteed deepfake manipulation.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why C is incorrect**: Incorrect: 'The camera manufacturer hacked the archive.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why D is incorrect**: Incorrect: 'JPEG compression artifacts prove intentional forgery.' conflicts with INFO-INT standards (INFOINT-05).

## 6. `SPEC-INFO-INT-Q006` (SPEC-INFO-INT | beginner)

[INFO-INT Foundation #6] Why do automated AI deepfake detectors suffer high false-positive rates on heavily compressed social videos?

- **A**: Compressed videos erase all audio sample rates.
- **B**: Aggressive platform bitrate re-encoding and sharpening mimic synthetic neural textures absent clear calibration thresholds.
- **C**: C2PA signatures break lossless PNG decompression.
- **D**: Transformers ignore audio spectrograms.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Aggressive platform bitrate re-encoding and sharpening mimic synthetic neural textures absent clear calibration thresholds. [INFOINT-05].

    - **Why A is incorrect**: Incorrect: 'Compressed videos erase all audio sample rates.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why C is incorrect**: Incorrect: 'C2PA signatures break lossless PNG decompression.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why D is incorrect**: Incorrect: 'Transformers ignore audio spectrograms.' conflicts with INFO-INT standards (INFOINT-05).

## 7. `SPEC-INFO-INT-Q007` (SPEC-INFO-INT | intermediate)

[INFO-INT Technical #7] Analyzing telemetry for `INFOINT-06`: what ethical boundary prevents weaponization of OSINT-ATLAS `INFO-INT` tools?

- **A**: Banning social graph betweenness calculations.
- **B**: Hiding contradictory source provenance in reports.
- **C**: Strict analytical focus on narrative provenance/verification; zero tools for building influence campaigns, astroturfing, or political targeting.
- **D**: Forbidding perceptual image hashing on synthetic avatars.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Strict analytical focus on narrative provenance/verification; zero tools for building influence campaigns, astroturfing, or political targeting. [INFOINT-06].

    - **Why A is incorrect**: Incorrect: 'Banning social graph betweenness calculations.' conflicts with INFO-INT standards (INFOINT-06).
    - **Why B is incorrect**: Incorrect: 'Hiding contradictory source provenance in reports.' conflicts with INFO-INT standards (INFOINT-06).
    - **Why D is incorrect**: Incorrect: 'Forbidding perceptual image hashing on synthetic avatars.' conflicts with INFO-INT standards (INFOINT-06).

## 8. `SPEC-INFO-INT-Q008` (SPEC-INFO-INT | intermediate)

[INFO-INT Technical #8] Analyzing telemetry for `INFOINT-02`: which existing OSINT-ATLAS metric flags syndicated amplification masquerading as multi-source consensus?

- **A**: UTXO `cluster_ambiguity_flag`.
- **B**: CVSS base exploitability vector.
- **C**: UTM northern hemisphere zone index.
- **D**: `evaluate_source_records` shared `root_origin_id` check + `source_eval` circularity warning.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): `evaluate_source_records` shared `root_origin_id` check + `source_eval` circularity warning. [INFOINT-02].

    - **Why A is incorrect**: Incorrect: 'UTXO `cluster_ambiguity_flag`.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why B is incorrect**: Incorrect: 'CVSS base exploitability vector.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why C is incorrect**: Incorrect: 'UTM northern hemisphere zone index.' conflicts with INFO-INT standards (INFOINT-02).

## 9. `SPEC-INFO-INT-Q009` (SPEC-INFO-INT | intermediate)

[INFO-INT Technical #9] Analyzing telemetry for `INFOINT-04`: in video authentication workflows (`osint-video`), why inspect keyframe intervals alongside weather and shadow alignment?

- **A**: Detect whether clipped clips were spliced out of chronological order or falsely attributed to another date/event.
- **B**: FFprobe extracts hidden bank account strings.
- **C**: Keyframes guarantee genuine witness narration.
- **D**: Bitrate variations prove political sponsorship.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Detect whether clipped clips were spliced out of chronological order or falsely attributed to another date/event. [INFOINT-04].

    - **Why B is incorrect**: Incorrect: 'FFprobe extracts hidden bank account strings.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why C is incorrect**: Incorrect: 'Keyframes guarantee genuine witness narration.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why D is incorrect**: Incorrect: 'Bitrate variations prove political sponsorship.' conflicts with INFO-INT standards (INFOINT-04).

## 10. `SPEC-INFO-INT-Q010` (SPEC-INFO-INT | intermediate)

[INFO-INT Technical #10] Analyzing telemetry for `INFOINT-03`: why explain that high NetworkX betweenness centrality does not prove orchestration leadership?

- **A**: NetworkX computes random coordinates per run.
- **B**: High centrality often marks benign news aggregators, active moderators, or popular topic hubs bridging communities passively.
- **C**: Betweenness counts character length per username.
- **D**: Graphs omit temporal edges cleanly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): High centrality often marks benign news aggregators, active moderators, or popular topic hubs bridging communities passively. [INFOINT-03].

    - **Why A is incorrect**: Incorrect: 'NetworkX computes random coordinates per run.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why C is incorrect**: Incorrect: 'Betweenness counts character length per username.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why D is incorrect**: Incorrect: 'Graphs omit temporal edges cleanly.' conflicts with INFO-INT standards (INFOINT-03).

## 11. `SPEC-INFO-INT-Q011` (SPEC-INFO-INT | intermediate)

[INFO-INT Technical #11] Analyzing telemetry for `INFOINT-01`: what distinguishes Misinformation, Disinformation, and Malinformation?

- **A**: Encrypted Tor traffic vs HTTP plaintext.
- **B**: JPG lossy quantization vs PNG lossless DEFLATE.
- **C**: False without deliberate harm intent (Mis), knowingly false created to deceive (Dis), and genuine private/contextual truth weaponized to harm (Mal).
- **D**: UTXO transaction inputs vs Ethereum gas fees.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): False without deliberate harm intent (Mis), knowingly false created to deceive (Dis), and genuine private/contextual truth weaponized to harm (Mal). [INFOINT-01].

    - **Why A is incorrect**: Incorrect: 'Encrypted Tor traffic vs HTTP plaintext.' conflicts with INFO-INT standards (INFOINT-01).
    - **Why B is incorrect**: Incorrect: 'JPG lossy quantization vs PNG lossless DEFLATE.' conflicts with INFO-INT standards (INFOINT-01).
    - **Why D is incorrect**: Incorrect: 'UTXO transaction inputs vs Ethereum gas fees.' conflicts with INFO-INT standards (INFOINT-01).

## 12. `SPEC-INFO-INT-Q012` (SPEC-INFO-INT | intermediate)

[INFO-INT Technical #12] Analyzing telemetry for `INFOINT-02`: why can twenty articles across independent-looking news blogs fail circular reporting checks?

- **A**: HTTP servers cache identical ETags for 24 hours.
- **B**: Every newsroom uses identical BPE tokenizers.
- **C**: Perceptual hashes ignore image cropping completely.
- **D**: All twenty syndicate or paraphrase a single unverified origin (`root_origin_id`), magnifying one assertion without independent evidence.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): All twenty syndicate or paraphrase a single unverified origin (`root_origin_id`), magnifying one assertion without independent evidence. [INFOINT-02].

    - **Why A is incorrect**: Incorrect: 'HTTP servers cache identical ETags for 24 hours.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why B is incorrect**: Incorrect: 'Every newsroom uses identical BPE tokenizers.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why C is incorrect**: Incorrect: 'Perceptual hashes ignore image cropping completely.' conflicts with INFO-INT standards (INFOINT-02).

## 13. `SPEC-INFO-INT-Q013` (SPEC-INFO-INT | intermediate)

[INFO-INT Technical #13] Analyzing telemetry for `INFOINT-03`: why are temporal spike detection and copy-paste similarity alone insufficient to prove state-backed coordinated inauthentic behavior?

- **A**: Organic breaking disasters, fan campaigns, and automated wire-syndication feeds also exhibit sudden bursty posting and identical hashtags.
- **B**: Centrality scores inside NetworkX prove malicious human intent mathematically.
- **C**: High degree centrality always identifies botnet operators.
- **D**: Temporal correlation automatically overrides source provenance.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Organic breaking disasters, fan campaigns, and automated wire-syndication feeds also exhibit sudden bursty posting and identical hashtags. [INFOINT-03].

    - **Why B is incorrect**: Incorrect: 'Centrality scores inside NetworkX prove malicious human intent mathematically.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why C is incorrect**: Incorrect: 'High degree centrality always identifies botnet operators.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why D is incorrect**: Incorrect: 'Temporal correlation automatically overrides source provenance.' conflicts with INFO-INT standards (INFOINT-03).

## 14. `SPEC-INFO-INT-Q014` (SPEC-INFO-INT | intermediate)

[INFO-INT Technical #14] Analyzing telemetry for `INFOINT-04`: how does perceptual image hashing (`dhash`/`phash` Hamming distance) handle compressed reposts better than cryptographic SHA-256?

- **A**: Perceptual hashes authenticate legal chain of custody cryptographically.
- **B**: Small JPEG recompression or resizing flips binary SHA-256 completely (`avalanche effect`), whereas perceptual hashes preserve visual structure similarity.
- **C**: SHA-256 tolerates 50% crop modifications cleanly.
- **D**: Hamming distance measures text readability.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Small JPEG recompression or resizing flips binary SHA-256 completely (`avalanche effect`), whereas perceptual hashes preserve visual structure similarity. [INFOINT-04].

    - **Why A is incorrect**: Incorrect: 'Perceptual hashes authenticate legal chain of custody cryptographically.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why C is incorrect**: Incorrect: 'SHA-256 tolerates 50% crop modifications cleanly.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why D is incorrect**: Incorrect: 'Hamming distance measures text readability.' conflicts with INFO-INT standards (INFOINT-04).

## 15. `SPEC-INFO-INT-Q015` (SPEC-INFO-INT | intermediate)

[INFO-INT Technical #15] Analyzing telemetry for `INFOINT-05`: if an archived image lacks C2PA Content Credentials, what valid conclusion follows?

- **A**: The image is guaranteed deepfake manipulation.
- **B**: The camera manufacturer hacked the archive.
- **C**: Zero cryptographic provenance metadata was present or survived platform stripping — it does NOT prove the media is AI-generated or fake.
- **D**: JPEG compression artifacts prove intentional forgery.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Zero cryptographic provenance metadata was present or survived platform stripping — it does NOT prove the media is AI-generated or fake. [INFOINT-05].

    - **Why A is incorrect**: Incorrect: 'The image is guaranteed deepfake manipulation.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why B is incorrect**: Incorrect: 'The camera manufacturer hacked the archive.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why D is incorrect**: Incorrect: 'JPEG compression artifacts prove intentional forgery.' conflicts with INFO-INT standards (INFOINT-05).

## 16. `SPEC-INFO-INT-Q016` (SPEC-INFO-INT | intermediate)

[INFO-INT Case Scenario #16] During a live fictional audit referencing `INFOINT-05`: why do automated AI deepfake detectors suffer high false-positive rates on heavily compressed social videos?

- **A**: Compressed videos erase all audio sample rates.
- **B**: C2PA signatures break lossless PNG decompression.
- **C**: Transformers ignore audio spectrograms.
- **D**: Aggressive platform bitrate re-encoding and sharpening mimic synthetic neural textures absent clear calibration thresholds.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Aggressive platform bitrate re-encoding and sharpening mimic synthetic neural textures absent clear calibration thresholds. [INFOINT-05].

    - **Why A is incorrect**: Incorrect: 'Compressed videos erase all audio sample rates.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why B is incorrect**: Incorrect: 'C2PA signatures break lossless PNG decompression.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why C is incorrect**: Incorrect: 'Transformers ignore audio spectrograms.' conflicts with INFO-INT standards (INFOINT-05).

## 17. `SPEC-INFO-INT-Q017` (SPEC-INFO-INT | intermediate)

[INFO-INT Case Scenario #17] During a live fictional audit referencing `INFOINT-06`: what ethical boundary prevents weaponization of OSINT-ATLAS `INFO-INT` tools?

- **A**: Strict analytical focus on narrative provenance/verification; zero tools for building influence campaigns, astroturfing, or political targeting.
- **B**: Banning social graph betweenness calculations.
- **C**: Hiding contradictory source provenance in reports.
- **D**: Forbidding perceptual image hashing on synthetic avatars.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Strict analytical focus on narrative provenance/verification; zero tools for building influence campaigns, astroturfing, or political targeting. [INFOINT-06].

    - **Why B is incorrect**: Incorrect: 'Banning social graph betweenness calculations.' conflicts with INFO-INT standards (INFOINT-06).
    - **Why C is incorrect**: Incorrect: 'Hiding contradictory source provenance in reports.' conflicts with INFO-INT standards (INFOINT-06).
    - **Why D is incorrect**: Incorrect: 'Forbidding perceptual image hashing on synthetic avatars.' conflicts with INFO-INT standards (INFOINT-06).

## 18. `SPEC-INFO-INT-Q018` (SPEC-INFO-INT | intermediate)

[INFO-INT Case Scenario #18] During a live fictional audit referencing `INFOINT-02`: which existing OSINT-ATLAS metric flags syndicated amplification masquerading as multi-source consensus?

- **A**: UTXO `cluster_ambiguity_flag`.
- **B**: `evaluate_source_records` shared `root_origin_id` check + `source_eval` circularity warning.
- **C**: CVSS base exploitability vector.
- **D**: UTM northern hemisphere zone index.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): `evaluate_source_records` shared `root_origin_id` check + `source_eval` circularity warning. [INFOINT-02].

    - **Why A is incorrect**: Incorrect: 'UTXO `cluster_ambiguity_flag`.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why C is incorrect**: Incorrect: 'CVSS base exploitability vector.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why D is incorrect**: Incorrect: 'UTM northern hemisphere zone index.' conflicts with INFO-INT standards (INFOINT-02).

## 19. `SPEC-INFO-INT-Q019` (SPEC-INFO-INT | intermediate)

[INFO-INT Case Scenario #19] During a live fictional audit referencing `INFOINT-04`: in video authentication workflows (`osint-video`), why inspect keyframe intervals alongside weather and shadow alignment?

- **A**: FFprobe extracts hidden bank account strings.
- **B**: Keyframes guarantee genuine witness narration.
- **C**: Detect whether clipped clips were spliced out of chronological order or falsely attributed to another date/event.
- **D**: Bitrate variations prove political sponsorship.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Detect whether clipped clips were spliced out of chronological order or falsely attributed to another date/event. [INFOINT-04].

    - **Why A is incorrect**: Incorrect: 'FFprobe extracts hidden bank account strings.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why B is incorrect**: Incorrect: 'Keyframes guarantee genuine witness narration.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why D is incorrect**: Incorrect: 'Bitrate variations prove political sponsorship.' conflicts with INFO-INT standards (INFOINT-04).

## 20. `SPEC-INFO-INT-Q020` (SPEC-INFO-INT | intermediate)

[INFO-INT Case Scenario #20] During a live fictional audit referencing `INFOINT-03`: why explain that high NetworkX betweenness centrality does not prove orchestration leadership?

- **A**: NetworkX computes random coordinates per run.
- **B**: Betweenness counts character length per username.
- **C**: Graphs omit temporal edges cleanly.
- **D**: High centrality often marks benign news aggregators, active moderators, or popular topic hubs bridging communities passively.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): High centrality often marks benign news aggregators, active moderators, or popular topic hubs bridging communities passively. [INFOINT-03].

    - **Why A is incorrect**: Incorrect: 'NetworkX computes random coordinates per run.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why B is incorrect**: Incorrect: 'Betweenness counts character length per username.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why C is incorrect**: Incorrect: 'Graphs omit temporal edges cleanly.' conflicts with INFO-INT standards (INFOINT-03).

## 21. `SPEC-INFO-INT-Q021` (SPEC-INFO-INT | intermediate)

[INFO-INT Case Scenario #21] During a live fictional audit referencing `INFOINT-01`: what distinguishes Misinformation, Disinformation, and Malinformation?

- **A**: False without deliberate harm intent (Mis), knowingly false created to deceive (Dis), and genuine private/contextual truth weaponized to harm (Mal).
- **B**: Encrypted Tor traffic vs HTTP plaintext.
- **C**: JPG lossy quantization vs PNG lossless DEFLATE.
- **D**: UTXO transaction inputs vs Ethereum gas fees.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): False without deliberate harm intent (Mis), knowingly false created to deceive (Dis), and genuine private/contextual truth weaponized to harm (Mal). [INFOINT-01].

    - **Why B is incorrect**: Incorrect: 'Encrypted Tor traffic vs HTTP plaintext.' conflicts with INFO-INT standards (INFOINT-01).
    - **Why C is incorrect**: Incorrect: 'JPG lossy quantization vs PNG lossless DEFLATE.' conflicts with INFO-INT standards (INFOINT-01).
    - **Why D is incorrect**: Incorrect: 'UTXO transaction inputs vs Ethereum gas fees.' conflicts with INFO-INT standards (INFOINT-01).

## 22. `SPEC-INFO-INT-Q022` (SPEC-INFO-INT | intermediate)

[INFO-INT Case Scenario #22] During a live fictional audit referencing `INFOINT-02`: why can twenty articles across independent-looking news blogs fail circular reporting checks?

- **A**: HTTP servers cache identical ETags for 24 hours.
- **B**: All twenty syndicate or paraphrase a single unverified origin (`root_origin_id`), magnifying one assertion without independent evidence.
- **C**: Every newsroom uses identical BPE tokenizers.
- **D**: Perceptual hashes ignore image cropping completely.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): All twenty syndicate or paraphrase a single unverified origin (`root_origin_id`), magnifying one assertion without independent evidence. [INFOINT-02].

    - **Why A is incorrect**: Incorrect: 'HTTP servers cache identical ETags for 24 hours.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why C is incorrect**: Incorrect: 'Every newsroom uses identical BPE tokenizers.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why D is incorrect**: Incorrect: 'Perceptual hashes ignore image cropping completely.' conflicts with INFO-INT standards (INFOINT-02).

## 23. `SPEC-INFO-INT-Q023` (SPEC-INFO-INT | intermediate)

[INFO-INT Case Scenario #23] During a live fictional audit referencing `INFOINT-03`: why are temporal spike detection and copy-paste similarity alone insufficient to prove state-backed coordinated inauthentic behavior?

- **A**: Centrality scores inside NetworkX prove malicious human intent mathematically.
- **B**: High degree centrality always identifies botnet operators.
- **C**: Organic breaking disasters, fan campaigns, and automated wire-syndication feeds also exhibit sudden bursty posting and identical hashtags.
- **D**: Temporal correlation automatically overrides source provenance.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Organic breaking disasters, fan campaigns, and automated wire-syndication feeds also exhibit sudden bursty posting and identical hashtags. [INFOINT-03].

    - **Why A is incorrect**: Incorrect: 'Centrality scores inside NetworkX prove malicious human intent mathematically.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why B is incorrect**: Incorrect: 'High degree centrality always identifies botnet operators.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why D is incorrect**: Incorrect: 'Temporal correlation automatically overrides source provenance.' conflicts with INFO-INT standards (INFOINT-03).

## 24. `SPEC-INFO-INT-Q024` (SPEC-INFO-INT | intermediate)

[INFO-INT Case Scenario #24] During a live fictional audit referencing `INFOINT-04`: how does perceptual image hashing (`dhash`/`phash` Hamming distance) handle compressed reposts better than cryptographic SHA-256?

- **A**: Perceptual hashes authenticate legal chain of custody cryptographically.
- **B**: SHA-256 tolerates 50% crop modifications cleanly.
- **C**: Hamming distance measures text readability.
- **D**: Small JPEG recompression or resizing flips binary SHA-256 completely (`avalanche effect`), whereas perceptual hashes preserve visual structure similarity.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Small JPEG recompression or resizing flips binary SHA-256 completely (`avalanche effect`), whereas perceptual hashes preserve visual structure similarity. [INFOINT-04].

    - **Why A is incorrect**: Incorrect: 'Perceptual hashes authenticate legal chain of custody cryptographically.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why B is incorrect**: Incorrect: 'SHA-256 tolerates 50% crop modifications cleanly.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why C is incorrect**: Incorrect: 'Hamming distance measures text readability.' conflicts with INFO-INT standards (INFOINT-04).

## 25. `SPEC-INFO-INT-Q025` (SPEC-INFO-INT | advanced)

[INFO-INT Advanced Judgment #25] Resolving ambiguous evidence under `INFOINT-05`: if an archived image lacks C2PA Content Credentials, what valid conclusion follows?

- **A**: Zero cryptographic provenance metadata was present or survived platform stripping — it does NOT prove the media is AI-generated or fake.
- **B**: The image is guaranteed deepfake manipulation.
- **C**: The camera manufacturer hacked the archive.
- **D**: JPEG compression artifacts prove intentional forgery.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Zero cryptographic provenance metadata was present or survived platform stripping — it does NOT prove the media is AI-generated or fake. [INFOINT-05].

    - **Why B is incorrect**: Incorrect: 'The image is guaranteed deepfake manipulation.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why C is incorrect**: Incorrect: 'The camera manufacturer hacked the archive.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why D is incorrect**: Incorrect: 'JPEG compression artifacts prove intentional forgery.' conflicts with INFO-INT standards (INFOINT-05).

## 26. `SPEC-INFO-INT-Q026` (SPEC-INFO-INT | advanced)

[INFO-INT Advanced Judgment #26] Resolving ambiguous evidence under `INFOINT-05`: why do automated AI deepfake detectors suffer high false-positive rates on heavily compressed social videos?

- **A**: Compressed videos erase all audio sample rates.
- **B**: Aggressive platform bitrate re-encoding and sharpening mimic synthetic neural textures absent clear calibration thresholds.
- **C**: C2PA signatures break lossless PNG decompression.
- **D**: Transformers ignore audio spectrograms.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Aggressive platform bitrate re-encoding and sharpening mimic synthetic neural textures absent clear calibration thresholds. [INFOINT-05].

    - **Why A is incorrect**: Incorrect: 'Compressed videos erase all audio sample rates.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why C is incorrect**: Incorrect: 'C2PA signatures break lossless PNG decompression.' conflicts with INFO-INT standards (INFOINT-05).
    - **Why D is incorrect**: Incorrect: 'Transformers ignore audio spectrograms.' conflicts with INFO-INT standards (INFOINT-05).

## 27. `SPEC-INFO-INT-Q027` (SPEC-INFO-INT | advanced)

[INFO-INT Advanced Judgment #27] Resolving ambiguous evidence under `INFOINT-06`: what ethical boundary prevents weaponization of OSINT-ATLAS `INFO-INT` tools?

- **A**: Banning social graph betweenness calculations.
- **B**: Hiding contradictory source provenance in reports.
- **C**: Strict analytical focus on narrative provenance/verification; zero tools for building influence campaigns, astroturfing, or political targeting.
- **D**: Forbidding perceptual image hashing on synthetic avatars.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Strict analytical focus on narrative provenance/verification; zero tools for building influence campaigns, astroturfing, or political targeting. [INFOINT-06].

    - **Why A is incorrect**: Incorrect: 'Banning social graph betweenness calculations.' conflicts with INFO-INT standards (INFOINT-06).
    - **Why B is incorrect**: Incorrect: 'Hiding contradictory source provenance in reports.' conflicts with INFO-INT standards (INFOINT-06).
    - **Why D is incorrect**: Incorrect: 'Forbidding perceptual image hashing on synthetic avatars.' conflicts with INFO-INT standards (INFOINT-06).

## 28. `SPEC-INFO-INT-Q028` (SPEC-INFO-INT | advanced)

[INFO-INT Advanced Judgment #28] Resolving ambiguous evidence under `INFOINT-02`: which existing OSINT-ATLAS metric flags syndicated amplification masquerading as multi-source consensus?

- **A**: UTXO `cluster_ambiguity_flag`.
- **B**: CVSS base exploitability vector.
- **C**: UTM northern hemisphere zone index.
- **D**: `evaluate_source_records` shared `root_origin_id` check + `source_eval` circularity warning.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): `evaluate_source_records` shared `root_origin_id` check + `source_eval` circularity warning. [INFOINT-02].

    - **Why A is incorrect**: Incorrect: 'UTXO `cluster_ambiguity_flag`.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why B is incorrect**: Incorrect: 'CVSS base exploitability vector.' conflicts with INFO-INT standards (INFOINT-02).
    - **Why C is incorrect**: Incorrect: 'UTM northern hemisphere zone index.' conflicts with INFO-INT standards (INFOINT-02).

## 29. `SPEC-INFO-INT-Q029` (SPEC-INFO-INT | advanced)

[INFO-INT Advanced Judgment #29] Resolving ambiguous evidence under `INFOINT-04`: in video authentication workflows (`osint-video`), why inspect keyframe intervals alongside weather and shadow alignment?

- **A**: Detect whether clipped clips were spliced out of chronological order or falsely attributed to another date/event.
- **B**: FFprobe extracts hidden bank account strings.
- **C**: Keyframes guarantee genuine witness narration.
- **D**: Bitrate variations prove political sponsorship.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Detect whether clipped clips were spliced out of chronological order or falsely attributed to another date/event. [INFOINT-04].

    - **Why B is incorrect**: Incorrect: 'FFprobe extracts hidden bank account strings.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why C is incorrect**: Incorrect: 'Keyframes guarantee genuine witness narration.' conflicts with INFO-INT standards (INFOINT-04).
    - **Why D is incorrect**: Incorrect: 'Bitrate variations prove political sponsorship.' conflicts with INFO-INT standards (INFOINT-04).

## 30. `SPEC-INFO-INT-Q030` (SPEC-INFO-INT | advanced)

[INFO-INT Advanced Judgment #30] Resolving ambiguous evidence under `INFOINT-03`: why explain that high NetworkX betweenness centrality does not prove orchestration leadership?

- **A**: NetworkX computes random coordinates per run.
- **B**: High centrality often marks benign news aggregators, active moderators, or popular topic hubs bridging communities passively.
- **C**: Betweenness counts character length per username.
- **D**: Graphs omit temporal edges cleanly.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): High centrality often marks benign news aggregators, active moderators, or popular topic hubs bridging communities passively. [INFOINT-03].

    - **Why A is incorrect**: Incorrect: 'NetworkX computes random coordinates per run.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why C is incorrect**: Incorrect: 'Betweenness counts character length per username.' conflicts with INFO-INT standards (INFOINT-03).
    - **Why D is incorrect**: Incorrect: 'Graphs omit temporal edges cleanly.' conflicts with INFO-INT standards (INFOINT-03).

