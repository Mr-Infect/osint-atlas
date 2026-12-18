# Tool Guide: KeePassXC

- **Tool Name**: KeePassXC
- **Purpose**: Cross-platform, offline-first encrypted password and secrets vault (`.kdbx`) for compartmentalized storage of research account credentials, TOTP 2FA tokens, API keys, and GnuPG passphrases.
- **Official Documentation**: <https://keepassxc.org/docs/>
- **License**: GNU GPL v3+
- **Maintenance Status**: Active
- **Supported Operating Systems**: Linux, macOS, Windows
- **Architecture & Internal Working Principles**: Stores secrets inside a single local `.kdbx` (KDBX 4) database encrypted with AES-256 / ChaCha20 and Argon2id memory-hard key derivation; optional hardware key-file/YubiKey second factor.
- **Installation (`Environment modification`)**: `sudo apt install -y keepassxc` (Linux) or download verified release from <https://keepassxc.org/>.
- **Important Features & OPSEC Options**:
  - **Compartmentalized Groups / Separate `.kdbx` per Client**: Never mix personal passwords with investigative research credentials.
  - **Auto-Clear Clipboard (10–15 seconds)**: Prevents copied passwords from lingering in clipboard history.
  - **Browser Integration OFF** on sensitive Tier-2/3 VMs: Reduces browser-extension attack surface; use manual copy/auto-type cleanly.
  - **KeePassXC-CLI (`keepassxc-cli`)**: Headless secret lookup inside low-RAM terminal workflows (`Local processing` | `Read-only`).
- **Limitations & When NOT to Use**: Do not sync an active investigation `.kdbx` over unvetted cloud storage without strong master passphrase + separate local keyfile; never leave `.kdbx` unlocked unattended.
- **Free Alternatives**: `pass` (GnuPG-backed Unix password store), Bitwarden (self-hosted Vaultwarden).
- **Associated Labs**: `LAB-02-01`, `LAB-02-06` (`GOSI-OBJ-02`).
- **Last Verified Date**: `2026-12-16`
