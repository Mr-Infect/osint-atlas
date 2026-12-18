# Lesson A-02: Machine Learning Mathematics for Intelligence Systems

**Module**: `18-ai-and-llm-foundations` | **Track**: Advanced Supplementary Specialization (`SUPP-AI-A`)  
**Code Implementation**: [`tools/osint_atlas/ai/embeddings/math_ops.py`](../../tools/osint_atlas/ai/embeddings/math_ops.py)

![Cosine Similarity vs Factual Agreement](../assets/vector-cosine-similarity.svg)

## 1. Scalars, Vectors, Matrices, and Tensors

Every modern AI system converts messy intelligence artifacts—tokenized text, tabular corporate filings, image patches, or graph neighborhoods—into numerical arrays so linear algebra operations can measure similarity and optimize decision boundaries.

- **Scalar ($s \in \mathbb{R}$)**: Single real number, such as an Admiralty reliability score conversion flag, similarity metric `0.87`, or temperature `0.0`.
- **Vector ($\mathbf{v} \in \mathbb{R}^d$)**: Ordered 1-D array of $d$ features. A 128-dimensional embedding vector represents one chunk of evidence as a single point in $\mathbb{R}^{128}$.
- **Matrix ($\mathbf{M} \in \mathbb{R}^{m \times n}$)**: 2-D grid of scalars, such as $m$ retrieved document embeddings stacked vertically across $n$ dimensions, or Transformer query projections $\mathbf{Q} \in \mathbb{R}^{N \times d_k}$.
- **Tensor**: Generalized $k$-dimensional array (e.g., batched Transformer activations of shape `batch x heads x seq_len x d_head`).

## 2. Similarity Geometry: Dot Products, Norms, and Cosine Similarity

Given two equal-length vectors $\mathbf{a}, \mathbf{b} \in \mathbb{R}^d$:

### Dot Product & Euclidean Norm
$$\mathbf{a} \cdot \mathbf{b} = \sum_{i=1}^{d} a_i b_i, \qquad \|\mathbf{a}\|_2 = \sqrt{\sum_{i=1}^{d} a_i^2}$$

### Euclidean Distance vs. Cosine Similarity
$$\text{dist}_2(\mathbf{a}, \mathbf{b}) = \sqrt{\sum_{i=1}^d (a_i - b_i)^2}, \qquad \cos(\theta) = \frac{\mathbf{a} \cdot \mathbf{b}}{\|\mathbf{a}\|_2 \|\mathbf{b}\|_2}$$

When both vectors are pre-normalized to unit length ($\|\mathbf{a}\|_2 = \|\mathbf{b}\|_2 = 1$), **cosine similarity equals the dot product identically** ($\cos(\theta) = \mathbf{a} \cdot \mathbf{b}$), and Euclidean distance simplifies cleanly to $\sqrt{2 - 2\cos(\theta)}$. Vector stores rely on this equivalence to turn millions of expensive square-root distance computations into fast normalized inner products.

### Worked Numerical Example

Suppose two synthetic 3-feature document vectors represent term counts for `[domain, registry, certificate]`:
- Query $\mathbf{q} = [2, 1, 0]$
- Doc A $\mathbf{d}_A = [4, 2, 0]$
- Doc B $\mathbf{d}_B = [0, 1, 3]$

Step 1: Compute norms:
- $\|\mathbf{q}\|_2 = \sqrt{2^2 + 1^2 + 0^2} = \sqrt{5} \approx 2.2361$
- $\|\mathbf{d}_A\|_2 = \sqrt{4^2 + 2^2 + 0^2} = \sqrt{20} = 2\sqrt{5} \approx 4.4721$
- $\|\mathbf{d}_B\|_2 = \sqrt{0^2 + 1^2 + 3^2} = \sqrt{10} \approx 3.1623$

Step 2: Compute cosine similarity:
- $\mathbf{q} \cdot \mathbf{d}_A = (2)(4) + (1)(2) + 0 = 10 \implies \cos(\mathbf{q}, \mathbf{d}_A) = \frac{10}{\sqrt{5}\cdot 2\sqrt{5}} = 1.0000$
- $\mathbf{q} \cdot \mathbf{d}_B = (2)(0) + (1)(1) + 0 = 1 \implies \cos(\mathbf{q}, \mathbf{d}_B) = \frac{1}{\sqrt{5}\sqrt{10}} = \frac{1}{\sqrt{50}} \approx 0.1414$

