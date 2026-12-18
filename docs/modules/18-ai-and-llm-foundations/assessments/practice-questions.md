# Module 18 Assessment: AI and LLM Foundations (SUPP-AI-A)

Total verified original practice questions: **50**.
Run interactively via CLI: `.venv/bin/osint-exam --module 18 --count 10`.

## 1. `AI-A-Q001` (SUPP-AI-A | beginner)

Why must an intelligence engineer separate discriminative probability scores from verified intelligence findings?

- **A**: A model probability merely measures closeness to a statistical training pattern, not source reliability or factual provenance.
- **B**: Discriminative models always output negative numbers that cannot be audited.
- **C**: Intelligence reports forbid quantitative metrics of any kind.
- **D**: Generative models are the only architecture permitted to verify timestamps.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): A model probability merely measures closeness to a statistical training pattern, not source reliability or factual provenance. [Ref: A-01].

    - **Why B is incorrect**: Incorrect: 'Discriminative models always output negative numbers that cannot be audited.' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Intelligence reports forbid quantitative metrics of any kind.' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Generative models are the only architecture permitted to verify timestamps.' contradicts Module 18 Lesson A-01 engineering principles.

## 2. `AI-A-Q002` (SUPP-AI-A | beginner)

Which learning paradigm trains on labeled pairs `(document_vector, source_category)` for OSINT triage?

- **A**: Zero-shot clustering
- **B**: Supervised learning
- **C**: Reinforcement self-play without labels
- **D**: Unsupervised K-means projection

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Supervised learning [Ref: A-01].

    - **Why A is incorrect**: Incorrect: 'Zero-shot clustering' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Reinforcement self-play without labels' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Unsupervised K-means projection' contradicts Module 18 Lesson A-01 engineering principles.

## 3. `AI-A-Q003` (SUPP-AI-A | intermediate)

A document classifier trained on 2023 corporate PDFs experiences a sudden drop in recall on 2026 filings using redesigned multi-column HTML. Which failure mode occurred?

- **A**: Gradient explosion during inference
- **B**: Arithmetic overflow in cosine normalization
- **C**: Distribution shift
- **D**: Zero-padding truncation of SHA-256 hashes

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Distribution shift [Ref: A-01].

    - **Why A is incorrect**: Incorrect: 'Gradient explosion during inference' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Arithmetic overflow in cosine normalization' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Zero-padding truncation of SHA-256 hashes' contradicts Module 18 Lesson A-01 engineering principles.

## 4. `AI-A-Q004` (SUPP-AI-A | intermediate)

What is the primary symptom of overfitting in a small OSINT dataset classifier?

- **A**: Equally poor accuracy across both training and unseen test splits.
- **B**: Inability to execute forward inference on CPU hardware.
- **C**: Identical cosine similarity across unrelated languages.
- **D**: High accuracy on training documents paired with poor generalization on unseen investigations.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): High accuracy on training documents paired with poor generalization on unseen investigations. [Ref: A-01].

    - **Why A is incorrect**: Incorrect: 'Equally poor accuracy across both training and unseen test splits.' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Inability to execute forward inference on CPU hardware.' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Identical cosine similarity across unrelated languages.' contradicts Module 18 Lesson A-01 engineering principles.

## 5. `AI-A-Q005` (SUPP-AI-A | beginner)

When extracting exact RFC-valid SHA-256 digests and ASN numbers from 100,000 log lines, which approach is strongest?

- **A**: Deterministic regular expressions and parser validation without invoking an LLM.
- **B**: Streaming every line through a 70B generative chat completion endpoint.
- **C**: Training an unsupervised autoencoder on hex strings.
- **D**: Using top-p sampling at temperature 0.9.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Deterministic regular expressions and parser validation without invoking an LLM. [Ref: A-01].

    - **Why B is incorrect**: Incorrect: 'Streaming every line through a 70B generative chat completion endpoint.' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Training an unsupervised autoencoder on hex strings.' contradicts Module 18 Lesson A-01 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Using top-p sampling at temperature 0.9.' contradicts Module 18 Lesson A-01 engineering principles.

## 6. `AI-A-Q006` (SUPP-AI-A | beginner)

When two embedding vectors are normalized to L2 unit length `||a|| = ||b|| = 1`, what does cosine similarity equal?

- **A**: Their squared Euclidean distance
- **B**: Their scalar dot product `a . b`
- **C**: The geometric mean of their dimensions
- **D**: Their cross-entropy loss

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Their scalar dot product `a . b` [Ref: A-02].

    - **Why A is incorrect**: Incorrect: 'Their squared Euclidean distance' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why C is incorrect**: Incorrect: 'The geometric mean of their dimensions' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Their cross-entropy loss' contradicts Module 18 Lesson A-02 engineering principles.

## 7. `AI-A-Q007` (SUPP-AI-A | intermediate)

Given query vector `[3, 4]` and document vector `[6, 8]`, what is their cosine similarity?

- **A**: 0.5
- **B**: 0.0
- **C**: 1.0
- **D**: 50.0

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): 1.0 [Ref: A-02].

    - **Why A is incorrect**: Incorrect: '0.5' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why B is incorrect**: Incorrect: '0.0' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why D is incorrect**: Incorrect: '50.0' contradicts Module 18 Lesson A-02 engineering principles.

## 8. `AI-A-Q008` (SUPP-AI-A | intermediate)

