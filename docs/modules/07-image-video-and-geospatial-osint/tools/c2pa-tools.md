# Tool Guide: C2PA Content Credentials (`c2patool`)

- **Official Documentation:** https://opensource.contentauthenticity.org/ | **Cross-Reference:** See [Module 06 C2PA Guide](../../06-social-media-intelligence/tools/c2pa-tools.md)
- **License:** `MIT OR Apache-2.0` (`c2pa-rs` / `c2patool`); Specification `CC BY 4.0` | **Last Verified:** `2026-12-17`
- **Associated Module & Labs:** `07-11`, `LAB-07-03`

## 1. Verification Logic in Multimedia Investigations
`c2patool` parses JUMBF signatures, hard byte-range `SHA-256` bindings, ingredient trees (showing earlier images combined into a composite), and certificate trust chains.

## 2. Interpreting Results Correctly
- **Valid Trust Anchor + Valid Pixel Hash**: Strong positive cryptographic proof tracking edit lineage back to the signing device/software (still check real-world context!).
- **`validation_state: Invalid`**: Proves post-signing pixel modification or broken manifest linkage.
- **Absent Manifest**: Proves **nothing**—social CDNs strip JUMBF blocks and most consumer cameras still omit C2PA (`07-11`).
