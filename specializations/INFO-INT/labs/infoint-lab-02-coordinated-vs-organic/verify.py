import sys
from osint_atlas.social_graph_analyzer import analyze_social_graph
def main() -> int:
    g = analyze_social_graph(
        ["acct_1", "acct_2", "acct_3"],
        [("acct_1", "acct_2", "echo"), ("acct_2", "acct_3", "echo"), ("acct_1", "acct_3", "echo")],
    )
    assert g["node_count"] == 3 and g["raw_edge_events"] == 3
    print("INFOINT-LAB-02 VERIFIED PASS")
    return 0
if __name__ == "__main__": sys.exit(main())
