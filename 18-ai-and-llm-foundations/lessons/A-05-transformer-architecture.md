# Lesson A-05: Transformer Architecture at the Engineering Level

**Module**: `18-ai-and-llm-foundations` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-A`)  
**Code Implementation**: [`scaled_dot_product_attention`](../../tools/osint_atlas/ai/embeddings/math_ops.py)

![Scaled Dot-Product Attention Diagram](../assets/transformer-scaled-attention.svg)

## 1. Why Transformers Replaced Recurrence

Prior recurrent architectures (RNNs, LSTMs) compressed an entire sequence sequentially through one hidden state vector per step, creating two structural bottlenecks for intelligence processing: (1) long-range cross-references across multi-page filings decayed over hundreds of tokens, and (2) sequential time dependencies blocked parallel matrix computation during training and prompt ingestion. The Transformer architecture eliminates recurrence in favor of **self-attention**, allowing every token representation to query every permitted context token directly in $O(1)$ path length.

## 2. Internal Architecture & Exact Mathematical Derivation

Given input embedding matrix $\mathbf{X} \in \mathbb{R}^{N \times d_{\text{model}}}$ representing $N$ context tokens plus positional representations (sinusoidal, learned absolute, or rotary **RoPE** relative phase rotations):

1. Project inputs linearly into Queries, Keys, and Values:
   $$\mathbf{Q} = \mathbf{X}\mathbf{W}_Q, \quad \mathbf{K} = \mathbf{X}\mathbf{W}_K, \quad \mathbf{V} = \mathbf{X}\mathbf{W}_V \quad (\text{head dimension } d_k)$$
2. Compute pairwise compatibility scores via $\mathbf{Q}\mathbf{K}^T \in \mathbb{R}^{N \times N}$.
3. **Why scale by $\frac{1}{\sqrt{d_k}}$?** Assuming components of $\mathbf{q}$ and $\mathbf{k}$ are independent zero-mean unit-variance variables, the variance of their dot product $\sum_{i=1}^{d_k} q_i k_i$ grows linearly as $d_k$. Without dividing by $\sqrt{d_k}$, large dot products push softmax into near-saturated regions with vanishing gradients. Scaling restores unit variance!
4. Apply optional mask $\mathbf{M}$ (for decoder causal masking, setting future entries $j > i$ to $-\infty$ so token $i$ cannot peek ahead at token $j$).
5. Apply row-wise softmax and aggregate Values:
   $$\mathrm{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \mathrm{softmax}\!\left(\frac{\mathbf{Q}\mathbf{K}^T}{\sqrt{d_k}} + \mathbf{M}\right)\mathbf{V}$$

### Manually Worked 2-Token Attention Example

Let $d_k = 4 \implies \sqrt{d_k} = 2.0$, two tokens (`t0`, `t1`), with causal masking active (`M[0][1] = -inf`):
- $\mathbf{Q} = \begin{bmatrix} 2 & 0 & 0 & 0 \\ 1 & 1 & 0 & 0 \end{bmatrix}, \quad \mathbf{K} = \begin{bmatrix} 2 & 0 & 0 & 0 \\ 0 & 2 & 0 & 0 \end{bmatrix}, \quad \mathbf{V} = \begin{bmatrix} 10 & 0 \\ 0 & 10 \end{bmatrix}$
- Raw $\mathbf{Q}\mathbf{K}^T = \begin{bmatrix} 4 & 0 \\ 2 & 2 \end{bmatrix}$, scaled by $\frac{1}{2}$: $\begin{bmatrix} 2.0 & 0.0 \\ 1.0 & 1.0 \end{bmatrix}$.
- Causal mask forces row 0 column 1 to $-\infty$: $\begin{bmatrix} 2.0 & -\infty \\ 1.0 & 1.0 \end{bmatrix}$.
- Row-wise softmax yields weights: Row 0 = $[1.0, 0.0]$, Row 1 = $[0.5, 0.5]$.
- Output $\mathbf{W}\mathbf{V} = \begin{bmatrix} 10 & 0 \\ 5 & 5 \end{bmatrix}$: Token 0 retains pure `V[0]`, while Token 1 blends `V[0]` and `V[1]` equally!

## 3. Multi-Head Attention, Feed-Forward Blocks, and Architectural Diversity

Rather than a single attention projection, **Multi-Head Attention (MHA)** splits $d_{\text{model}}$ into $h$ parallel heads (e.g., 32 heads of $d_k=128$) so separate heads can track syntactic co-reference, temporal modifiers, and named entity boundaries simultaneously before concatenating and projecting via $\mathbf{W}_O$.

**Architectural Variations Across Model Families** (do NOT assume every Transformer uses identical internals):
- **Encoder-Only (BERT, DeBERTa, RoBERTa, BGE embedders)**: Bidirectional self-attention without causal masking; excels at classification, NER, and dense retrieval embeddings.
- **Decoder-Only (Llama, Qwen, Mistral, Gemma)**: Causal self-attention for autoregressive text generation.
- **Encoder-Decoder (T5, FLAN-T5, Whisper)**: Bidirectional encoder over input + cross-attention decoder; strong for translation and transcription.
- **KV Cache Optimizations**: Multi-Query Attention (MQA) and Grouped-Query Attention (GQA) share Key/Value projections across groups of Query heads, cutting KV cache memory by 4x–8x during long-context RAG generation.
- **Mixture-of-Experts (MoE)**: Replaces dense MLP layers with sparse top-$k$ routed expert subnetworks—reducing active FLOPs per token while still requiring full active + inactive expert RAM residency!

## 4. Computational Complexity & Context Windows

Self-attention computes an $N \times N$ interaction matrix across sequence length $N$, yielding **$O(N^2 \cdot d)$ prefill complexity** and **$O(N)$ linear KV-cache memory growth per generated token**. For a 4–8 GB Profile 1 machine, stuffing 32,000 unchunked characters into every prompt collapses throughput and explodes memory. Precise chunk retrieval (`top_k = 5..8`) beats bloated context dumps on both latency and attention focus.

## 5. Run the Exact Pure-Python Attention Engine (`Local processing`)

```bash
# Local processing: Verify causal vs bidirectional attention matrices
.venv/bin/python -m osint_atlas.ai.foundations_cli attention
.venv/bin/python -m osint_atlas.ai.foundations_cli attention --causal
```

Compare both JSON outputs: without `--causal`, token 0 attends across tokens 0, 1, and 2 (encoder style); with `--causal`, upper-triangular entries become `0.0` (decoder style).

## 6. Authoritative References

1. Vaswani, A. et al. "Attention Is All You Need." *Advances in Neural Information Processing Systems (NeurIPS)*, 2017. https://arxiv.org/abs/1706.03762 (Accessed 2026-12-18).
2. Su, J. et al. "RoFormer: Enhanced Transformer with Rotary Position Embedding" (RoPE). *Neurocomputing*, 2024 / arXiv:2104.09864. https://arxiv.org/abs/2104.09864 (Accessed 2026-12-18).
3. Ainslie, J. et al. "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints." EMNLP 2023. https://arxiv.org/abs/2305.13245 (Accessed 2026-12-18).
