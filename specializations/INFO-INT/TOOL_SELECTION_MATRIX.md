# INFO-INT Tool Selection Framework

See centralized catalog at [../TOOL_CATALOG.md](../TOOL_CATALOG.md).

| Ecosystem Tool | Purpose | License / Tier | Offline Alternative Inside `.venv` |
|---|---|---|---|
| `narrative_analyzer.py` & `source_eval.py` | Origin Tracing & Circular Dependency Graph | MIT / Local | Offline synthetic JSON social & source datasets |
| `perceptual_hash.py` & `image_dup_detector.py` | Recompressed Media Duplicate Triage | MIT / Local | Pure-Python dhash/phash Hamming math |
| C2PA Verification Spec / FFprobe / Whisper | Content Credentials & A/V Streams | Spec / OSS | Offline fixture checks with uncertainty tags |
| NetworkX / Gephi | Synthetic Social Community Topology | BSD / GPL | `social_graph_analyzer.py` |
