# CSFT — Correction-Driven Supervised Fine-Tuning

CSFT is a research project investigating how student-generated mistakes, verified human/teacher corrections, concept-level supervision and retention controls can improve ordinary SFT. The target is better first-pass coding, reasoning, explanations, instruction following and context-sensitive safety, not simply higher scores on repeated corrections.

## Start here

| Document | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Instructions for coding and research agents working in this directory |
| [HANDOFF.md](HANDOFF.md) | Current state, recovered assets, and immediate next actions |
| [ROADMAP.md](ROADMAP.md) | Prioritized research and engineering milestones |
| [EXPERIMENT_PROTOCOL.md](EXPERIMENT_PROTOCOL.md) | Controlled four-scale experiments and evaluation rules |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Model specifications, supervision pipeline, and mathematical objectives |
| [RESULTS.md](RESULTS.md) | Historical findings and known failures |
| [REPRODUCTION.md](REPRODUCTION.md) | Archive recovery, execution, reproducibility, and publication |

## Transfer status — read before starting

The latest complete historical release is paper v22 / toolkit v0.15. Recovered v23 documentation is incomplete; its new training outputs are not available as a verified release. This GitHub directory is **not the full archive**. It contains documentation, a verified 822-byte v22 results ZIP and its Base64 JSON representation, and archive recovery scripts and inventories. Do not claim that the bulk datasets or checkpoints have been uploaded.

The master archive is `CSFT_COMPLETE_ALL_VERSIONS.zip`, 1,365,418,851 bytes, SHA-256 `15580379893f8bc38d1583f67ba0f74b743b6e100c4d4f833f8179334e2c02d4`. Its 16 raw parts are described in [parts_manifest.json](parts_manifest.json). The first 15 parts are 90,000,000 bytes each; the last is 15,418,851 bytes. [reassemble.py](reassemble.py) verifies and reconstructs the original. [upload-parts.sh](upload-parts.sh) is a local GitHub CLI script, not proof of transfer. The alternative ten-volume, 51-chunk Base64 transport is documented in [json_transport_inventory.json](json_transport_inventory.json).

The repository is public. Do not publish private prompts, credentials, restricted datasets or model weights without appropriate rights. Historical results are mostly small synthetic experiments; general-purpose LLM improvement has not been demonstrated.

## Operating principle

Prefer a simple, strong, reproducible SFT baseline over additional optimizer complexity. Continue research with approximately 1M, 5M, 10M and 20M parameter causal Transformers. Preserve the previous tests, add fresh independent tests, and publish negative results as carefully as positive ones.
