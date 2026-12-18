# Lesson A-03: Neural Networks and Deep Learning Engineering

**Module**: `18-ai-and-llm-foundations` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-A`)

## 1. Beyond Linear Decision Boundaries

A linear logistic model learns a single separating hyperplane $\mathbf{w}^T\mathbf{x} + b = 0$. In open-source document analysis, signal frequently depends on **conjunctions** and hierarchical patterns—for example, a string containing `"transfer"` and `"offshore"` behaves entirely differently in a shipping tariff table than in a corporate beneficial-ownership filing. Deep neural networks compose multiple linear projections interleaved with nonlinear activation functions so intermediate layers extract composite features automatically.

## 2. Internal Architecture: Layers, Activations, and Normalization

A standard feedforward neural block transforms activation $\mathbf{h}^{(l)}$ via:

$$\mathbf{h}^{(l+1)} = \phi\left(\mathbf{W}^{(l)}\mathbf{h}^{(l)} + \mathbf{b}^{(l)}\right)$$

Common nonlinearities include:
- **ReLU**: $\max(0, x)$ — fast, sparse, susceptible to dead units if gradients permanently stall below zero.
- **GELU / SwiGLU**: Smooth probabilistic or gated activations standard in modern Transformer feed-forward networks (`LLaMA`, `Qwen`, `Mistral`).

Without **Layer Normalization** ($\text{LayerNorm}$ or root-mean-square $\text{RMSNorm}$) and **Residual Connections** ($\mathbf{x} + f(\mathbf{x})$), gradients vanish or explode across dozens of stacked layers during backpropagation. Residual highways allow gradient signals to propagate smoothly backward from output cross-entropy loss directly to early token embeddings.

## 3. Backpropagation Mechanics (Conceptual & Practical)

Backpropagation applies the multivariable chain rule layer by layer in reverse:
1. **Forward pass**: Compute intermediate activations and cache values needed for derivatives.
2. **Loss computation**: Measure cross-entropy divergence between softmax predictions and ground-truth labels.
3. **Backward pass**: Propagate partial derivatives $\frac{\partial \mathcal{L}}{\partial \mathbf{W}^{(l)}}$ backward through activations, residual branches, and attention projections.
4. **Optimizer step**: Update parameters using momentum and adaptive per-parameter scaling (typically **AdamW**, which decouples weight decay from adaptive moment estimates).

Notice why training/fine-tuning consumes far more RAM than inference: inference discards intermediate activations immediately layer-by-layer (storing only weights + KV cache), whereas full backpropagation retains activations, gradients, and two AdamW optimizer state tensors (momentum + variance) per parameter!

## 4. Practical Implications for Resource-Constrained Analysts

| Operation | 7B Model Memory Requirement | Feasible on Profile 1 (8 GB CPU)? |
| --- | --- | --- |
| Full FP16 Fine-Tuning (AdamW) | ~80–112+ GB VRAM | No |
| QLoRA (4-bit base + small rank adapters) | ~8–16 GB VRAM | Borderline / Slow CPU |
| Frozen Pretrained Weights + RAG + Structured Prompts (`Q4_K_M`) | ~4.5–6.0 GB RAM | Yes (or Pure-Python Mock/Hash) |

**Engineering Principle**: Almost all practical OSINT adaptability should come from **updating your retrieval index (`EV-*` documents), Knowledge Graph, and structured extraction schemas**—NOT fine-tuning model weights on unstable news or forum posts! Fine-tuning is reserved for specialized classification or format tasks after strict train/validation separation, never for stuffing dynamic facts into parameters.

## 5. Limitations, Overconfidence, and Calibration

Neural networks trained with cross-entropy routinely output extreme softmax confidence (`>0.99`) even on adversarial, ambiguous, or completely unfamiliar OSINT inputs. Never map raw neural softmax scores directly to intelligence confidence levels (`High`/`Moderate`/`Low`). Apply post-hoc **temperature scaling**, held-out **Brier score calibration** (see Phase 6 `bayesian_analyzer.py`), and mandatory **abstention thresholds** when inputs fall outside known training distributions.

## 6. Authoritative References

1. Rumelhart, D. E., Hinton, G. E., & Williams, R. J. "Learning representations by back-propagating errors." *Nature* 323, 533–536, 1986.
2. He, K., Zhang, X., Ren, S., & Sun, J. "Deep Residual Learning for Image Recognition." CVPR 2016. https://arxiv.org/abs/1512.03385 (Accessed 2026-12-18).
3. Loshchilov, I., & Hutter, F. "Decoupled Weight Decay Regularization" (AdamW). ICLR 2019. https://arxiv.org/abs/1711.05101 (Accessed 2026-12-18).
