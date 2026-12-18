# Tool Guide: Tor CLI Daemon, Python `Stem` & `Chutney` Testnets

- **Official Documentation**: [Tor Manpage](https://2019.www.torproject.org/docs/tor-manual.html.en), [Stem Docs](https://stem.torproject.org/), [Chutney](https://gitlab.torproject.org/tpo/core/chutney) | **License**: BSD-3-Clause / LGPL-3.0 (`Stem`) | **Verified**: `2026-12-17`
- **Interaction Tier**: `Local processing` (Chutney localhost isolated test network) / `Direct network control`.

## Architecture & Safe Testing Uses
- **Tor CLI (`tor -f torrc`)**: Exposes local `SocksPort 9050` and optional authenticated `ControlPort 9051` + `HiddenServiceDir` (v3 `.onion` hosting).
- **`Stem`**: Official Python controller library parsing consensus descriptors and circuit states via `ControlPort` (`optional package`).
- **`Chutney`**: Spins up self-contained multi-relay local isolated Tor networks (`authorities`, `guards`, `exits`, `onion services`) entirely inside `127.0.0.1` without touching live external relays (`LAB-10-03`).

## Limitations
Always pass `--socks5-hostname 127.0.0.1:9050` (`SOCKS5h`) cleanly when scripting `curl` against Tor; standard `--socks5` leaks host DNS queries locally (`10-05`).
