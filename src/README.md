# src

- common.py: shared setup. Imports the upstream CPPOD simulators, injectors and scoring functions from a local clone (`CPPOD_DIR`, default `../../cache/repos/CPPOD`) after checking their sha256 against commit f97bea5. Sealed.
- run_baseline.py: development-slice baseline (seed 0) for the Table 1 Poisson rows: RND, LEN and the fitted context Poisson model. Writes results/baseline/.
- run_extension.py: the sealed extension (seeds 1 to 8, betas 0, 0.1 and 0.3). Refuses to start if the seal is broken or results already exist. Sealed.

Run through the wrappers in scripts/, which keep a receipt.
