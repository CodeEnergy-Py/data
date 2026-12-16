# Research results index

Selected reported pilot results, not independently reproduced for this backup. Perplexities are byte-level; evaluation samples and training budgets differ between architecture families, so values across families are not a controlled ranking. Original paths are listed for locating files in the local archive, not as claims that the files have been uploaded.

| Experiment | Key result | Original result path |
| --- | --- | --- |
| STRATA 1M replay | FineWeb PPL 7.6864 with replay vs 8.6657 without | strata1m/run/results.json |
| STRATA-11 | 1024-byte PPL 5.824 vs 6.998 continued control | strata11lm/validation.json |
| STRATA-13 | Synthetic 16-shot linear reconstruction MSE 0.004319 vs nearest neighbor 0.797094; marginal LM gain | strata13lm/results42.json; strata13lm/recursive_results.json |
| STRATA-15 | Persistent hidden-regime MSE 0.106052 vs global 0.487276; no meaningful LM advantage | strata15lm/synthetic_results.json |
| MOSAIC | 128-byte PPL 6.723863 vs byte control 6.736929 | mosaic2050/results42.json; mosaic2050/results123.json |
| MONOID | 10,136,448 parameters; primary 64-byte PPL 8.634 vs transformer 14.245 after 131,072 targets, one seed | monoid2050/run42/results.json |
| MONOID-2 | 1,024 hierarchical chunks match 8,192 frequency chunks in operation count; 1.24x native known-input speedup | monoid2/confirmation.json |
| MONOID-3 | Contextual PPL 8.194507 vs matched fixed 8.229991 | monoid3/fresh.json; monoid3/validation.json |
| MONOID-4 | Quadratic finite-dimensional closure verified, but affine control better | monoid4/fresh.json; monoid4/validation.json |
| TEMPO | 10,117,120 parameters; 256-byte PPL 8.7765 vs dense 8.8915; 1.62x training speed in initial pilot | tempo2050/validation.json |
| TEMPO-2 | Adaptive timing essentially tied with original fixed scheduling | tempo2/phase_validation42.json; tempo2/phase_validation123.json |
| TEMPO-3 | Credit-based schedule did not beat periodic schedule | tempo3/validation42.json |
| TEMPO-4 | Hindsight schedule improves PPL only 0.74% at matched execution count | tempo4/adaptive42.json; tempo4/adaptive123.json |
| TEMPO-5 | Extra refinement iterations did not improve independent PPL | tempo5/validation.json |
| PARALLAX | 10,349,188 parameters; 1024-byte PPL 9.256718 vs next-byte control 9.966620; two seeds | parallax2050/summary.json; parallax2050/validation.json |

## Latest experiment: PARALLAX-2050

Causal gated alignment of 1-, 2-, 4- and 8-byte forecasts. Three dilated convolutional blocks with cumulative context summaries. The revision prediction aligns past forecasts to the next unknown byte and combines their logits using causal learned weights.

Original source and result files:

- parallax2050/model.py
- parallax2050/train.py
- parallax2050/validate.py
- parallax2050/summary.json
- parallax2050/validation.json
- parallax2050/revision42.pt
- parallax2050/revision123.pt
- parallax2050/plain42.pt
- parallax2050/plain123.pt
- parallax2050/aux42.pt
- parallax2050/aux123.pt

Two-seed mean primary 256-byte perplexity: revision 10.094307, next-byte control 10.763800, auxiliary-only control 10.791601. Each model received 49,152 next-byte training targets. Severe undertraining and lack of an optimized transformer baseline limit the conclusions.

## Original collection metadata

The full local archive contains START_HERE.md, RESEARCH_NOTES.md, RESULTS_INDEX.md, MANIFEST.csv, ORIGINAL_ARCHIVE_CHECKS.json and the original research packages. This repository document is a condensed summary, not a byte-for-byte copy of the full results index.
