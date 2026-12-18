# LAB-04-01 Hints

- Remember `urllib.request` follows `302` redirects by default unless a custom `HTTPRedirectHandler` intercepts them—whereas `curl -I` shows `302` directly without `-L`.
- Notice `/api/v1/records` sets `X-Atlas-Lab: module-04`.
