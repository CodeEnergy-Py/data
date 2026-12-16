# Reproduction and artifact recovery

## Recover the original files first

This public repository currently contains documentation and a tiny sample, not the full original project. Use the user's previously downloaded archive or authorized file storage.

**Raw split route:** Place all 16 `CSFT.zip.part001` through `CSFT.zip.part016` files, [parts_manifest.json](parts_manifest.json), and [reassemble.py](reassemble.py) in a directory. Run:

```sh
python reassemble.py /path/to/parts
```

The existing script verifies each part and the total size/hash before publishing the local ZIP; it refuses an existing output. Expected master SHA-256: `15580379893f8bc38d1583f67ba0f74b743b6e100c4d4f833f8179334e2c02d4`.

**Independent volume route:** The ten original volume archives are individually extractable. The alternative Base64 transport consists of 51 JSON files across the ten volumes. See [json_transport_inventory.json](json_transport_inventory.json) for expected original sizes and hashes. Use the original local JSON transfer toolkit if available; it is not included in this repository. Decoding must verify the individual chunk and reconstructed volume hashes. The GitHub sample JSON represents only the small sample ZIP, not the entire project. JSON increases byte volume; do not encode again unless necessary.

Inspect ZIP entries and sizes before extraction, reject traversal paths and symlinks, avoid overwriting originals, and use an isolated directory. Verify checksums against trusted manifests.

## Locate the last complete release

Expected historical archive names (availability must be checked):

- `CSFT_SFT_Toolkit_v0.15_1M_5M_10M_20M.zip`
- `CSFT_v0.15_Final_1M_5M_10M_20M.zip`
- `CSFT_v0.15_1M_Checkpoints.zip`, `CSFT_v0.15_5M_Checkpoints.zip`, `CSFT_v0.15_10M_Checkpoints.zip`
- `CSFT_v0.15_20M_Anchor_Standard.zip`, `CSFT_v0.15_20M_Random_CSFT.zip`

Read the recovered README, QUICKSTART_V15.md, requirements and test discovery configuration. Inspect the scripts in `study_scratch/` and evaluation artifacts. Do not assume the previous absolute sandbox paths exist locally.

## Environment and execution

Create an isolated Python environment. Install pinned compatible dependencies from the recovered toolkit, record Python/Torch versions and check available CPU/GPU memory. Historical runs used CPU; CUDA, HF Transformers, PEFT and bitsandbytes are optional and must be tested on the actual environment. Run the existing tests using their documented entry point (typically Python unittest or pytest, inspect first). Check that all four models construct with expected parameter counts and can load a trusted checkpoint, perform generation and one optimization step. Then reproduce a saved evaluation before launching the new experiment.

Use a new run directory with immutable config, split hashes, seed, schedule, tokenizer, checkpoints, per-step logs, predictions and scores. Save periodic checkpoint state including optimizer, scheduler and RNG where supported; record if resume is only at job boundaries. Never resume incompatible tokenizer/model shapes. Use validation for decisions, final test only after selection is fixed.

## Suggested layout after recovery

```text
CSFT/
  docs and instructions (this repository)
  src/                 # recovered or explicitly versioned new implementation
  configs/             # committed experiment configs
  tests/               # regression and integration tests
  research/            # paper sources, release notes, public figures
  datasets/            # manifests and authorized small examples
  runs/                # local, ignored large results and checkpoints
```

Keep historical ZIPs intact; don't commit all duplicate archives to Git. Use a separate artifact store or GitHub Releases for large authorized files. The existing [upload-parts.sh](upload-parts.sh) can send the master parts from a local machine with authenticated GitHub CLI. Inspect current release assets, verify sizes and digests, and preserve draft status until the user reviews the publication. Do not report the upload as complete until remote assets are verified.

## Reproducibility receipt

For each release include git commit, exact run command, dependency lock, hardware/precision, model parameter counts, seed-level raw outputs, all budgets and metrics, test log, dataset/license statement, archive SHA-256 and limitations. A missing original checkpoint or dataset is a blocker for exact reproduction; new experiments are allowed but must be clearly labeled.
