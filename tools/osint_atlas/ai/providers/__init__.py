"""Model provider abstractions for deterministic and optional local inference.

MIT License - Copyright (c) 2026 OSINT-ATLAS Contributors.
"""

from osint_atlas.ai.providers.base import (
    ChatMessage,
    InferenceProvider,
    ModelCapabilities,
    ModelResponse,
    ProviderConfig,
    ToolCallRequest,
)
from osint_atlas.ai.providers.mock_provider import DeterministicMockProvider
from osint_atlas.ai.providers.ollama_provider import OllamaProvider

__all__ = [
    "ChatMessage",
    "DeterministicMockProvider",
    "InferenceProvider",
    "ModelCapabilities",
    "ModelResponse",
    "OllamaProvider",
    "ProviderConfig",
    "ToolCallRequest",
]
