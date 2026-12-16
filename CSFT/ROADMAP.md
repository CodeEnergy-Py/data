# Research and engineering roadmap

All milestones below are proposed unless RESULTS explicitly records completed evidence. Advance by verified milestones, not by arbitrary version numbers.

| Priority | Deliverable | Acceptance evidence |
| --- | --- | --- |
| P0 | Recover and validate source, data and checkpoints | SHA-256 manifest, source tree inventory, tests and baseline predictions |
| P1 | Stronger dataset and evaluation | Versioned tokenizer/schema, executable code checks, mathematical oracles, disjoint context/family/template splits, fresh final test |
| P2 | Four-scale budget study | Fresh anchors, nested training schedules, validation-only LR selection, measured token and compute budgets |
| P3 | Correction-specific signal | Matched controls with the same verified pool, exposure count and family mix; quantify selection saturation |
| P4 | Concept-level supervision | Verified transferable explanations and contrastive variants; random/reference-only controls; unseen concept and wording evaluations |
| P5 | Practical SFT integration | Approved correction JSONL compiler, completion masking, optional weights, adapter continuation, reproducible local workflow |
| P6 | Iterative training and retention | Frozen validation selection, independent final tests per promotion, rollback, protected replay, persistent audit history |
| P7 | Pretrained-model confirmation | Authorized pretrained model, actual GPU/LoRA runs, independent real-task evaluation and safety audit |

## Candidate budget sweep

Start with 40k, 80k and 160k supervised target tokens as exploratory common-budget points. Larger capacity-dependent budgets can then be added if the validation learning curves justify them. Keep schedule prefixes nested within each size and seed. Report total processed tokens separately; avoid treating supervised tokens per parameter as a pretraining compute-optimal scaling law. Budget numbers are starting choices, not established optima.

## Candidate supervision improvements

First test a verified concept-level SFT arm that mixes direct answers with concise public explanations and new problems targeting the diagnosed misconception. Compare it against equally diverse reference-only generated examples, with equal review quality, token exposure and skill-family coverage. Include no-error examples to measure whether correction targeting actually helps. Avoid training on hidden reasoning traces or unverified rationalizations.

For coding, add independently written executable tests (including edge cases) and judge code and explanations separately. For math, verify numerical answers and explicit public derivation steps. For safety, include legitimate requests that should be answered as well as requests requiring refusal or redirection; compare both error types and never infer real-world safety from toy labels.

## Stop/go criteria

A candidate may move to the next stage only if the experiment is reproducible and no disqualifying evaluation contamination is found. For a claimed performance improvement, require a positive paired effect against standard SFT **and** the strongest matched control on the predeclared primary metric, with uncertainty reported. No capability or safety gate may be waived merely because aggregate accuracy increased. If inconclusive, report inconclusive and investigate the failure rather than promote by default.
