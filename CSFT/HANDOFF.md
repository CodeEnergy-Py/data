# Research handoff — state of the project

## Mission

Build a usable correction-driven SFT technology: collect a student's answers to real prompts, identify actual mistakes (including explanations attached to correct code), correct them with human/teacher supervision, preserve correct content, generalize to related problems, and improve first-pass responses without damaging safety or general capabilities.

## Last complete state

- Research manuscript: *Learning from Mistakes*, v22, reported 35 pages.
- Toolkit: v0.15; 179 automated tests reported passing in that release, not rerun by this documentation update.
- Standard models: 1,012,608 / 5,043,168 / 10,082,088 / 20,039,616 trainable parameters.
- Latest complete study: four fresh anchors, three matched SFT continuations per anchor, 4,320 unique train/audit contexts and 40,000 supervised target tokens per final model.
- Legacy test: 400 original prompts and 400 alternate-order renders of the same contexts. Keep these records and scoring unchanged for historical comparisons. They are repeatedly inspected and are no longer a pristine final holdout.
- v23 attempted a capacity-dependent nested coverage schedule; recovered documentation is incomplete. No new v23 trained checkpoints or metrics should be treated as verified.

## Immediate next work (proposed, not completed)

1. Recover v0.15 from the original archives; locate `study_scratch/`, `study_longer/`, `study_scaling/`, `study_1m/`, the associated checkpoints, and exact evaluation data. Validate hashes and architecture state-dict shapes. Use the actual restored code rather than assume paths or CLI flags.
2. Run the existing tests and a short load/generate/train/resume smoke test on all four sizes. Reproduce v22 test predictions on the saved anchors as a baseline integrity check.
3. Freeze a new dataset version with richer arithmetic and executable coding tasks, independently authored explanation checks, paired context decisions, prompt variations and genuinely fresh holdouts. If the old vocabulary is exhausted, introduce a versioned tokenizer and train all architectures from scratch; do not pretend incompatible weights can be resumed.
4. Train a pilot budget sweep for all four sizes using nested exposure schedules and validation-selected learning rates. Then compare ordinary SFT, matched random replay, mistake-informed replay, and reference-only vs error-informed augmentation. Use at least three independent seeds for a meaningful follow-up where feasible.
5. Update RESULTS with per-seed metrics, artifact paths, paired comparisons, and limitations; write the next research manuscript and release only after checks pass.

## What not to prioritize

The earlier optimizer work is preserved and may be useful for retention research, but strict or curvature-aware projection did not reliably outperform strong replay. Do not spend the next iteration on another optimizer variant unless a concrete failure of ordinary SFT warrants it. The unresolved problem is transferable correction-specific capability gain.

## Missing resources

The GitHub repository currently lacks the bulk archive, full source tree and checkpoints. The JSON inventory and binary-part manifest are metadata, not the underlying data. Restore original files from the user's available archives or authorized storage first. If unavailable, create a clearly versioned new implementation and study instead of claiming historical reproduction.
