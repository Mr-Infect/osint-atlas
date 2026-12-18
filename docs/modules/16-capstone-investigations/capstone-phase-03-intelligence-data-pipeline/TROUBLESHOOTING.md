# Troubleshooting — CAP-P3-01

- **401 Unauthorized on Local API**: Ensure `CAP_P3_TOKEN="cap-p3-token"` is set in environment when calling `osint-collect --token-env CAP_P3_TOKEN`.
- **Port In Use**: When running `capstone_server.py` interactively, omit `--port` or pass `--port 0` / `--port 8766` to bind an unused local port cleanly.
