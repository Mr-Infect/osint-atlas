# Lesson C-04: Excessive Agency, MCP Isolation & Endpoint SSRF Guards

**Module**: `20-ai-security-and-evaluation` | **Code**: [`validate_safe_endpoint_url` & `AtlasMCPServer`](../../tools/osint_atlas/ai/security/guardrails.py)

## 1. Bounding Agent Blast Radius

Granting autonomous agents network fetch capabilities or unrestricted filesystem access creates Server-Side Request Forgery (**SSRF**), path-traversal, and unauthorized mutation risks:
- A manipulated `endpoint` argument targeting `http://169.254.169.254/latest/meta-data/` attempts cloud metadata credential theft.
- A manipulated file argument targeting `../../.gnupg/private-keys-v1.d` attempts key exfiltration.
- A cross-case MCP request (`atlas://case/CASE-OTHER/...`) attempts lateral movement across client engagements.

## 2. Mandatory Guardrail Implementations

- `validate_safe_endpoint_url()`: Blocks cloud metadata hosts, link-local ranges, non-HTTP schemes, and non-loopback endpoints unless `allow_remote=True` is explicitly set.
- `validate_safe_workspace_path()`: Resolves canonical paths and rejects traversal escaping the bounded evidence directory.
- `assert_case_scope()` + `AtlasMCPServer(read_only_mode=True)`: Guarantees every MCP request stays locked inside its startup case ID and cannot mutate databases or stage final reports without explicit analyst approval.

## 3. Authoritative References

1. OWASP Top 10 for LLM Applications (`LLM06: Excessive Agency`).
2. Model Context Protocol Security Specification. https://modelcontextprotocol.io/specification (Accessed 2026-12-18).
