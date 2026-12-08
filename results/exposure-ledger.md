# Exposure ledger

What data each analysis saw before the seal. The evaluation cohort (seeds 1 to 8) was not simulated or scored before the seal.

| Date | Script | Seeds | What was looked at |
|---|---|---|---|
| 2026-12-05 | src/run_baseline.py | 0 (the paper's seed) | RND, LEN, fitted and true model AUROC, clean training data |
| 2026-12-05 | scripts/dev_power.py | 1000 to 1004 | LEN and fitted model AUROC at contamination 0, 0.1 and 0.3; fitted rates |

Evaluation seeds 1 to 8 are disjoint from both rows.
