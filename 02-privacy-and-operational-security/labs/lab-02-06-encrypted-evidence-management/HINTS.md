# LAB-02-06 Hints

- In real operations, **never** pass a real passphrase on `--passphrase` in CLI history; use interactive pinentry or an isolated file descriptor (`--passphrase-fd`). The demo passphrase here is strictly for automated lab reproducibility.
- Note that `evidence.tar.gz.gpg` does not reveal internal filenames when packaged as a `.tar.gz` first.
