# Tool Guide: `jq`

- **Tool Name**: `jq`
- **Purpose**: Lightweight C-based command-line JSON processor for filtering, flattening, reshaping, and exporting JSON/JSONL streams to CSV or normalized text.
- **Official Documentation**: <https://jqlang.github.io/jq/manual/>
- **License**: MIT / CC BY 3.0
- **Installation (`Environment modification`)**: `sudo apt install -y jq` (Linux) / `brew install jq` (macOS).
- **Architecture & Internal Working Principles**: Compiles streaming filter expressions (`|`, `.[]`, `select(...)`, `@csv`) over parsed JSON AST values without Python startup overhead; supports `--stream` for gigabyte JSON files on 4 GB RAM machines.
- **Important Options**: `-r` (raw unquoted strings), `-c` (compact one-object-per-line JSONL output), `-e` (exit status non-zero on null/false), `-S` (sort object keys deterministically for diffing/hashing).
- **Examples (`Local processing` | `Read-only`)**:
  ```bash
  # Extract id and status into CSV
  jq -r '.records[] | [.id, .status] | @csv' api-page.json
  # Stream JSONL and filter active entities
  jq -c 'select(.status == "active")' bulk.jsonl
  ```
- **Limitations & When NOT to Use**: Do not pass malformed unescaped JSON or raw HTML; pair with `osint-json-norm` when recursive nested dictionary flattening is needed.
- **Alternatives**: Python `json` / `osint-json-norm`, `yq`.
- **Associated Labs**: `LAB-04-01`, `LAB-04-02`, `LAB-04-03` (`GOSI-OBJ-03`).
- **Last Verified Date**: `2026-12-17`
