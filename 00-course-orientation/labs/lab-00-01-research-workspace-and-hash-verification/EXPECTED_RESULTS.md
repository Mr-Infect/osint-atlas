# Lab 00-01 Expected Results

1. `osint-meta` reports:
   - `company-profile.json`: `detected_format = "JSON-like"`, no warnings.
   - `notice-attachment.txt`: `detected_format = "PDF"`, warning: `Extension mismatch: filename ends in .txt but signature is PDF`.
   - `tampered-note.txt`: `detected_format = "Text (TXT)"`, no extension warning.
2. `osint-hash --verify` prints:
   - `OK: company-profile.json`
   - `OK: notice-attachment.txt`
   - `MISMATCH: tampered-note.txt (...)`
   and exits with status code `2`.
3. `verify_lab.py` prints `[PASS] Lab 00-01 checks succeeded.` and exits `0`.
