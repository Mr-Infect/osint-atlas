# LAB-02-06 Troubleshooting

- **GnuPG agent/pinentry errors in headless shells**: Pass `--pinentry-mode loopback` alongside `--batch --passphrase`.
- **GNUPGHOME permission warning**: Use a temporary `GNUPGHOME` with `chmod 700` if needed.