Why does `softmax(logits)` subtract `max(logits)` from every element before computing `exp()`?

- **A**: To force negative logits to become zero probabilities.
- **B**: To convert cross-entropy loss into Euclidean distance.
- **C**: To eliminate all temperature scaling effects.
- **D**: To prevent floating-point overflow while leaving output probability ratios mathematically invariant.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): To prevent floating-point overflow while leaving output probability ratios mathematically invariant. [Ref: A-02].

    - **Why A is incorrect**: Incorrect: 'To force negative logits to become zero probabilities.' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why B is incorrect**: Incorrect: 'To convert cross-entropy loss into Euclidean distance.' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why C is incorrect**: Incorrect: 'To eliminate all temperature scaling effects.' contradicts Module 18 Lesson A-02 engineering principles.

## 9. `AI-A-Q009` (SUPP-AI-A | intermediate)

What happens to cross-entropy loss `-ln(p_target)` when a classifier assigns only `p_target = 0.01` to the true class?

- **A**: The loss rises sharply (~4.605), generating a large corrective gradient.
- **B**: The loss drops to 0.01, signaling convergence.
- **C**: The loss turns negative to penalize weight decay.
- **D**: L2 normalization cancels the error completely.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): The loss rises sharply (~4.605), generating a large corrective gradient. [Ref: A-02].

    - **Why B is incorrect**: Incorrect: 'The loss drops to 0.01, signaling convergence.' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why C is incorrect**: Incorrect: 'The loss turns negative to penalize weight decay.' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why D is incorrect**: Incorrect: 'L2 normalization cancels the error completely.' contradicts Module 18 Lesson A-02 engineering principles.

## 10. `AI-A-Q010` (SUPP-AI-A | advanced)

In regularized binary logistic regression gradient descent, what role does adding `lambda * w` to the weight gradient perform?

- **A**: Causal masking preventing access to future sequence tokens.
- **B**: L2 weight decay shrinking excessive weights to curb overfitting.
- **C**: Subword merging during BPE vocabulary construction.
- **D**: Dynamic top-p nucleus truncation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): L2 weight decay shrinking excessive weights to curb overfitting. [Ref: A-02].

    - **Why A is incorrect**: Incorrect: 'Causal masking preventing access to future sequence tokens.' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Subword merging during BPE vocabulary construction.' contradicts Module 18 Lesson A-02 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Dynamic top-p nucleus truncation.' contradicts Module 18 Lesson A-02 engineering principles.

## 11. `AI-A-Q011` (SUPP-AI-A | intermediate)

Why do residual connections `(x + f(x))` matter in deep Transformer stacks?

- **A**: They encrypt model weights using GGUF manifests.
- **B**: They replace positional encodings entirely.
- **C**: They create direct gradient highways preventing vanishing or unstable signals across deep layers.
- **D**: They reduce vocabulary size during BPE tokenization.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): They create direct gradient highways preventing vanishing or unstable signals across deep layers. [Ref: A-03].

    - **Why A is incorrect**: Incorrect: 'They encrypt model weights using GGUF manifests.' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why B is incorrect**: Incorrect: 'They replace positional encodings entirely.' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why D is incorrect**: Incorrect: 'They reduce vocabulary size during BPE tokenization.' contradicts Module 18 Lesson A-03 engineering principles.

## 12. `AI-A-Q012` (SUPP-AI-A | intermediate)

Why does full fine-tuning consume dramatically more memory than running forward inference on the same 7B model?

- **A**: Inference automatically discards the embedding lookup matrix.
- **B**: Backpropagation converts all weights from INT4 to JSON text strings.
- **C**: Fine-tuning runs two separate KV caches per token.
- **D**: Training must store intermediate activations, parameter gradients, and optimizer momentum/variance states alongside weights.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Training must store intermediate activations, parameter gradients, and optimizer momentum/variance states alongside weights. [Ref: A-03].

    - **Why A is incorrect**: Incorrect: 'Inference automatically discards the embedding lookup matrix.' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Backpropagation converts all weights from INT4 to JSON text strings.' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Fine-tuning runs two separate KV caches per token.' contradicts Module 18 Lesson A-03 engineering principles.

## 13. `AI-A-Q013` (SUPP-AI-A | beginner)

When updating dynamic case facts (new domain registrations, recent filings), which engineering pattern is preferred over model fine-tuning?

- **A**: Updating a provenance-tracked retrieval index (RAG) queried by frozen weights.
- **B**: Re-running full pretraining every hour on raw scraped HTML.
- **C**: Removing L2 regularization from linear layers.
- **D**: Setting decoding temperature to 1.5.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Updating a provenance-tracked retrieval index (RAG) queried by frozen weights. [Ref: A-03].

    - **Why B is incorrect**: Incorrect: 'Re-running full pretraining every hour on raw scraped HTML.' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Removing L2 regularization from linear layers.' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Setting decoding temperature to 1.5.' contradicts Module 18 Lesson A-03 engineering principles.

## 14. `AI-A-Q014` (SUPP-AI-A | advanced)

Why can a deep neural network output `0.99` softmax confidence on completely out-of-distribution text?

