# Security Policy

## Scope
This policy applies to software utilities, lab environments, container definitions, and datasets maintained in the OSINT-ATLAS repository.

## Reporting a Vulnerability
Please do **not** open public GitHub issues for security vulnerabilities in OSINT-ATLAS scripts, lab containers, or build workflows.
Instead:
1. Document the affected file path, reproduction steps, and impact.
2. Submit a private security advisory via the repository's Security tab (or contact project maintainers through a private channel listed in repository metadata).

## Safe Lab Design Requirements
- Lab containers must run as non-root users where feasible and bind only to `127.0.0.1` unless explicitly documented.
- Never commit API keys, tokens, SSH keys, or real breach credentials.
- Network-capable Python tools must enforce explicit timeouts, rate limits, and scope allowlists or `--dry-run` modes.
