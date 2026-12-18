# LAB-02-06 Expected Results

- `evidence.tar.gz.gpg` starts with OpenPGP binary/armored encrypted packet bytes (cannot be read with `tar -tzf`).
- Decrypted `restored/evidence/manifest.json` passes `osint-manifest verify` with `OK:` for every file.
- `verify_lab.py` prints `[PASS] LAB-02-06 checks succeeded.` and exits `0`.
