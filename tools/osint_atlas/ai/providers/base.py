"""Base provider interfaces and typed request/response contracts.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal, Protocol, runtime_checkable

ExecutionMode = Literal["mock", "deterministic_cpu", "local_ollama", "remote_explicit"]


@dataclass(frozen=True)
class ChatMessage:
    """Single message within a structured prompt conversation."""

    role: Literal["system", "user", "assistant", "tool"]
    content: str
    name: str = ""


@dataclass(frozen=True)
class ToolCallRequest:
    """Structured tool invocation proposed by a model or planner."""

    tool_name: str
    arguments: dict[str, Any]
    call_id: str = "call_001"


@dataclass(frozen=True)
class ModelCapabilities:
    """Declared capability envelope and hardware profile compatibility."""

    provider_name: str
    model_id: str
    execution_mode: ExecutionMode
    context_window_tokens: int
    supports_json_mode: bool = True
    supports_tool_calls: bool = True
    supports_embeddings: bool = False
    max_output_tokens: int = 2048
    quantization: str = "none"


@dataclass(frozen=True)
class ProviderConfig:
    """Runtime configuration for a model provider."""

    provider: str = "mock"
    model_id: str = "atlas-mock-v1"
    endpoint: str = "http://127.0.0.1:11434"
    temperature: float = 0.0
    max_tokens: int = 1024
    timeout_seconds: float = 30.0
    allow_remote: bool = False


@dataclass(frozen=True)
class ModelResponse:
    """Standardized response payload returned by any OSINT-ATLAS model provider."""

    content: str
    model_id: str
    provider_name: str
    execution_mode: ExecutionMode
    prompt_tokens: int
    completion_tokens: int
    latency_ms: float
    structured_data: dict[str, Any] | None = None
    tool_calls: tuple[ToolCallRequest, ...] = ()
    warnings: tuple[str, ...] = ()
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def total_tokens(self) -> int:
        return self.prompt_tokens + self.completion_tokens


@runtime_checkable
class InferenceProvider(Protocol):
    """Protocol implemented by deterministic mock and local model adapters."""

    @property
    def capabilities(self) -> ModelCapabilities: ...

    def generate(
        self,
        messages: list[ChatMessage],
        *,
        json_schema: dict[str, Any] | None = None,
        tools: list[dict[str, Any]] | None = None,
        temperature: float = 0.0,
        max_tokens: int = 1024,
    ) -> ModelResponse: ...


def approx_token_count(text: str) -> int:
    """Fast heuristic token estimator (~4 chars/token minimum 1 when non-empty)."""
    stripped = text.strip()
    if not stripped:
        return 0
    return max(1, (len(stripped) + 3) // 4)
