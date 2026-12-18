import sys
from osint_atlas.ai.embeddings import estimate_context_budget
def main() -> int:
    bud = estimate_context_budget(context_window=4096, system_text="Analyst", instruction_text="Summarize", evidence_texts=["EV-1 text " * 20], reserved_output_tokens=1024)
    assert bud.exceeds_window is False and bud.remaining_tokens > 2000
    print("AIINT-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
