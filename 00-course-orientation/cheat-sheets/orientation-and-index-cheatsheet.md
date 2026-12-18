# Cheat Sheet: Orientation, Workspace Isolation & Exam Indexing

## 1. 60-Second Pre-Investigation Checklist
- [ ] Written intelligence requirement & authorized scope confirmed (`ETHICS.md`)
- [ ] Running inside dedicated VM / WSL2 / `.venv` / `--network=none` triage container
- [ ] Case directory initialized (`00-scope.md`, `01-collection-log.md`, `evidence/raw/`)
- [ ] Clock and notes standardized to **UTC** (`date -u +"%Y-%m-%dT%H:%M:%SZ"`)

## 2. Low-RAM Hardware Quick Guide (4–8 GB)
- **Windows WSL2**: Cap RAM in `%UserProfile%\.wslconfig` (`memory=2GB`, `swap=2GB`).
- **Docker Triage**: `docker run --rm -it --network=none --memory=1g -v "$PWD:/workspace" python:3.12-slim bash`
- **Python**: Always `.venv/bin/python`, never `sudo pip install`.

## 3. GIAC GOSI Exam Index Starter Pattern
Sort alphabetically across 4 columns (`Term | Category | 1-Line Definition / Flag | Reference`):
- Keep entries concise; cross-index acronyms (`OSINT`, `PAI`, `ACH`, `RDAP`, `UTC`).
- Run timed drills via `.venv/bin/osint-exam --count 10 --time-limit 15`.
