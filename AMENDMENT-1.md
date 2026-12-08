# Amendment 1: output directory for the extension run

Date: 2026-12-05. Sealed files are unchanged (`prt check-seal` passes after this amendment).

## What failed

Attempt 1 ran the PROTOCOL.md Unrun command through `prt heavy` and a receipt. It exited with code 1 after 2.2 seconds: `src/run_extension.py` calls `integrity.append_progress` on `results/extension/progress.jsonl` before anything creates `results/extension/`, so `open(path, "a")` raised FileNotFoundError. Only `open_new`, used for the final file, creates the directory. No AUROC row was written and no evaluation result was seen.

Kept: `results/receipts/receipt-extension-attempt1.json.gz` (receipt) and `results/receipts/extension-attempt1.log` (stdout and stderr).

## Correction

`scripts/run_extension_amend1.py` imports the sealed module unmodified, sets its `OUT_DIR` to the new run directory `results/extension-amend1/`, creates that directory, and calls the sealed `main()`. The seal check, seeds 1 to 8, betas, methods, scoring, summary and verdict rule all come from the sealed code. Nothing else changes.

## Command

`cd <workspace>/toolkit && python3 -m prt heavy -- env PYTHONPATH=<workspace>/toolkit python3 ./scripts/receipt_run.py ./results/receipts/receipt-extension-amend1.json.gz 3600 -- env PYTHONPATH=<workspace>/toolkit ./environment/.venv/bin/python ./scripts/run_extension_amend1.py`