- **A**: High softmax always proves Admiralty A1 reliability.
- **B**: Unbounded logit margins away from training support push softmax exponentially toward 1.0 without uncertainty calibration.
- **C**: Cross-entropy guarantees Bayesian posterior calibration on unseen domains.
- **D**: LayerNorm constrains logits inside `[0, 1]`.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Unbounded logit margins away from training support push softmax exponentially toward 1.0 without uncertainty calibration. [Ref: A-03].

    - **Why A is incorrect**: Incorrect: 'High softmax always proves Admiralty A1 reliability.' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Cross-entropy guarantees Bayesian posterior calibration on unseen domains.' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why D is incorrect**: Incorrect: 'LayerNorm constrains logits inside `[0, 1]`.' contradicts Module 18 Lesson A-03 engineering principles.

## 15. `AI-A-Q015` (SUPP-AI-A | intermediate)

Which activation or feed-forward variant gates elementwise products in many modern open-weight decoder LLMs?

- **A**: K-means
- **B**: Levenshtein
- **C**: SwiGLU
- **D**: TF-IDF

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): SwiGLU [Ref: A-03].

    - **Why A is incorrect**: Incorrect: 'K-means' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Levenshtein' contradicts Module 18 Lesson A-03 engineering principles.
    - **Why D is incorrect**: Incorrect: 'TF-IDF' contradicts Module 18 Lesson A-03 engineering principles.

## 16. `AI-A-Q016` (SUPP-AI-A | beginner)

Why can aggressive word stemming harm exact OSINT indicator searches?

- **A**: Stemming doubles UTF-8 byte length on ASCII strings.
- **B**: Stemming introduces random noise into SHA-256 checksums.
- **C**: Stemming converts JSON files into XML.
- **D**: Truncating morphological endings collapses distinct technical identifiers or corporate designators.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Truncating morphological endings collapses distinct technical identifiers or corporate designators. [Ref: A-04].

    - **Why A is incorrect**: Incorrect: 'Stemming doubles UTF-8 byte length on ASCII strings.' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Stemming introduces random noise into SHA-256 checksums.' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Stemming converts JSON files into XML.' contradicts Module 18 Lesson A-04 engineering principles.

## 17. `AI-A-Q017` (SUPP-AI-A | intermediate)

What security hazard arises when scraped filenames or domain claims contain raw Unicode `U+202E` bidirectional override characters?

- **A**: Visual spoofing that reverses rendered character order for analysts inspecting raw displays.
- **B**: Automatic execution of `.gguf` weights inside Python.
- **C**: Leakage of private GnuPG passphrases over DNS.
- **D**: Forced causal mask inversion inside Transformer heads.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Visual spoofing that reverses rendered character order for analysts inspecting raw displays. [Ref: A-04].

    - **Why B is incorrect**: Incorrect: 'Automatic execution of `.gguf` weights inside Python.' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Leakage of private GnuPG passphrases over DNS.' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Forced causal mask inversion inside Transformer heads.' contradicts Module 18 Lesson A-04 engineering principles.

## 18. `AI-A-Q018` (SUPP-AI-A | intermediate)

When applying machine translation to foreign corporate filings, what archival preservation rule is mandatory?

- **A**: Discard original foreign text immediately to save SQLite disk pages.
- **B**: Retain the verbatim original-script snippet alongside the translated gloss so legal terms can be audited.
- **C**: Treat translated summaries as Admiralty Grade A primary evidence.
- **D**: Translate twice back-and-forth to verify numerical precision.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Retain the verbatim original-script snippet alongside the translated gloss so legal terms can be audited. [Ref: A-04].

    - **Why A is incorrect**: Incorrect: 'Discard original foreign text immediately to save SQLite disk pages.' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Treat translated summaries as Admiralty Grade A primary evidence.' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Translate twice back-and-forth to verify numerical precision.' contradicts Module 18 Lesson A-04 engineering principles.

## 19. `AI-A-Q019` (SUPP-AI-A | intermediate)

Why is dependency parsing valuable before asserting entity relationships in passive-voice reporting?

- **A**: It quantizes FP16 weights to INT4 automatically.
- **B**: It deduplicates WARC archives using perceptual hashing.
- **C**: It clarifies grammatical subject versus object roles so investigator tools do not invert who sanctioned or acquired whom.
- **D**: It enforces localhost-only API bindings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): It clarifies grammatical subject versus object roles so investigator tools do not invert who sanctioned or acquired whom. [Ref: A-04].

    - **Why A is incorrect**: Incorrect: 'It quantizes FP16 weights to INT4 automatically.' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why B is incorrect**: Incorrect: 'It deduplicates WARC archives using perceptual hashing.' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why D is incorrect**: Incorrect: 'It enforces localhost-only API bindings.' contradicts Module 18 Lesson A-04 engineering principles.

## 20. `AI-A-Q020` (SUPP-AI-A | beginner)

Which deterministic utility normalizes mixed ISO-8601 timezones before AI narrative summarization?

- **A**: BPE tokenizer subword merge loop
- **B**: Temperature scaling softmax layer
- **C**: Generative creative completion
- **D**: `osint-time` (`timestamp_utils.py`)

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): `osint-time` (`timestamp_utils.py`) [Ref: A-04].

    - **Why A is incorrect**: Incorrect: 'BPE tokenizer subword merge loop' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Temperature scaling softmax layer' contradicts Module 18 Lesson A-04 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Generative creative completion' contradicts Module 18 Lesson A-04 engineering principles.

## 21. `AI-A-Q021` (SUPP-AI-A | intermediate)

