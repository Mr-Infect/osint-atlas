# Tool Guide: C2PA Content Credentials (`c2patool`)

- **Official Documentation:** https://opensource.contentauthenticity.org/
- **Repository / License:** https://github.com/contentauth/c2pa-rs (`MIT OR Apache-2.0`; Spec `CC BY 4.0`) | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** Module 06 (`06-12`), Module 07 (`Image Provenance`)

## 1. Purpose & Internal Working Principles
`c2patool` inspects and validates **JUMBF** (*JPEG Universal Metadata Box Format*) Content Credentials embedded in images, video, or audio files. Each C2PA manifest chain cryptographically signs:
- **Claim Generator**: Camera hardware or editing/generative software (`Adobe Firefly`, `Leica M11-P`, `OpenAI`).
- **Assertions**: Capture actions, edit history (`c2pa.cropped`, `c2pa.ai_generated`), and `SHA-256` hard bindings over media pixels so tampering invalidates signatures immediately!

## 2. Practical Verification Workflow (`Local processing`)
```bash
# Command Type: Local processing (syntax pattern; install optional binary from official C2PA releases)
# c2patool suspicious_image.jpg --info
# Expected JSON shows "validation_state": "Valid" (chain intact) or "Invalid" (hash/signature broken!)
```

## 3. Crucial Analytical Misconceptions & When NOT to Rely Alone
- **Missing Manifest != Proof of AI or Forgery**: Most legacy cameras and major social platforms **strip JUMBF manifests on upload/recompression**, so absence of C2PA proves zero malice.
- **Valid Manifest != Honest Reality Caption**: A real camera with valid C2PA from `2023` in City A still turns into disinformation if someone captions it `"Breaking explosion in City B today"` (`06-11` miscaptioned authentic media!).
