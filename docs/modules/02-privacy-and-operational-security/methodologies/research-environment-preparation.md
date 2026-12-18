# Methodology: Research Environment Preparation

1. **Provision Isolated Compartment**: Launch clean-snapshot VirtualBox/UTM VM (or hardened `--network=none` Docker container for static file triage).
2. **Verify Hypervisor Isolation**: Confirm Shared Clipboard, Drag-and-Drop, and Host Shared Folders are **Disabled**.
3. **Verify Network Egress & DNS**: Run `ip -brief addr show`, `ip route show`, and check resolver (`127.0.0.53` / tunnel DNS—never ISP router unless intentional).
4. **Verify Browser Profile**: Launch dedicated Firefox/Tor Browser profile; confirm clean cookie/storage state and WebRTC posture via `osint-exposure-server` (`127.0.0.1`).
5. **Prepare Vault & Notebook**: Open case-specific KeePassXC database and UTC-standardized Markdown notebook.
