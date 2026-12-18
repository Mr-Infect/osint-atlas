# Lesson B-05: GraphRAG, Knowledge Graphs & Candidate Edge Separation

**Module**: `19-ai-intelligence-engineering` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-B`)  
**Code Implementation**: [`AtlasGraphRAG`](../../tools/osint_atlas/ai/graphrag/graph_rag.py)

![GraphRAG Observed vs Candidate Edges](../assets/graphrag-observed-vs-candidate.svg)

## 1. Where Chunk-Only RAG Struggles

Standard top-$k$ passage search excels at single-chunk questions (*"Which ASN advertised `198.51.100.42` in EV-004?"*) but struggles when evidence spans multi-hop structural connections (*"Which subsidiary firms share technical infrastructure across three indirect holding shells?"*) or global sensemaking (*"What disconnected entity clusters appear across the 200 case files?"*).

**GraphRAG** bridges Phase 6 relational graphs (`entities`, `relationships`) with dense/lexical chunk retrieval:
1. Match query terms to seed entities in the case graph.
2. Run bounded BFS ($k$-hop neighborhood, `max_hops=1..3`) over verified `relationships`.
3. Identify connected components / structural communities (`_connected_components`).
4. Fetch hybrid chunks linked to the query and graph neighborhood.

## 2. Critical Integrity Boundary: Observed vs. AI-Inferred Candidate Edges

Allowing an LLM to write extracted relationship triples directly into verified `relationships` silently pollutes link analysis (`intel_graph.py`) and misleads analysts inspecting centrality charts. `AtlasGraphRAG` enforces two strictly isolated SQLite tables:

- **`relationships` (`edge_origin="observed_db"`)**: Primary verified records tied to immutable `evidence_id` entries.
- **`ai_candidate_edges` (`edge_origin="ai_inferred_candidate"`, `status="pending_review"`)**: Quarantine ledger for AI-proposed connections. Only an explicit human call to `approve_candidate_edge(candidate_id, reviewer=...)` promotes a verified link into `relationships`, writing an immutable `CANDIDATE_EDGE_APPROVED` audit trail entry!

## 3. Authoritative References

1. Edge, D. et al. "From Local to Global: A Graph RAG Approach to Query-Focused Summarization." Microsoft Research, 2024. https://arxiv.org/abs/2404.16130 (Accessed 2026-12-18).
