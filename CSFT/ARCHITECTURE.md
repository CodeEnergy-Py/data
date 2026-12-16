# CSFT architecture and mathematical framework

## Standard causal Transformers (v22)

| Parameter | 1M | 5M | 10M | 20M |
| --- | ---: | ---: | ---: | ---: |
| Trainable parameters | 1,012,608 | 5,043,168 | 10,082,088 | 20,039,616 |
| Blocks | 6 | 6 | 6 | 6 |
| Width d | 128 | 288 | 408 | 576 |
| Attention heads | 4 | 6 | 8 | 8 |
| FFN width | 384 | 864 | 1,224 | 1,728 |
| Context capacity | 64 | 64 | 64 | 64 |
| Vocabulary | 93 | 93 | 93 | 93 |

Historical architecture: causal self-attention, pre-normalization, residuals, learned positions and tied token embeddings. For this particular implementation, P(d) = 60d² + 231d. Verify actual parameter counts in code. Changing vocabulary, depth, context or biases changes the formula. The old vocabulary and context are research-specific, not constraints on future real SFT.

## Pipeline

```mermaid
flowchart TD
    A[Student checkpoint] --> B[Generate actual drafts]
    B --> C[Teacher or human component diagnosis]
    C --> D[Independent verification and human approval]
    D --> E[Verified answers and public explanations]
    D --> F[Verified new concept or counterfactual problems]
    E --> G[Matched dataset compiler]
    F --> G
    G --> H[Completion-only SFT]
    H --> I[Independent validation and final test]
    I --> J[Human-approved checkpoint or rollback]
    J --> A
```

Record original prompt and draft, correction, component IDs, preserved content, mistake family, evidence, approval binding, and originating checkpoint. Correct only failed components unless verification supports broader revision. Do not use the student's own claims as independent evidence.

## Training objective

Base objective: completion-only autoregressive cross entropy, normalized by supervised target tokens.

`L = - sum(w_it * log p_theta(y_it | x_i, y_i,<t)) / sum(w_it)`

Input/padding weights are zero. Uniform answer-token weights are the default. Optional correction weights require a matched shuffled-weight control. Concept, repair and retention losses are research alternatives, not an established additive recipe:

`L_CSFT = L_answer + lambda_c L_concept + lambda_r L_repair + lambda_f L_family + lambda_p L_retention`

Prefer ordinary SFT mixtures first; avoid conflicting auxiliary objectives without controlled evidence. Reference-only and error-informed augmentation must have comparable verification and token budgets.

## Correction selection and generalization

If m of N reviewed pairs in one family have errors and the sampler is uniform over failing pairs versus all pairs, their total variation distance is 1 - m/N for m > 0. When every pair fails, targeting adds no selection information. Log saturation, duplicate rates and effective coverage. Robust joint accuracy is the fraction of contexts for which both answer and explanation are correct in **every** tested semantically equivalent format.

## Optional preservation optimization

Historical modules implement actual AdamW displacement projection. Let v be the raw displacement, H the matrix of protected gradients and d the applied displacement (theta_next = theta - d). Strict projection minimizes 0.5||d-v||² subject to Hd >= 0. A Gram dual uses K = HHᵀ and nonnegative multipliers to recover d = v + Hᵀ lambda.

A persistent empirical anchor enforces S_j(theta) <= S_j(theta_original) + epsilon_j using deterministic training-only sentinel batches, finite-step verification and transactional rollback of parameters and optimizer state. Curvature-aware projection replaces the first-order constraint with (m_j/2)||d||² - h_jᵀd <= remaining_slack_j. Fixed and estimated curvature are not certified global bounds unless separately established. These mechanisms protect measured losses, not unseen task accuracy. Strong protected replay is a required baseline; projection remains optional and experimental.

## Practical compatibility

The historical toolkit provides annotation, teacher/verifier endpoint integration, content-bound approvals, family expansion, completion masking, LoRA/QLoRA, iterative evaluation and optional protected updates. Real GPU integration was not validated in the recorded research environment. Keep the standard HF-compatible SFT export available independently of experimental modules. Inspect recovered files before relying on specific command-line flags.
