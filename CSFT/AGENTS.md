# CSFT coding-agent instructions

Scope: this directory and its restored CSFT source tree. Do not modify unrelated projects in the parent repository. These instructions describe the research owner's intended workflow; follow the active user's explicit requests and the environment's permissions.

## Before editing

1. Read README, HANDOFF, ROADMAP, ARCHITECTURE, EXPERIMENT_PROTOCOL, RESULTS and REPRODUCTION.
2. Inventory available files, hardware, dependencies, git status and existing runs. Distinguish files actually present from historical paths mentioned in documentation.
3. Recover and verify the latest complete toolkit (v0.15) and checkpoints if available. Preserve originals. Do not silently substitute synthetic fixtures for missing historical assets.
4. State the next concrete experiment, comparison arms, budgets, seeds, and evaluation split before launching. Record a config and its digest.

## Research priorities

- Keep the four-model suite: 1M, 5M, 10M and 20M. Train from fresh initialization for clean scaling comparisons; use saved anchors only for clearly labeled continuation experiments.
- Improve correction-data quality and generalization before inventing additional optimizers. Ordinary completion-only SFT, matched random replay, and reference-only augmentation are mandatory strong controls when applicable.
- Use actual student drafts. Diagnose errors at answer, code, explanation and policy-decision level. Keep correct components; verify corrections and generated variants independently. Human approval is required by default for real collected records.
- Separate model selection from final test evaluation. Use validation to select hyperparameters, data mixtures and checkpoints. Never train on held-out examples or their semantic equivalents.
- Match target-token exposure within a model size, and also log all processed tokens, updates, wall time, hardware and estimated compute. Do not describe a token-matched cross-size study as compute-matched.

## Implementation standards

Use small, testable modules and explicit configurations. Retain the existing SFT JSONL interface. Validate schemas, unique IDs, split disjointness, reproducible sampling and checkpoint compatibility. Save atomically; use non-pickle formats where practical, and never load untrusted serialized model objects. Maintain existing test coverage and add tests for every new behavior and failure mode. If an experiment cannot finish within the active execution environment, save a resumable state and report precisely what finished. Never invent training progress, measurements or artifacts.

## Reporting

Each new release includes code, config, seed-level metrics, dataset provenance, raw predictions, runtime logs, dependency versions, checksums, and a paper update. Report absolute scores, paired deltas in percentage points, negative outcomes and uncertainty. Distinguish verified implementation, mock tests, actual training, and hypotheses. Only claim improvement over ordinary SFT or random replay when the matching comparison supports it. A synthetic permission task is not a comprehensive safety evaluation.

## Security and publication

Do not request or commit credentials, private prompts, API keys or personal data. Do not execute arbitrary model-generated code outside a restricted no-network sandbox. Do not bypass repository or file access controls. Verify file hashes, licensing and publication rights before pushing to the public repository. Large assets belong in versioned release storage or an authorized artifact store, not ordinary Git history. Do not overwrite or delete previous artifacts without explicit authorization.