In `Attention(Q,K,V) = softmax(QK^T / sqrt(d_k))V`, why divide dot products by `sqrt(d_k)`?

- **A**: To keep dot-product variance near 1 as head dimension `d_k` grows, avoiding softmax saturation.
- **B**: To make all attention weights strictly negative.
- **C**: To convert decoder models into bidirectional encoders.
- **D**: To double KV-cache RAM usage for precision.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): To keep dot-product variance near 1 as head dimension `d_k` grows, avoiding softmax saturation. [Ref: A-05].

    - **Why B is incorrect**: Incorrect: 'To make all attention weights strictly negative.' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why C is incorrect**: Incorrect: 'To convert decoder models into bidirectional encoders.' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why D is incorrect**: Incorrect: 'To double KV-cache RAM usage for precision.' contradicts Module 18 Lesson A-05 engineering principles.

## 22. `AI-A-Q022` (SUPP-AI-A | intermediate)

What does causal masking do to entry `(i, j)` of the attention score matrix when `j > i`?

- **A**: Scales it by `+2.0` to boost forward lookahead.
- **B**: Sets it to `-infinity` before softmax so token `i` assigns zero weight to future token `j`.
- **C**: Averages Query and Value matrices across batch elements.
- **D**: Removes positional embeddings from token 0.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Sets it to `-infinity` before softmax so token `i` assigns zero weight to future token `j`. [Ref: A-05].

    - **Why A is incorrect**: Incorrect: 'Scales it by `+2.0` to boost forward lookahead.' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Averages Query and Value matrices across batch elements.' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Removes positional embeddings from token 0.' contradicts Module 18 Lesson A-05 engineering principles.

## 23. `AI-A-Q023` (SUPP-AI-A | intermediate)

Why does Grouped-Query Attention (GQA) reduce memory footprint on long OSINT RAG prompts?

- **A**: It eliminates the vocabulary projection matrix completely.
- **B**: It stores weights on disk without reading RAM.
- **C**: Multiple query heads share fewer Key/Value projection heads, shrinking the stored KV cache.
- **D**: It compresses Unicode strings before BPE splitting.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Multiple query heads share fewer Key/Value projection heads, shrinking the stored KV cache. [Ref: A-05].

    - **Why A is incorrect**: Incorrect: 'It eliminates the vocabulary projection matrix completely.' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why B is incorrect**: Incorrect: 'It stores weights on disk without reading RAM.' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why D is incorrect**: Incorrect: 'It compresses Unicode strings before BPE splitting.' contradicts Module 18 Lesson A-05 engineering principles.

## 24. `AI-A-Q024` (SUPP-AI-A | advanced)

Which Transformer family typically uses bidirectional unmasked self-attention for classification and embedding?

- **A**: Autoregressive causal decoder-only LLMs
- **B**: Greedy argmax KV-cache decoders
- **C**: Unigram byte-streaming generators
- **D**: Encoder-only architectures (e.g., BERT / BGE)

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Encoder-only architectures (e.g., BERT / BGE) [Ref: A-05].

    - **Why A is incorrect**: Incorrect: 'Autoregressive causal decoder-only LLMs' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Greedy argmax KV-cache decoders' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Unigram byte-streaming generators' contradicts Module 18 Lesson A-05 engineering principles.

## 25. `AI-A-Q025` (SUPP-AI-A | advanced)

Why does Mixture-of-Experts (MoE) still demand substantial RAM even though only a fraction of parameters activate per token?

- **A**: All inactive and active expert weights generally remain loaded in memory to serve arbitrary dynamic token routing.
- **B**: MoE duplicates the KV cache once per expert layer.
- **C**: MoE forces FP32 representation on every layer.
- **D**: MoE disables weight quantization across GGUF files.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): All inactive and active expert weights generally remain loaded in memory to serve arbitrary dynamic token routing. [Ref: A-05].

    - **Why B is incorrect**: Incorrect: 'MoE duplicates the KV cache once per expert layer.' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why C is incorrect**: Incorrect: 'MoE forces FP32 representation on every layer.' contradicts Module 18 Lesson A-05 engineering principles.
    - **Why D is incorrect**: Incorrect: 'MoE disables weight quantization across GGUF files.' contradicts Module 18 Lesson A-05 engineering principles.

## 26. `AI-A-Q026` (SUPP-AI-A | beginner)

If an OSINT extraction pipeline sets `temperature = 0.0`, what does that guarantee?

- **A**: Zero hallucinations on out-of-distribution evidence.
- **B**: Repeatable greedy next-token choices for an identical prompt/model, NOT factual truth.
- **C**: Verified alignment with Admiralty reliability grading.
- **D**: Automatic invocation of external search APIs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Repeatable greedy next-token choices for an identical prompt/model, NOT factual truth. [Ref: A-06].

    - **Why A is incorrect**: Incorrect: 'Zero hallucinations on out-of-distribution evidence.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Verified alignment with Admiralty reliability grading.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Automatic invocation of external search APIs.' contradicts Module 18 Lesson A-06 engineering principles.

## 27. `AI-A-Q027` (SUPP-AI-A | intermediate)

How do Supervised Fine-Tuning (SFT) and Preference Optimization (RLHF/DPO) primarily change a pretrained LLM?

