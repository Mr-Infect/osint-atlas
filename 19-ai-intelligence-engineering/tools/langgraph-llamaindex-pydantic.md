# Tool Guide: Agent & Validation Frameworks (LangGraph, LlamaIndex, Pydantic)

- **Official References (Accessed `2026-12-18`)**: Pydantic (MIT, https://docs.pydantic.dev/), LangGraph (MIT, https://langchain-ai.github.io/langgraph/), LlamaIndex (MIT, https://docs.llamaindex.ai/).
- **OSINT-ATLAS Design Choice**: Instead of binding labs to heavy rapidly breaking third-party framework wrappers, OSINT-ATLAS implements transparent pure-Python state-machine orchestration (`MultiAgentOrchestrator`) and schema checks (`jsonschema` + dataclasses), making every transition, token budget check, and Critic halt completely inspectable.

## Production Translation

When adopting LangGraph or PydanticAI in enterprise teams, retain the exact same invariants built here: typed schemas, read-only default tools, case-ID scoping middleware, maximum step limits, and explicit human approval interrupts before writes.
