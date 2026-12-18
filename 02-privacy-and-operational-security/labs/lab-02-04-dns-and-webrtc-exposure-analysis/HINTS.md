# LAB-02-04 Hints

- Look for `resolver=192.0.2.53` with `proto=UDP/53` in `sanitized-dns.log`.
- Look for a long random subdomain under `canary.example` flagged with `H >= 3.3`.
- In `webrtc-ice-candidates.json`, `typ srflx` carries the public IP returned by the STUN server over UDP/3478.
