# scripts

- receipt_run.py: runs one command and keeps a gzip receipt (exit code, time, output).
- dev_power.py: discriminating-power check on development seeds 1000 to 1004, which the evaluation cohort never uses.
- run_extension_amend1.py: AMENDMENT-1 wrapper; imports the sealed runner unmodified and writes to results/extension-amend1/.
- run_rerun_clean.py: clean rerun of the sealed runner into results/rerun-clean/; refuses if that directory exists.
