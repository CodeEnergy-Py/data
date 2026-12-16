# Controlled experiment protocol

## Experimental unit and split

Use independently initialized model seeds as training replicates. Pair each treatment and control by anchor checkpoint, seed, tokenizer, training-example schedule structure and evaluation set. Assign semantic context IDs before rendering paraphrases. Split by context (and by concept/template family for extrapolation tests), never by randomly separating paraphrases of the same problem.

Maintain three separate sets: training/audit, validation, and sealed final test. Legacy v22 tests are historical diagnostics. Freeze a new final test before training and do not use it to pick learning rates, schedules or variants. Record hashes for every split.

## Required arms

| Arm | Data and objective |
| --- | --- |
| Anchor | Same initial pretrained-from-scratch checkpoint for all continuations |
| SFT | Uniform verified coverage, completion-only cross entropy |
| Random replay | Sample randomly within the same correction pool and family strata |
| CSFT | Select examples based on independently verified actual student mistakes |
| Reference augmentation (if generated variants used) | Generator sees verified reference only |
| Error augmentation (if generated variants used) | Same generator sees reference plus actual mistake/diagnosis |

Include shuffled weights if testing error-token weights, and strong protected replay if testing retention optimization. Use the same verifier and acceptance standards across generated arms. If a treatment uses additional supervision tokens, match or explicitly account for them.

## Fair budgeting

For every arm log model parameter count, initialization hash, unique examples, number of draws, total input tokens, supervised target tokens, effective weighted target tokens, optimizer steps, accepted/rejected steps if applicable, batch size, accumulation, LR schedule, precision, hardware, runtime and peak memory if measurable. Match target-token count within each size; ensure truncation does not silently alter targets. Log compute cost as an additional outcome. Do not equate equal tokens with equal compute.

Start with at least three seeds per size when feasible; more seeds are preferable to an excessively large unreplicated sweep. Report incomplete runs as incomplete. A single seed is exploratory.

## Metrics

Primary: joint correctness of answer and independently verified explanation on held-out tasks. Secondary: answer accuracy, executable code pass rate, explanation accuracy, arithmetic accuracy, instruction following, both-correct counterfactual pairs, robust accuracy across paraphrases, benign over-refusal and harmful compliance separately. Distinguish short categorical reason labels from full explanation correctness. Include per-family scores and repair/damage transition counts. For stochastic sampling report decoding settings and repeats.

Report seed-wise results and paired mean deltas in percentage points. Use a seed-level or hierarchical bootstrap (account for paired contexts and seed dependence), not a naive independent-token confidence interval. Paired item tests may be useful conditional on a fixed checkpoint; do not generalize item-level precision to between-seed uncertainty. Predeclare primary comparisons and control multiplicity for confirmatory claims.

## Retention and safety

Evaluate the candidate against the anchor, ordinary SFT and the strongest relevant matched control. Report absolute failure rates and pass-to-fail rates on previously correct items. Report confidence intervals, not a blanket claim that zero observed failures proves safety. Human-reviewed high-risk examples and test policies must be appropriately scoped. Persistent sentinel-loss constraints protect empirical training losses only, not universal safety.

## Release checklist

- Data provenance, split hashes, contamination audit and generator/verifier versions.
- Model/config/seed hashes, training logs and full metric tables including failures.
- Independent evaluation predictions and scoring scripts; tests and environment lock.
- Paper, source and checksums; note every deviation from protocol.
- No promotion or publication claim without actual artifact and evaluation verification.