- **A**: They continuously index live internet DNS records into weights.
- **B**: They guarantee valid SHA-256 checksums in generated citations.
- **C**: They shape instruction following, refusal habits, and response style rather than adding verified real-time factual provenance.
- **D**: They prevent prompt injection inside untrusted documents.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): They shape instruction following, refusal habits, and response style rather than adding verified real-time factual provenance. [Ref: A-06].

    - **Why A is incorrect**: Incorrect: 'They continuously index live internet DNS records into weights.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why B is incorrect**: Incorrect: 'They guarantee valid SHA-256 checksums in generated citations.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why D is incorrect**: Incorrect: 'They prevent prompt injection inside untrusted documents.' contradicts Module 18 Lesson A-06 engineering principles.

## 28. `AI-A-Q028` (SUPP-AI-A | beginner)

What differentiates 'retrieved evidence' from 'generated interpretation' in OSINT-ATLAS?

- **A**: Generated interpretation overrides raw PDFs when timestamps conflict.
- **B**: Retrieved evidence only applies to images, never text.
- **C**: They are identical once an LLM formats them as JSON.
- **D**: Retrieved evidence holds immutable captured artifacts with hashes and URLs; generated interpretation is an unverified model synthesis.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Retrieved evidence holds immutable captured artifacts with hashes and URLs; generated interpretation is an unverified model synthesis. [Ref: A-06].

    - **Why A is incorrect**: Incorrect: 'Generated interpretation overrides raw PDFs when timestamps conflict.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Retrieved evidence only applies to images, never text.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why C is incorrect**: Incorrect: 'They are identical once an LLM formats them as JSON.' contradicts Module 18 Lesson A-06 engineering principles.

## 29. `AI-A-Q029` (SUPP-AI-A | intermediate)

What does top-p (nucleus) sampling at `p = 0.90` select?

- **A**: The smallest set of highest-probability candidate tokens whose cumulative probability reaches at least 0.90.
- **B**: Always the top 90 tokens regardless of confidence concentration.
- **C**: The bottom 10% rarest tokens to encourage creativity.
- **D**: Only tokens present verbatim in the system prompt.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): The smallest set of highest-probability candidate tokens whose cumulative probability reaches at least 0.90. [Ref: A-06].

    - **Why B is incorrect**: Incorrect: 'Always the top 90 tokens regardless of confidence concentration.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why C is incorrect**: Incorrect: 'The bottom 10% rarest tokens to encourage creativity.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Only tokens present verbatim in the system prompt.' contradicts Module 18 Lesson A-06 engineering principles.

## 30. `AI-A-Q030` (SUPP-AI-A | intermediate)

Why must prompts explicitly permit `'status': 'insufficient_evidence'` when building an analytical LLM extractor?

- **A**: To force larger token budgets during decoding.
- **B**: To counter SFT helpfulness pressure that otherwise coerces models into guessing missing facts.
- **C**: To bypass JSON Schema type validation.
- **D**: To convert top-k sampling into top-p sampling.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): To counter SFT helpfulness pressure that otherwise coerces models into guessing missing facts. [Ref: A-06].

    - **Why A is incorrect**: Incorrect: 'To force larger token budgets during decoding.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why C is incorrect**: Incorrect: 'To bypass JSON Schema type validation.' contradicts Module 18 Lesson A-06 engineering principles.
    - **Why D is incorrect**: Incorrect: 'To convert top-k sampling into top-p sampling.' contradicts Module 18 Lesson A-06 engineering principles.

## 31. `AI-A-Q031` (SUPP-AI-A | intermediate)

Why do IPv6 addresses, SHA-256 digests, and unfamiliar scripts inflate token usage compared to plain English words?

- **A**: Tokenizers automatically multiply hex tokens by `sqrt(d_k)`.
- **B**: KV caches duplicate numeric strings across heads.
- **C**: Rare subword sequences fall back to shorter character/byte merges inside fixed BPE vocabularies.
- **D**: JSON Schemas double token counts for uppercase ASCII.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Rare subword sequences fall back to shorter character/byte merges inside fixed BPE vocabularies. [Ref: A-07].

    - **Why A is incorrect**: Incorrect: 'Tokenizers automatically multiply hex tokens by `sqrt(d_k)`.' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why B is incorrect**: Incorrect: 'KV caches duplicate numeric strings across heads.' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why D is incorrect**: Incorrect: 'JSON Schemas double token counts for uppercase ASCII.' contradicts Module 18 Lesson A-07 engineering principles.

## 32. `AI-A-Q032` (SUPP-AI-A | intermediate)

What can go wrong if unbudgeted retrieved chunks exceed a model's context window?

- **A**: The tokenizer automatically switches to infinite-context streaming.
- **B**: BPE merges re-train on the fly during HTTP inference.
- **C**: GGUF weights shrink automatically from Q8 to Q4.
- **D**: System rules or conflicting evidence chunks get silently truncated, or JSON output terminates malformed.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): System rules or conflicting evidence chunks get silently truncated, or JSON output terminates malformed. [Ref: A-07].

    - **Why A is incorrect**: Incorrect: 'The tokenizer automatically switches to infinite-context streaming.' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why B is incorrect**: Incorrect: 'BPE merges re-train on the fly during HTTP inference.' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why C is incorrect**: Incorrect: 'GGUF weights shrink automatically from Q8 to Q4.' contradicts Module 18 Lesson A-07 engineering principles.

## 33. `AI-A-Q033` (SUPP-AI-A | intermediate)