Notice the critical insight: $\mathbf{d}_A$ is twice as long as $\mathbf{q}$ (Euclidean distance $\sqrt{(2-4)^2+(1-2)^2} = \sqrt{5} \approx 2.236$), yet cosine similarity is $1.0$ because both vectors point in the exact same thematic direction regardless of document word count!

## 3. Probability Distributions, Softmax, and Cross-Entropy Loss

Classifiers and Transformer language heads produce unnormalized **logits** $\mathbf{z} = [z_1, \dots, z_K] \in \mathbb{R}^K$. The **softmax** function maps logits onto the $(K-1)$ probability simplex:

$$\text{softmax}(z_i; T) = \frac{\exp\left((z_i - z_{\max}) / T\right)}{\sum_{j=1}^{K} \exp\left((z_j - z_{\max}) / T\right)}$$

Subtracting $z_{\max} = \max_j z_j$ leaves ratios mathematically invariant while preventing floating-point overflow (`math.exp(1000)` crashing IEEE-754 float64). See `softmax()` in `math_ops.py`.

### Worked Softmax & Cross-Entropy Example

Suppose a 3-class document classifier yields logits $\mathbf{z} = [2.0, 1.0, 0.1]$ for `[advisory, corporate_filing, social_post]`, and ground truth is class `0` (`advisory`):
1. Subtract $z_{\max}=2.0$: shifted logits $[0.0, -1.0, -1.9]$.
2. Exponentiate: $[e^0, e^{-1}, e^{-1.9}] \approx [1.0000, 0.3679, 0.1496]$ (sum $\approx 1.5175$).
3. Probabilities: $p \approx [0.6590, 0.2424, 0.0986]$.
4. Cross-entropy loss: $\mathcal{L} = -\ln(p_0) = -\ln(0.6590) \approx 0.4170$. If the model assigned only $p_0 = 0.05$, loss jumps sharply to $-\ln(0.05) \approx 2.9957$, creating a strong corrective gradient.

## 4. Gradient Descent, Regularization, and Binary Logistic Triage

Given feature matrix $\mathbf{X}$, weights $\mathbf{w}$, bias $b$, and sigmoid $\sigma(z) = \frac{1}{1+e^{-z}}$, binary cross-entropy loss with L2 regularization $\lambda$ is:

$$\mathcal{J}(\mathbf{w}, b) = -\frac{1}{N}\sum_{i=1}^N \left[y_i \ln p_i + (1-y_i)\ln(1-p_i)\right] + \frac{\lambda}{2}\|\mathbf{w}\|_2^2$$

Its gradient with respect to weights $\mathbf{w}$ is remarkably clean:
$$\nabla_{\mathbf{w}}\mathcal{J} = \frac{1}{N}\sum_{i=1}^N (p_i - y_i)\mathbf{x}_i + \lambda \mathbf{w}$$

Each update step $\mathbf{w} \leftarrow \mathbf{w} - \eta \nabla_{\mathbf{w}}\mathcal{J}$ shifts weights opposite the error direction. Setting learning rate $\eta$ too high causes divergence; omitting L2 regularization ($\lambda=0$) allows weights to overfit rare tokens in small datasets.

## 5. Verification in `.venv` (Local Processing)

Run the built-in classifier and similarity math directly via Python:

```bash
# Local processing: Compute unit-normalized cosine similarity across evidence phrases
.venv/bin/python -m osint_atlas.ai.foundations_cli similarity \
  --query "Nordhaven Maritime Registry Vessel Transfer 2025" \
  --doc "Nordhaven Maritime Registry confirmed vessel ownership transfer in March 2025." \
  --doc "Nordhaven Maritime Registry denied any vessel ownership transfer in March 2025." \
  --doc "Local weather forecast predicts moderate coastal winds through Friday."
```

Observe how both contradictory Maritime Registry documents score drastically higher than the weather report while scoring nearly identically to one another—confirming geometrically why cosine similarity retrieves **topical relevance**, not **factual truth**.

## 6. Authoritative References

1. Deisenroth, M. P., Faisal, A. A., & Ong, C. S. *Mathematics for Machine Learning*. Cambridge University Press, 2020. https://mml-book.github.io/ (Accessed 2026-12-18).
2. Goodfellow, I., Bengio, Y., & Courville, A. *Deep Learning*, Chapter 2 (Linear Algebra) & Chapter 4 (Numerical Computation). MIT Press, 2016. https://www.deeplearningbook.org/ (Accessed 2026-12-18).
