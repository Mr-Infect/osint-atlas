"""Optional local Ollama HTTP adapter for real on-host inference.

Enforces localhost-only execution by default (SSRF guardrail), bounded request
timeouts, explicit execution-mode labeling (`local_ollama`), and zero automatic
model pulling or hidden telemetry.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from __future__ import annotations

import json
import time
from typing import Any
from urllib.parse import urlparse

import requests

from osint_atlas.ai.providers.base import (
    ChatMessage,
    ModelCapabilities,
    ModelResponse,
    approx_token_count,
)

LOCALHOST_HOSTS = frozenset({"127.0.0.1", "localhost", "::1"})


class OllamaProvider:
    """Adapter for an optional user-managed local Ollama daemon."""

    def __init__(
        self,
        model_id: str = "qwen3:8b",
        endpoint: str = "http://127.0.0.1:11434",
        *,
        timeout_seconds: float = 30.0,
        allow_remote: bool = False,
        context_window: int = 8192,
    ) -> None:
        parsed = urlparse(endpoint)
        host = (parsed.hostname or "").lower()
        if parsed.scheme not in {"http", "https"}:
            raise ValueError(f"Unsupported Ollama endpoint scheme: {parsed.scheme!r}")
        if not allow_remote and host not in LOCALHOST_HOSTS:
            raise ValueError(
                f"Refusing non-localhost Ollama endpoint {endpoint!r} unless allow_remote=True"
            )

        self.endpoint = endpoint.rstrip("/")
        self.timeout_seconds = max(1.0, min(timeout_seconds, 120.0))
        self.allow_remote = allow_remote
        self._capabilities = ModelCapabilities(
            provider_name="ollama",
            model_id=model_id,
            execution_mode="remote_explicit" if host not in LOCALHOST_HOSTS else "local_ollama",
            context_window_tokens=context_window,
            supports_json_mode=True,
            supports_tool_calls=True,
            supports_embeddings=True,
            max_output_tokens=2048,
            quantization="gguf-local",
        )

    @property
    def capabilities(self) -> ModelCapabilities:
        return self._capabilities

    def is_available(self) -> bool:
        """Return True if the configured Ollama server responds cleanly to /api/tags."""
        try:
            resp = requests.get(f"{self.endpoint}/api/tags", timeout=min(self.timeout_seconds, 3.0))
            return resp.status_code == 200
        except requests.RequestException:
            return False

    def list_local_models(self) -> list[str]:
        """Return installed model names reported by local Ollama without pulling anything."""
        resp = requests.get(f"{self.endpoint}/api/tags", timeout=self.timeout_seconds)
        resp.raise_for_status()
        payload = resp.json()
        models = payload.get("models", [])
        return [str(m.get("name", "")) for m in models if m.get("name")]

    def generate(
        self,
        messages: list[ChatMessage],
        *,
        json_schema: dict[str, Any] | None = None,
        tools: list[dict[str, Any]] | None = None,
        temperature: float = 0.0,
        max_tokens: int = 1024,
    ) -> ModelResponse:
        del tools
        payload: dict[str, Any] = {
            "model": self._capabilities.model_id,
            "messages": [{"role": m.role, "content": m.content} for m in messages],
            "stream": False,
            "options": {
                "temperature": max(0.0, min(temperature, 1.0)),
                "num_predict": max(64, min(max_tokens, 4096)),
            },
        }
        if json_schema is not None:
            payload["format"] = json_schema

        t0 = time.monotonic()
        resp = requests.post(
            f"{self.endpoint}/api/chat",
            json=payload,
            timeout=self.timeout_seconds,
        )
        resp.raise_for_status()
        elapsed_ms = round((time.monotonic() - t0) * 1000.0, 2)
        data = resp.json()

        message_obj = data.get("message", {})
        content = str(message_obj.get("content", ""))
        structured: dict[str, Any] | None = None
        if json_schema is not None and content.strip():
            try:
                parsed = json.loads(content)
                if isinstance(parsed, dict):
                    structured = parsed
            except json.JSONDecodeError:
                pass

        prompt_tok = int(
            data.get("prompt_eval_count") or sum(approx_token_count(m.content) for m in messages)
        )
        comp_tok = int(data.get("eval_count") or approx_token_count(content))
        return ModelResponse(
            content=content,
            model_id=self._capabilities.model_id,
            provider_name=self._capabilities.provider_name,
            execution_mode=self._capabilities.execution_mode,
            prompt_tokens=prompt_tok,
            completion_tokens=comp_tok,
            latency_ms=elapsed_ms,
            structured_data=structured,
            warnings=(),
            metadata={"done_reason": data.get("done_reason", "")},
        )

    def embed(self, text: str) -> list[float]:
        """Request dense embedding vector from local Ollama /api/embeddings."""
        resp = requests.post(
            f"{self.endpoint}/api/embeddings",
            json={"model": self._capabilities.model_id, "prompt": text},
            timeout=self.timeout_seconds,
        )
        resp.raise_for_status()
        vec = resp.json().get("embedding", [])
        return [float(v) for v in vec]