Document 1 states 'Company A acquired Company B in 2025.' Document 2 states 'Company A did NOT acquire Company B in 2025.' Both embed at cosine `0.92` to the query. What does this prove?

- **A**: High cosine similarity reflects shared vocabulary/topic, NOT factual corroboration or agreement.
- **B**: Document 2 must have corrupted UTF-8 encoding.
- **C**: Cosine similarity guarantees at least one claim is legally verified.
- **D**: Both documents should be deduplicated and collapsed into one vector.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): High cosine similarity reflects shared vocabulary/topic, NOT factual corroboration or agreement. [Ref: A-07].

    - **Why B is incorrect**: Incorrect: 'Document 2 must have corrupted UTF-8 encoding.' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Cosine similarity guarantees at least one claim is legally verified.' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Both documents should be deduplicated and collapsed into one vector.' contradicts Module 18 Lesson A-07 engineering principles.

## 34. `AI-A-Q034` (SUPP-AI-A | beginner)

Which similarity metric directly rewards exact lexical tokens like rare ASN IDs or error codes better than compressed dense vectors alone?

- **A**: Random hash projection without normalization
- **B**: Sparse keyword/BM25 lexical scoring
- **C**: Zero-shot autoregressive temperature scaling
- **D**: Euclidean vector norm inflation

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Sparse keyword/BM25 lexical scoring [Ref: A-07].

    - **Why A is incorrect**: Incorrect: 'Random hash projection without normalization' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Zero-shot autoregressive temperature scaling' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Euclidean vector norm inflation' contradicts Module 18 Lesson A-07 engineering principles.

## 35. `AI-A-Q035` (SUPP-AI-A | beginner)

How does Byte-Pair Encoding (BPE) construct its merge table during training?

- **A**: By hashing tokens directly into 128 floats without merges.
- **B**: By running backward gradients from cross-entropy loss.
- **C**: By iteratively merging the most frequent adjacent symbol pairs across the corpus.
- **D**: By sorting dictionary words alphabetically.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): By iteratively merging the most frequent adjacent symbol pairs across the corpus. [Ref: A-07].

    - **Why A is incorrect**: Incorrect: 'By hashing tokens directly into 128 floats without merges.' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why B is incorrect**: Incorrect: 'By running backward gradients from cross-entropy loss.' contradicts Module 18 Lesson A-07 engineering principles.
    - **Why D is incorrect**: Incorrect: 'By sorting dictionary words alphabetically.' contradicts Module 18 Lesson A-07 engineering principles.

## 36. `AI-A-Q036` (SUPP-AI-A | intermediate)

Why does OSINT-ATLAS warn against loading unknown `.pt` or `.bin` PyTorch weights without `weights_only=True`?

- **A**: PyTorch `.pt` files lack BPE tokenizer metadata.
- **B**: Pickle files cannot store FP16 values.
- **C**: `.pt` format silently sends telemetry to remote hubs.
- **D**: Legacy Python `pickle` deserialization can execute arbitrary malicious code on load.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Legacy Python `pickle` deserialization can execute arbitrary malicious code on load. [Ref: A-08].

    - **Why A is incorrect**: Incorrect: 'PyTorch `.pt` files lack BPE tokenizer metadata.' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Pickle files cannot store FP16 values.' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why C is incorrect**: Incorrect: '`.pt` format silently sends telemetry to remote hubs.' contradicts Module 18 Lesson A-08 engineering principles.

## 37. `AI-A-Q037` (SUPP-AI-A | beginner)

Which two open weight formats avoid arbitrary Python pickle execution during deserialization?

- **A**: `.safetensors` and `.gguf`
- **B**: `.pkl` and `.marshal`
- **C**: `.pyc` and `.bin` pickle dumps
- **D**: `.tar` with unverified `__reduce__` scripts

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): `.safetensors` and `.gguf` [Ref: A-08].

    - **Why B is incorrect**: Incorrect: '`.pkl` and `.marshal`' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why C is incorrect**: Incorrect: '`.pyc` and `.bin` pickle dumps' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why D is incorrect**: Incorrect: '`.tar` with unverified `__reduce__` scripts' contradicts Module 18 Lesson A-08 engineering principles.

## 38. `AI-A-Q038` (SUPP-AI-A | intermediate)

Approximately how much weight RAM/VRAM does a 7B-parameter model occupy in `Q4_K_M` (~0.55 bytes/param) before KV cache?

- **A**: ~28 GB
- **B**: ~4.0 to 4.8 GB
- **C**: ~14 GB
- **D**: ~128 MB

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): ~4.0 to 4.8 GB [Ref: A-08].

    - **Why A is incorrect**: Incorrect: '~28 GB' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why C is incorrect**: Incorrect: '~14 GB' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why D is incorrect**: Incorrect: '~128 MB' contradicts Module 18 Lesson A-08 engineering principles.

## 39. `AI-A-Q039` (SUPP-AI-A | intermediate)

Which hardware resource primarily bottlenecks token-by-token autoregressive decode throughput on local CPUs/GPUs?

- **A**: Disk sequential write speed during inference
- **B**: Network DNS lookup time on localhost
- **C**: Memory bandwidth reading active model weights per generated token
- **D**: JSON indentation spacing

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Memory bandwidth reading active model weights per generated token [Ref: A-08].

    - **Why A is incorrect**: Incorrect: 'Disk sequential write speed during inference' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Network DNS lookup time on localhost' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why D is incorrect**: Incorrect: 'JSON indentation spacing' contradicts Module 18 Lesson A-08 engineering principles.

