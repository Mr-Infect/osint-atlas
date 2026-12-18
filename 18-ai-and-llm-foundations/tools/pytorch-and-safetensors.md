# Tool Guide: PyTorch and Safetensors

- **Purpose**: Tensor computation engine (`PyTorch`, BSD-3-Clause) and zero-copy, non-executable weight storage format (`Safetensors`, Apache 2.0).
- **Official Documentation**: https://pytorch.org/docs/ and https://huggingface.co/docs/safetensors (accessed `2026-12-18`).

## Security Rationale: Why `pickle` (`.pt`/`.bin`) Is Hazardous

Python's legacy `pickle` protocol deserializes arbitrary opcodes via `__reduce__`, allowing malicious weight files disguised as OSINT models to execute shell commands upon `torch.load()` without `weights_only=True`.

## Defensive Rules in OSINT-ATLAS

1. Never download untrusted `.pt` / `.bin` checkpoints into privileged investigative workstations.
2. Store and inspect tensor headers using `safetensors` (pure JSON header + raw contiguous tensor byte offsets, zero executable opcodes).
3. Verify cryptographic SHA-256 checksums before loading downloaded artifacts (`osint-hash`).
