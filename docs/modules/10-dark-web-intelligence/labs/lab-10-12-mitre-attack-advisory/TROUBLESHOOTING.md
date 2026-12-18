# Troubleshooting — LAB-10-12

- **Import errors**: Run scripts using `.venv/bin/python` after `uv pip install --python .venv/bin/python --no-deps -e .`.
- **Permission errors in `lab-work/`**: Ensure write permissions in `/home/ghost/osint-atlas/lab-work/`.
- **GnuPG temporary keyring failures** (LAB-10-07): Confirm `/usr/bin/gpg` is installed; scripts isolate all keys in ephemeral temp directories.
