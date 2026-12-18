# DFIR-OSINT Tool Selection Framework

See centralized catalog at [../TOOL_CATALOG.md](../TOOL_CATALOG.md).

| Ecosystem Tool | Purpose | License / Tier | Offline Alternative Inside `.venv` |
|---|---|---|---|
| Sleuth Kit / Autopsy / Plaso | Disk, Filesystem & Super-Timelines | CPL / GPL / Apache 2.0 | `timeline_reconstructor` + `workspaces.dfir_inspect_magic_bytes` |
| Wireshark / TShark / Zeek | Network Packet & Protocol Inspection | GPL / BSD | Pre-captured PCAP/JSON fixtures (`wireless_pcap_analyzer`) |
| ExifTool / `file` / `strings` | Metadata & Signature Identification | Artistic/GPL / BSD | `file_metadata.py` + `metadata_redactor.py` |
| CyberChef / SQLite | Decoding & Artifact DB Querying | Apache 2.0 / PD | Read-only SQLite + stdlib codecs |