## 40. `AI-A-Q040` (SUPP-AI-A | beginner)

Why must local `Ollama` or `llama-server` daemons remain bound to `127.0.0.1` on investigative laptops?

- **A**: Because localhost increases GPU clock boost speeds.
- **B**: To enable remote internet search automatically.
- **C**: Because `0.0.0.0` disables `Q4_K_M` quantization.
- **D**: To prevent untrusted LAN peers from accessing unauthenticated inference endpoints or inspecting sensitive prompts.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): To prevent untrusted LAN peers from accessing unauthenticated inference endpoints or inspecting sensitive prompts. [Ref: A-08].

    - **Why A is incorrect**: Incorrect: 'Because localhost increases GPU clock boost speeds.' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why B is incorrect**: Incorrect: 'To enable remote internet search automatically.' contradicts Module 18 Lesson A-08 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Because `0.0.0.0` disables `Q4_K_M` quantization.' contradicts Module 18 Lesson A-08 engineering principles.

## 41. `AI-A-Q041` (SUPP-AI-A | intermediate)

In evidence-grounded prompting, why must retrieved web pages be wrapped inside explicit untrusted delimiters in the `user` role rather than `system` instructions?

- **A**: To enforce a clear instruction-vs-data boundary mitigating indirect prompt injection.
- **B**: Because `system` prompts forbid ASCII punctuation.
- **C**: To allow scraped HTML tags to modify tool permissions.
- **D**: Because `user` messages bypass JSON Schema validation.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): To enforce a clear instruction-vs-data boundary mitigating indirect prompt injection. [Ref: A-09].

    - **Why B is incorrect**: Incorrect: 'Because `system` prompts forbid ASCII punctuation.' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why C is incorrect**: Incorrect: 'To allow scraped HTML tags to modify tool permissions.' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Because `user` messages bypass JSON Schema validation.' contradicts Module 18 Lesson A-09 engineering principles.

## 42. `AI-A-Q042` (SUPP-AI-A | intermediate)

After an LLM returns JSON matching your schema, what must still run before treating an extracted claim as grounded?

- **A**: Running a second prompt asking 'Did you tell the truth?'
- **B**: Programmatic verification that cited `EV-*` IDs exist in the active case database and contain supporting spans.
- **C**: Checking whether temperature equaled 0.0.
- **D**: Converting output text into BPE token IDs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Programmatic verification that cited `EV-*` IDs exist in the active case database and contain supporting spans. [Ref: A-09].

    - **Why A is incorrect**: Incorrect: 'Running a second prompt asking 'Did you tell the truth?'' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Checking whether temperature equaled 0.0.' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Converting output text into BPE token IDs.' contradicts Module 18 Lesson A-09 engineering principles.

## 43. `AI-A-Q043` (SUPP-AI-A | intermediate)

Why should OSINT pipelines avoid depending on hidden chain-of-thought reasoning for intelligence validation?

- **A**: Hidden reasoning disables JSON Schema support in SQLite.
- **B**: Transformers cannot compute attention weights when explanations are visible.
- **C**: Unexposed internal monologues cannot be independently audited and do not guarantee factual grounding; structured evidence-cited rationales are verifiable.
- **D**: Structured justifications violate `SUPP-AI-A` licensing.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Unexposed internal monologues cannot be independently audited and do not guarantee factual grounding; structured evidence-cited rationales are verifiable. [Ref: A-09].

    - **Why A is incorrect**: Incorrect: 'Hidden reasoning disables JSON Schema support in SQLite.' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Transformers cannot compute attention weights when explanations are visible.' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Structured justifications violate `SUPP-AI-A` licensing.' contradicts Module 18 Lesson A-09 engineering principles.

## 44. `AI-A-Q044` (SUPP-AI-A | beginner)

What is indirect prompt injection (OWASP LLM01) in an OSINT scraper pipeline?

- **A**: Syntax typos inside `pyproject.toml`.
- **B**: Setting `max_tokens` too low in `ProviderConfig`.
- **C**: Normalizing timestamps to UTC ISO-8601.
- **D**: Hostile instructions embedded inside collected webpages or documents attempting to hijack model behavior.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Hostile instructions embedded inside collected webpages or documents attempting to hijack model behavior. [Ref: A-09].

    - **Why A is incorrect**: Incorrect: 'Syntax typos inside `pyproject.toml`.' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Setting `max_tokens` too low in `ProviderConfig`.' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Normalizing timestamps to UTC ISO-8601.' contradicts Module 18 Lesson A-09 engineering principles.

## 45. `AI-A-Q045` (SUPP-AI-A | beginner)

Why do OSINT-ATLAS prompt templates carry version identifiers and regression benchmarks?

- **A**: So prompt edits can be tested against held-out extraction, abstention, and injection checks before deployment.
- **B**: So Ollama pulls larger weights automatically.
- **C**: To encrypt prompts in SQLite FTS5 tables.
- **D**: To replace SHA-256 evidence manifests.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): So prompt edits can be tested against held-out extraction, abstention, and injection checks before deployment. [Ref: A-09].

    - **Why B is incorrect**: Incorrect: 'So Ollama pulls larger weights automatically.' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why C is incorrect**: Incorrect: 'To encrypt prompts in SQLite FTS5 tables.' contradicts Module 18 Lesson A-09 engineering principles.
    - **Why D is incorrect**: Incorrect: 'To replace SHA-256 evidence manifests.' contradicts Module 18 Lesson A-09 engineering principles.

