# 15-part archive reconstruction

The original ALL_RESEARCH.zip was split into exactly 15 raw binary pieces. The split and reconstruction were tested locally: the rebuilt archive is byte-for-byte identical to the original.

**Transfer status:** The binary pieces are not yet uploaded to GitHub. This directory contains the reconstruction tools and checksums only.

Place all 15 original parts alongside reassemble.py and parts_manifest.json, then run:

```bash
python reassemble.py
```

This produces ALL_RESEARCH.zip and verifies every part's SHA-256 and the final archive's size and SHA-256. No additional Python libraries are required (Python 3.8+).

Original archive size: 1,584,441,903 bytes.
Each part is approximately 100.74 MiB, slightly above GitHub's regular 100 MiB file limit. Use GitHub Releases rather than ordinary commits.

From a machine with the pieces in the current directory and GitHub CLI authenticated to your account, you may create a draft release:

```bash
gh release create research-archive --draft --repo CodeEnergy-Py/data --title "Research archive" --notes "15-part research backup" ALL_RESEARCH.zip.part* parts_manifest.json reassemble.py
```

Review the content before publishing: this repository is public. Dataset archives are separate from ALL_RESEARCH.zip and are not included in this split.
