# LAB-02-06 Assessment Rubric

| Criterion | Weight | Verification |
|---|---|---|
| `manifest.json` generated for synthetic evidence bundle | 30% | `verify_lab.py` |
| AES-256 `.gpg` encrypted archive created and decrypted cleanly | 40% | `verify_lab.py` |
| Restored files pass `osint-manifest verify` with zero mismatches | 30% | `verify_lab.py` |
