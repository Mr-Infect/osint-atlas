# LAB-02-04 Expected Results

- `osint-dnslog` parses `4` queries, counts `2` plaintext `Do53` entries (1 non-loopback leak), `1` high-entropy canary query, and `1` `.corp` leak.
- `verify_lab.py` prints `[PASS] LAB-02-04 checks succeeded.` and exits `0`.