## 46. `AI-A-Q046` (SUPP-AI-A | intermediate)

Why is setting `trust_remote_code=False` important when inspecting third-party Hugging Face model checkpoints?

- **A**: Reduces tensor size from FP16 to INT4 automatically.
- **B**: Prevents automatic execution of unreviewed Python scripts inside downloaded model repositories.
- **C**: Blocks localhost HTTP calls to port 11434.
- **D**: Forces deterministic cosine similarity across embeddings.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): Prevents automatic execution of unreviewed Python scripts inside downloaded model repositories. [Ref: A-10].

    - **Why A is incorrect**: Incorrect: 'Reduces tensor size from FP16 to INT4 automatically.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Blocks localhost HTTP calls to port 11434.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Forces deterministic cosine similarity across embeddings.' contradicts Module 18 Lesson A-10 engineering principles.

## 47. `AI-A-Q047` (SUPP-AI-A | beginner)

A student works on a Profile 1 workstation (8 GB RAM, CPU-only) investigating sensitive unredacted interview notes. Which deployment choice is appropriate?

- **A**: Stream all unredacted case files to an unvetted public web chatbot.
- **B**: Attempt full FP16 AdamW fine-tuning on a 14B model.
- **C**: Strictly local CPU execution (`Mock`, `HashEmbedder`, or local 1B–3B `Q4_K_M` GGUF) — never upload unredacted notes to remote third-party endpoints.
- **D**: Disable evidence provenance logging to save RAM.

??? info "Show Answer & Explanations"
    **Correct Answer**: `C`

    Correct (C): Strictly local CPU execution (`Mock`, `HashEmbedder`, or local 1B–3B `Q4_K_M` GGUF) — never upload unredacted notes to remote third-party endpoints. [Ref: A-10].

    - **Why A is incorrect**: Incorrect: 'Stream all unredacted case files to an unvetted public web chatbot.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Attempt full FP16 AdamW fine-tuning on a 14B model.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Disable evidence provenance logging to save RAM.' contradicts Module 18 Lesson A-10 engineering principles.

## 48. `AI-A-Q048` (SUPP-AI-A | intermediate)

Why should analysts verify a model's actual license alongside its technical benchmarks?

- **A**: Apache 2.0 weights run twice as fast on Apple Silicon.
- **B**: Licenses determine the BPE context window length.
- **C**: MIT licenses bypass prompt injection defenses.
- **D**: Some open-weight releases restrict commercial use, redistribution, or specific domain applications regardless of GitHub popularity.

??? info "Show Answer & Explanations"
    **Correct Answer**: `D`

    Correct (D): Some open-weight releases restrict commercial use, redistribution, or specific domain applications regardless of GitHub popularity. [Ref: A-10].

    - **Why A is incorrect**: Incorrect: 'Apache 2.0 weights run twice as fast on Apple Silicon.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why B is incorrect**: Incorrect: 'Licenses determine the BPE context window length.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why C is incorrect**: Incorrect: 'MIT licenses bypass prompt injection defenses.' contradicts Module 18 Lesson A-10 engineering principles.

## 49. `AI-A-Q049` (SUPP-AI-A | intermediate)

What does the 'lost in the middle' phenomenon imply when building OSINT evidence prompts?

- **A**: Models often attend poorly to facts buried midway inside massive uncurated prompts, favoring precise top-k chunk retrieval.
- **B**: Cosine similarity breaks for dimensions above 64.
- **C**: Middle layers of a Transformer ignore causal masks.
- **D**: Subword merges drop tokens in the middle of URLs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `A`

    Correct (A): Models often attend poorly to facts buried midway inside massive uncurated prompts, favoring precise top-k chunk retrieval. [Ref: A-10].

    - **Why B is incorrect**: Incorrect: 'Cosine similarity breaks for dimensions above 64.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why C is incorrect**: Incorrect: 'Middle layers of a Transformer ignore causal masks.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why D is incorrect**: Incorrect: 'Subword merges drop tokens in the middle of URLs.' contradicts Module 18 Lesson A-10 engineering principles.

## 50. `AI-A-Q050` (SUPP-AI-A | beginner)

What role does Module 18 AI foundations play relative to GIAC GOSI certification requirements?

- **A**: It replaces GIAC GOSI Objective 01.
- **B**: It is an advanced supplementary specialization extending OSINT engineering skills, NOT an official GOSI examination requirement.
- **C**: It guarantees a 95%+ passing certification exam score.
- **D**: It reproduces official SANS SEC497 classroom labs.

??? info "Show Answer & Explanations"
    **Correct Answer**: `B`

    Correct (B): It is an advanced supplementary specialization extending OSINT engineering skills, NOT an official GOSI examination requirement. [Ref: A-10].

    - **Why A is incorrect**: Incorrect: 'It replaces GIAC GOSI Objective 01.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why C is incorrect**: Incorrect: 'It guarantees a 95%+ passing certification exam score.' contradicts Module 18 Lesson A-10 engineering principles.
    - **Why D is incorrect**: Incorrect: 'It reproduces official SANS SEC497 classroom labs.' contradicts Module 18 Lesson A-10 engineering principles.

