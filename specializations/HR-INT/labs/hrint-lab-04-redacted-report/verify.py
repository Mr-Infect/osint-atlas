import sys
from osint_atlas.specializations.workspaces import hrint_redact_sensitive_text
def main() -> int:
    raw = "Witness at 12.34567, -15.67890 called +1-555-019-2834 or witness@example.org."
    out = hrint_redact_sensitive_text(raw)["redacted_text"]
    assert "witness@example.org" not in out and "12.34567" not in out and "555-019" not in out
    print("HRINT-LAB-04 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
