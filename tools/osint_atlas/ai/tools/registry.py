"""12 Typed, case-scoped analytical tools for AI agents and MCP exposure.

Every tool validates inputs via explicit rules, scopes queries strictly to
the active `case_id`, enforces read-only defaults unless analyst approval is
present, and verifies citations against Phase 6 `DeterministicWorkbenchAdapter`.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import hashlib
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

from osint_atlas.ai.extraction.extractor import StructuredExtractor
from osint_atlas.ai.graphrag.graph_rag import AtlasGraphRAG
from osint_atlas.ai.retrieval.hybrid_retriever import HybridRetriever
from osint_atlas.intel_db import IntelligenceDatabase
from osint_atlas.phase7_contracts import DeterministicWorkbenchAdapter


@dataclass(frozen=True)
class TypedToolSpec:
    """Metadata and JSON Schema definition for one registered intelligence tool."""

    name: str
    description: str
    read_only: bool
    requires_approval: bool
    input_schema: dict[str, Any]


@dataclass(frozen=True)
class ToolExecutionResult:
    """Structured tool return payload with status and warnings."""

    tool_name: str
    ok: bool
    case_id: str
    data: dict[str, Any]
    warnings: tuple[str, ...] = field(default_factory=tuple)


class IntelligenceToolRegistry:
    """Registry exposing the 12 core typed OSINT-ATLAS intelligence tools."""

    def __init__(
        self,
        db: IntelligenceDatabase,
        *,
        retriever: HybridRetriever | None = None,
        graphrag: AtlasGraphRAG | None = None,
    ) -> None:
        self.db = db
        self.adapter = DeterministicWorkbenchAdapter(db)
        self.retriever = retriever
        self.graphrag = graphrag or AtlasGraphRAG(db, retriever=retriever)
        self.extractor = StructuredExtractor()
        self._specs: dict[str, TypedToolSpec] = {}
        self._handlers: dict[str, Callable[[str, dict[str, Any], bool], dict[str, Any]]] = {}
        self._register_builtin_tools()

    def list_tools(self) -> list[TypedToolSpec]:
        return list(self._specs.values())

    def call_tool(
        self,
        name: str,
        arguments: dict[str, Any],
        *,
        active_case_id: str,
        analyst_approved: bool = False,
    ) -> ToolExecutionResult:
        """Invoke a registered tool strictly within `active_case_id`."""
        if name not in self._specs:
            return ToolExecutionResult(
                tool_name=name,
                ok=False,
                case_id=active_case_id,
                data={"error": f"Unknown tool '{name}'"},
            )
        spec = self._specs[name]
        req_case = str(arguments.get("case_id", active_case_id))
        if req_case != active_case_id:
            return ToolExecutionResult(
                tool_name=name,
                ok=False,
                case_id=active_case_id,
                data={
                    "error": (
                        f"Case isolation violation: requested '{req_case}' "
                        f"from active session '{active_case_id}'."
                    )
                },
            )
        if spec.requires_approval and not analyst_approved:
            return ToolExecutionResult(
                tool_name=name,
                ok=False,
                case_id=active_case_id,
                data={
                    "error": f"Tool '{name}' requires explicit human analyst approval.",
                    "status": "blocked_pending_approval",
                },
            )

        try:
            payload = self._handlers[name](active_case_id, arguments, analyst_approved)
            return ToolExecutionResult(
                tool_name=name, ok=True, case_id=active_case_id, data=payload
            )
        except Exception as exc:
            return ToolExecutionResult(
                tool_name=name,
                ok=False,
                case_id=active_case_id,
                data={"error": str(exc)},
            )

    def _register(
        self,
        spec: TypedToolSpec,
        fn: Callable[[str, dict[str, Any], bool], dict[str, Any]],
    ) -> None:
        self._specs[spec.name] = spec
        self._handlers[spec.name] = fn

    def _register_builtin_tools(self) -> None:
        def _search_ev(case_id: str, args: dict[str, Any], _: bool) -> dict[str, Any]:
            q = str(args.get("query", "")).strip()
            if not q:
                raise ValueError("query is required")
            limit = min(20, max(1, int(args.get("limit", 5))))
            rows = self.adapter.search_documents(q, case_id=case_id, limit=limit)
            return {"matches": rows, "count": len(rows)}

        self._register(
            TypedToolSpec(
                name="search_evidence",
                description="Full-text SQLite FTS5 search over case evidence objects.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object", "required": ["query"]},
            ),
            _search_ev,
        )

        def _retrieve_ev(case_id: str, args: dict[str, Any], _: bool) -> dict[str, Any]:
            q = str(args.get("query", "")).strip()
            if not q:
                raise ValueError("query is required")
            top_k = min(15, max(1, int(args.get("top_k", 5))))
            if self.retriever is None:
                rows = self.adapter.search_documents(q, case_id=case_id, limit=top_k)
                return {"mode": "fts_fallback", "chunks": rows}
            hits = self.retriever.retrieve(q, case_id=case_id, top_k=top_k)
            return {
                "mode": "hybrid_rrf",
                "chunks": [
                    {
                        "chunk_id": h.chunk_id,
                        "evidence_id": h.evidence_id,
                        "rrf_score": h.rrf_score,
                        "dense_score": h.dense_score,
                        "text": h.text,
                    }
                    for h in hits
                ],
            }

        self._register(
            TypedToolSpec(
                name="retrieve_evidence",
                description="Hybrid semantic+lexical chunk retrieval scoped to active case.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object", "required": ["query"]},
            ),
            _retrieve_ev,
        )

        def _verify_integrity(case_id: str, args: dict[str, Any], _: bool) -> dict[str, Any]:
            ev_id = str(args.get("evidence_id", "")).strip()
            ev = self.adapter.get_evidence(ev_id)
            if not ev or ev.get("case_id") != case_id:
                raise ValueError(f"Evidence '{ev_id}' not found in case '{case_id}'")
            excerpt_sha = hashlib.sha256(str(ev.get("raw_excerpt", "")).encode("utf-8")).hexdigest()
            return {
                "evidence_id": ev_id,
                "stored_sha256": str(ev.get("sha256", "")),
                "excerpt_sha256": excerpt_sha,
                "byte_size": int(str(ev.get("byte_size", 0))),
                "status": "verified_record",
            }

        self._register(
            TypedToolSpec(
                name="verify_evidence_integrity",
                description="Inspect stored SHA-256 and provenance integrity of an evidence item.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object", "required": ["evidence_id"]},
            ),
            _verify_integrity,
        )

        def _query_entities(case_id: str, _: dict[str, Any], __: bool) -> dict[str, Any]:
            ents = self.adapter.list_entities(case_id)
            return {"entities": ents, "count": len(ents)}

        self._register(
            TypedToolSpec(
                name="query_entities",
                description="List canonical entities registered inside the active case.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object"},
            ),
            _query_entities,
        )

        def _query_rels(case_id: str, args: dict[str, Any], _: bool) -> dict[str, Any]:
            q = str(args.get("query", ""))
            ctx = self.graphrag.query_context(case_id=case_id, query=q, max_hops=2)
            return {
                "observed_edges": ctx.observed_edges,
                "candidate_edges": [c.__dict__ for c in ctx.candidate_edges],
                "communities": ctx.connected_communities,
            }

        self._register(
            TypedToolSpec(
                name="query_relationships",
                description="Query observed and staged AI candidate graph neighborhoods.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object"},
            ),
            _query_rels,
        )

        def _query_timeline(case_id: str, _: dict[str, Any], __: bool) -> dict[str, Any]:
            events = self.adapter.list_timeline_events(case_id)
            return {"events": events, "count": len(events)}

        self._register(
            TypedToolSpec(
                name="query_timeline",
                description="List chronologically sorted timeline events for the active case.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object"},
            ),
            _query_timeline,
        )

        def _extract_iocs(case_id: str, args: dict[str, Any], _: bool) -> dict[str, Any]:
            ev_id = str(args.get("evidence_id", "")).strip()
            ev = self.adapter.get_evidence(ev_id)
            if not ev or ev.get("case_id") != case_id:
                raise ValueError(f"Evidence '{ev_id}' not found in case '{case_id}'")
            res = self.extractor.extract(evidence_id=ev_id, text=str(ev.get("raw_excerpt", "")))
            return res.to_dict()

        self._register(
            TypedToolSpec(
                name="extract_indicators",
                description="Extract schema-validated indicators, entities, and edges from EV-*.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object", "required": ["evidence_id"]},
            ),
            _extract_iocs,
        )

        def _retrieve_source(case_id: str, args: dict[str, Any], _: bool) -> dict[str, Any]:
            del case_id
            sid = str(args.get("source_id", "")).strip()
            src = self.adapter.get_source(sid)
            if not src:
                raise ValueError(f"Unknown source_id '{sid}'")
            return {"source": src}

        self._register(
            TypedToolSpec(
                name="retrieve_source_metadata",
                description="Fetch Admiralty reliability/credibility metadata for a source.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object", "required": ["source_id"]},
            ),
            _retrieve_source,
        )

        def _eval_sources(case_id: str, _: dict[str, Any], __: bool) -> dict[str, Any]:
            with self.db.connect() as conn:
                rows = conn.execute(
                    """
                    SELECT DISTINCT s.source_id, s.name, s.reliability,
                                    s.credibility, s.root_origin_id
                    FROM evidence_objects e
                    JOIN sources s ON e.source_id = s.source_id
                    WHERE e.case_id = ?
                    """,
                    (case_id,),
                ).fetchall()
            origins: dict[str, list[str]] = {}
            records = [dict(r) for r in rows]
            for r in records:
                origins.setdefault(str(r["root_origin_id"]), []).append(str(r["source_id"]))
            shared_roots = {k: v for k, v in origins.items() if len(v) > 1}
            return {
                "sources": records,
                "independent_origins_count": len(origins),
                "circular_dependency_warnings": shared_roots,
            }

        self._register(
            TypedToolSpec(
                name="evaluate_source_records",
                description="Detect circular reporting / shared root origin across case sources.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object"},
            ),
            _eval_sources,
        )

        def _build_ach(case_id: str, args: dict[str, Any], _: bool) -> dict[str, Any]:
            with self.db.connect() as conn:
                hyps = [
                    dict(r)
                    for r in conn.execute(
                        "SELECT * FROM hypotheses WHERE case_id = ?", (case_id,)
                    ).fetchall()
                ]
                evs = [
                    str(r["evidence_id"])
                    for r in conn.execute(
                        "SELECT evidence_id FROM evidence_objects WHERE case_id = ?", (case_id,)
                    ).fetchall()
                ]
            question = str(args.get("question", "Primary investigative question"))
            return {
                "analytical_question": question,
                "hypotheses": hyps,
                "available_evidence_ids": evs,
                "note": "ACH scores do NOT represent calibrated probabilities.",
            }

        self._register(
            TypedToolSpec(
                name="build_hypothesis_matrix",
                description="Assemble structured ACH hypothesis/evidence matrix scaffold for case.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object"},
            ),
            _build_ach,
        )

        def _validate_cites(case_id: str, args: dict[str, Any], _: bool) -> dict[str, Any]:
            cites = [str(c) for c in args.get("evidence_ids", [])]
            return self.adapter.validate_citations(case_id, cites)

        self._register(
            TypedToolSpec(
                name="validate_citations",
                description="Verify cited EV-* IDs exist strictly inside active case database.",
                read_only=True,
                requires_approval=False,
                input_schema={"type": "object", "required": ["evidence_ids"]},
            ),
            _validate_cites,
        )

        def _gen_report_draft(case_id: str, args: dict[str, Any], approved: bool) -> dict[str, Any]:
            del approved
            tlp = str(args.get("tlp", "TLP:GREEN"))
            rep = self.adapter.generate_structured_report(case_id, tlp=tlp)
            rep["draft_status"] = "generated_with_analyst_approval"
            return rep

        self._register(
            TypedToolSpec(
                name="generate_report_draft",
                description="Generate report draft (requires explicit analyst_approved=True).",
                read_only=False,
                requires_approval=True,
                input_schema={"type": "object"},
            ),
            _gen_report_draft,
        )
