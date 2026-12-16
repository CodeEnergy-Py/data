# Historical results and interpretation

These values are transcribed from the documented v22 research conversation and are not newly computed by this handoff. The repository has a small [results ZIP](v22-results-sample.zip); full raw data and weights must be recovered before independent reproduction. Latest complete toolkit v0.15 reported 179 passing software tests. v23 is incomplete.

## V22 fresh training with expanded data

One initialization per architecture, 3,360 base examples, 960 correction-audit examples, 32,000 initial plus 8,000 continuation supervised target tokens. 400 original held-out prompts per model; joint answer and categorical explanation-label accuracy.

| Model | Anchor | Standard SFT | Random replay | CSFT | CSFT - random (pp) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1M | 77.25% | 85.25% | 85.75% | 83.50% | -2.25 |
| 5M | 71.50% | 81.50% | 82.25% | 79.25% | -3.00 |
| 10M | 69.25% | 78.75% | 80.75% | 80.25% | -0.50 |
| 20M | 69.50% | 73.75% | 75.75% | 73.75% | -2.00 |

### Alternate-order test (same 400 contexts)

| Model | Standard SFT | Random replay | CSFT | CSFT - random (pp) |
| --- | ---: | ---: | ---: | ---: |
| 1M | 67.50% | 64.00% | 60.00% | -4.00 |
| 5M | 60.50% | 63.00% | 60.25% | -2.75 |
| 10M | 65.75% | 67.75% | 67.00% | -0.75 |
| 20M | 66.00% | 67.00% | 66.25% | -0.75 |

CSFT original-test coding/arithmetic joint scores were 68/66, 64/53, 62/59 and 49/46 percent respectively. Complexity and permission labels reached 100% in all four CSFT arms; these simple tasks are saturated and do not demonstrate comprehensive reasoning or safety.

The previous v21 CSFT continuation results were 81.75%, 77.00%, 67.25% on the original test (1M/5M/10M). V22 improved those scores, but training data, initialization, schedule, and precision also changed. The improvement cannot be credited to mistake selection alone.

## Research history and failure modes

- Early synthetic studies: verified diverse augmentation generally helped more consistently than targeted replay. Critic/revision objectives sometimes degraded first-pass answers.
- v13–17: projected AdamW, Gram and persistent anchor constraints were tested primarily on 62-parameter classifiers. Projection sometimes preserved empirical losses and auxiliary accuracy but stronger replay often matched or exceeded answer performance. Affine budget spending stalled; curvature-aware steps restored acceptance but did not beat strong replay.
- v18: counterfactual error-pair selection often saturated or failed to beat matched random pairing; short reason-label accuracy is not full explanation quality.
- v19: 1M models; weighted wrong components underperformed shuffled weights. v20: 1M/5M/10M scaling at small matched budgets, inconsistent correction-specific benefits. v21: longer and diversified continuation improved familiar formats, but random replay beat CSFT on unseen ordering.
- v22: four fresh sizes with larger pool, no correction-specific advantage over random replay. Larger models received far fewer supervised tokens per parameter; undertraining is a hypothesis, not a demonstrated causal explanation.

## Bottom line

No reliable improvement over strong ordinary SFT or matched random replay across all sizes has been established. No general-purpose pretrained-model improvement or real-world safety guarantee has been demonstrated. Future work should focus on transferable supervision, robust holdouts, increased data, multi-seed replication, and real task verification.
