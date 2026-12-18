# LAB-08-04 Expected Results

`198.51.100.0/24` (`AS64520`) -> `valid`; `198.51.100.0/25` (`AS64520` x2 prepend) -> `invalid_length` (exceeds `/24` maxLength); `198.51.100.128/25` (`AS64599`) -> `invalid_asn`; `203.0.113.0/24` -> `not_found`.
