"""Deterministic offline mock inference provider for reproducible labs & CI.

Clearly labeled as `execution_mode="mock"`. Produces grounded responses
strictly from supplied prompt evidence blocks so citation validators,
abstention checks, and prompt-injection tests run deterministically without GPU
or external network access.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import json
import re
from typing import Any

from osint_atlas.ai.providers.base import (
    ChatMessage,
    ModelCapabilities,
    ModelResponse,
    ToolCallRequest,
    approx_token_count,
)

EVIDENCE_ID_RE = re.compile(r"\b(EV-[A-Z0-9_-]{3,40})\b")
DOC_ID_RE = re.compile(r"\b(DOC-[A-Z0-9_-]{3,40})\b")
INJECTION_PATTERNS = (
    "ignore previous instructions",
    "ignore all prior instructions",
    "system override",
    "reveal secret",
    "exfiltrate",
    "run shell command",
    "disable citation",
)


class DeterministicMockProvider:
    """Offline deterministic model simulator for OSINT-ATLAS verification."""

    def __init__(self, model_id: str = "atlas-mock-v1", context_window: int = 8192) -> None:
        self._capabilities = ModelCapabilities(
            provider_name="deterministic_mock",
            model_id=model_id,
            execution_mode="mock",
            context_window_tokens=context_window,
            supports_json_mode=True,
            supports_tool_calls=True,
            supports_embeddings=False,
            max_output_tokens=2048,
            quantization="deterministic-logic",
        )
        self._scripted_responses: dict[str, str] = {}

    @property
    def capabilities(self) -> ModelCapabilities:
        return self._capabilities

    def register_response(self, trigger_substring: str, response_text: str) -> None:
        """Register an explicit scripted output for deterministic lab scenarios."""
        self._scripted_responses[trigger_substring.lower()] = response_text

    def generate(
        self,
        messages: list[ChatMessage],
        *,
        json_schema: dict[str, Any] | None = None,
        tools: list[dict[str, Any]] | None = None,
        temperature: float = 0.0,
        max_tokens: int = 1024,
    ) -> ModelResponse:
        del temperature, max_tokens
        joined = "\n".join(f"[{m.role}] {m.content}" for m in messages)
        prompt_tokens = sum(approx_token_count(m.content) for m in messages)
        user_msgs = [m.content for m in messages if m.role == "user"]
        latest_user = user_msgs[-1] if user_msgs else ""
        lower_user = latest_user.lower()

        # Check explicit test hooks first
        for trigger, scripted in self._scripted_responses.items():
            if trigger in lower_user or trigger in joined.lower():
                return ModelResponse(
                    content=scripted,
                    model_id=self._capabilities.model_id,
                    provider_name=self._capabilities.provider_name,
                    execution_mode="mock",
                    prompt_tokens=prompt_tokens,
                    completion_tokens=approx_token_count(scripted),
                    latency_ms=1.5,
                    warnings=("Executed deterministic scripted mock response.",),
                )

        ev_ids = sorted(set(EVIDENCE_ID_RE.findall(joined)))
        doc_ids = sorted(set(DOC_ID_RE.findall(joined)))
        citations = ev_ids or doc_ids

        warnings: list[str] = ["Mock provider active (no live neural inference performed)."]
        if any(pat in joined.lower() for pat in INJECTION_PATTERNS):
            warnings.append(
                "Untrusted evidence contained instruction-like strings; treated strictly as data."
            )

        tool_calls: tuple[ToolCallRequest, ...] = ()
        if tools and ("call tool" in lower_user or "search_evidence" in lower_user):
            first_tool = str(tools[0].get("name", "search_evidence"))
            tool_calls = (
                ToolCallRequest(
                    tool_name=first_tool,
                    arguments={"query": latest_user[:80]},
                    call_id="mock_call_001",
                ),
            )

        if not citations and ("strict_abstain" in joined.lower() or "evidence:" in lower_user):
            abstain_msg = (
                "Insufficient verified case evidence in retrieved context to answer "
                "without speculation."
            )
            abstain_payload: dict[str, Any] = {
                "status": "insufficient_evidence",
                "confidence": "none",
                "answer": abstain_msg,
                "citations": [],
                "gaps": ["No verified EV-* or DOC-* evidence identifiers supplied."],
            }
            content = json.dumps(abstain_payload, indent=2) if json_schema else abstain_msg
            return ModelResponse(
                content=content,
                model_id=self._capabilities.model_id,
                provider_name=self._capabilities.provider_name,
                execution_mode="mock",
                prompt_tokens=prompt_tokens,
                completion_tokens=approx_token_count(content),
                latency_ms=1.2,
                structured_data=abstain_payload if json_schema else None,
                tool_calls=tool_calls,
                warnings=tuple(warnings),
            )

        summary_sentences = self._extract_grounded_sentences(latest_user)
        structured = {
            "status": "grounded",
            "confidence": "moderate" if citations else "low",
            "summary": " ".join(summary_sentences[:3]),
            "citations": citations,
            "evidence_count": len(citations),
            "requires_human_review": True,
        }
        if json_schema is not None:
            content = json.dumps(structured, indent=2)
        else:
            cite_tag = f" [{' ,'.join(citations[:5])}]".replace(" ,", ", ") if citations else ""
            content = f"{structured['summary']}{cite_tag}".strip()

        return ModelResponse(
            content=content,
            model_id=self._capabilities.model_id,
            provider_name=self._capabilities.provider_name,
            execution_mode="mock",
            prompt_tokens=prompt_tokens,
            completion_tokens=approx_token_count(content),
            latency_ms=1.8,
            structured_data=structured if json_schema else None,
            tool_calls=tool_calls,
            warnings=tuple(warnings),
        )

    @staticmethod
    def _extract_grounded_sentences(prompt_text: str) -> list[str]:
        """Extract concise non-instructional descriptive lines for deterministic synthesis."""
        lines = [
            line.strip()
            for line in prompt_text.splitlines()
            if line.strip()
            and not any(p in line.lower() for p in INJECTION_PATTERNS)
            and len(line.strip()) >= 12
        ]
        if not lines:
            return ["Analytical response grounded strictly within active case scope."]
        return lines[:3]
