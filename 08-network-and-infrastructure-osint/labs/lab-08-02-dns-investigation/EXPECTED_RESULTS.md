# LAB-08-02 Expected Results

`osint-dns` detects DNSSEC signing (`org.example`), `CAA` policy, external `CNAME` `status.org.example` (`dangling_candidate: true`), and low-TTL `60s`/`120s` records. Local UDP `dig` test resolves `portal.org.example -> 198.51.100.10` cleanly.
