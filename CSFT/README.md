# CSFT archive — split transfer

The complete CSFT archive is 1,365,418,851 bytes. It consists of 16 raw binary parts, `CSFT.zip.part001` through `CSFT.zip.part016`. Parts 1–15 are 90,000,000 bytes each; part 16 is 15,418,851 bytes. The exact original SHA-256 is `15580379893f8bc38d1583f67ba0f74b743b6e100c4d4f833f8179334e2c02d4`.

**Status: index and reassembly instructions only. Binary parts have not been transferred.** Intended release tag: `csft-complete-v22-parts`. The repository is public.

Download all 16 parts, place them next to `parts_manifest.json` and `reassemble.py`, and run `python reassemble.py`. The script checks individual SHA-256 hashes and the reconstructed archive hash. The segments are not independent ZIP files. Local reassembly was tested byte-for-byte against the original archive.

Latest complete release: manuscript v22 and toolkit v0.15; recovered v23 documentation is incomplete. The archive includes synthetic Transformer experiments, not demonstrated general-purpose pretrained-model improvements.
