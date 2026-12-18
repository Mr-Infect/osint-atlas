# Lesson A-06: Large Language Models — Pretraining, Decoding & Epistemic Limits

**Module**: `18-ai-and-llm-foundations` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-A`)

![Autoregressive Decoding Pipeline](../assets/decoding-temperature-top-p.svg)

## 1. How a Language Model Actually Generates Text

A Large Language Model is trained to minimize next-token cross-entropy across trillions of tokens: given prefix tokens $(t_1, \dots, t_{k-1})$, output logits $\mathbf{z} \in \mathbb{R}^{|V|}$ predicting $P(t_k \mid t_1, \dots, t_{k-1})$. During **Pretraining**, the model absorbs grammar, world patterns, and statistical text regularities without any verified truth index. Subsequent **Supervised Fine-Tuning (SFT)** formats responses into assistant chat turns and tool invocations, while **Preference Optimization (RLHF / DPO)** rewards helpful formatting, refusal behavior, and concise prose. Crucially, alignment tuning teaches *how a response sounds*, not *how to verify whether a specific corporate director or IP prefix existed yesterday*.

## 2. Decoding Controls & Repeatability

At inference time, logits pass through decoding filters before sampling the next token:

- **Temperature ($T$)**: Scales logits via $z_i / T$. Setting `T=0.0` performs greedy `argmax` selection (deterministic given identical prompt, weights, and batch kernel). Higher `T` (`0.7–1.0`) flattens probabilities, increasing lexical diversity and risk of invented citations.
- **Top-$k$ Sampling**: Retains only the $k$ highest-scoring tokens before re-normalizing softmax.
- **Top-$p$ (Nucleus) Sampling**: Retains the smallest dynamic subset of highest-probability tokens whose cumulative probability meets $p$ (e.g., `0.90`).
- **Deterministic Analytical Standard**: OSINT-ATLAS defaults all extraction, tool selection, and RAG synthesis calls to **`temperature = 0.0`**. Never forget: deterministic decoding only guarantees *repeatable syntax*; a deterministic hallucination is still false!

## 3. Five Distinct Epistemic Categories

Every intelligence workstation must enforce clean separation between five concepts analysts frequently conflate:

1. **Model Knowledge (Parametric Weights)**: Unverifiable statistical associations frozen at the model's **knowledge cutoff date**. Vulnerable to stale domains, defunct firms, and plausible-sounding confabulations.
2. **Retrieved Evidence (`EV-*`)**: Immutable primary artifacts stored with SHA-256 digests (`evidence_cas.py`), source URLs, and acquisition timestamps.
3. **Generated Interpretation**: Unverified candidate summary, relationship, or report draft produced by an LLM.
4. **Verified Intelligence**: Findings whose citations, contradictions, and source reliability (`Admiralty Code`) have been checked programmatically and analytically.
5. **Analyst Judgment**: Accountable human assessment signed off via `AnalystApprovalGate`.

## 4. Why LLMs Hallucinate & Cannot Self-Verify Factuality

An autoregressive model has no internal pointer to truth tables or cryptographic provenance. Even when citing `EV-2026-014`, the next token is sampled strictly from attention over the prompt window plus learned syntax weights. If the context omits an entity's registration ID, SFT habits pushing the model toward "helpful completeness" often cause it to synthesize a statistically typical registry ID. That is why every OSINT-ATLAS prompt explicitly authorizes `"status": "insufficient_evidence"` and why our Critic & Citation Validator reject any output whose `EV-*` spans cannot be verified programmatically.

## 5. Common Mistakes, Troubleshooting & Legal Boundaries

- **Mistake**: Assuming a high-confidence tone (`"Clearly, Entity X controls..."`) reflects internal factual certainty. Instruct models to separate `observed_facts` from `alternative_explanations`.
- **Mistake**: Using an ungrounded chat LLM to check dates after its training cutoff. Always inject current primary evidence via retrieval or structured tools.
- **Ethical Boundary**: Never deploy generative completion to fabricate intelligence records, impersonate real individuals, or invent uncorroborated accusations.

## 6. Authoritative References

1. Brown, T. et al. "Language Models are Few-Shot Learners." *NeurIPS* 2020. https://arxiv.org/abs/2005.14165 (Accessed 2026-12-18).
2. Rafailov, R. et al. "Direct Preference Optimization: Your Language Model is Secretly a Reward Model." *NeurIPS* 2023. https://arxiv.org/abs/2305.18290 (Accessed 2026-12-18).
3. Ji, Z. et al. "Survey of Hallucination in Natural Language Generation." *ACM Computing Surveys* 55(12), 2023. https://arxiv.org/abs/2202.03629 (Accessed 2026-12-18).
