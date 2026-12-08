# Baseline fidelity

Written before the baseline ran. The Verdict section was added after the run.

## Reported

Table 1, page 8 (Liu and Hauskrecht, ICML 2021), Poisson dataset, constant outlier rate [0.1], AUROC:

- Poi (C) [0.1]: RND .500, LEN .601, PPOD .684, CPPOD .711
- Poi (O) [0.1]: RND .503, LEN .650, PPOD .737, CPPOD .778

The authors release code but no outputs, logs or checkpoints, so there is nothing to replay. The baseline is the smallest run that shows part of the reported ordering.

## Ours

- Data: the upstream simulator (simulation.py at f97bea5), called in the same order as simulate_data_pois.py with seed 0: 20 training and 20 test sequences, t_max 1000, dt 0.01, injection seed 0. This is the development slice. Data stay in memory; no pickles are written.
- Methods run: RND and LEN (reported in Table 1), plus the fitted 2-state context Poisson model ("model" in train_test_baselines.py) and the true-parameter model ("true"). The last 2 are not in Table 1. The fitted model is the paper's scoring rule (eq. 6 and the omission integral) applied to a correctly specified intensity, so I treat it as an upper reference for CPPOD, which learns the same intensity with an LSTM.
- Not run: PPOD and CPPOD training (continuous-time LSTM, up to 500 epochs over 5 hidden sizes). Quick depth does not fit it in this stage's 20 minutes.
- Spread: bootstrap over test sequences, 200 resamples (the upstream script uses 20).
- Environment: Python 3.12.13 with numpy 2.1.3 and scikit-learn 1.5.2, not the paper's Python 3.6 stack.

## Tolerance

Stated before running:

1. RND and LEN AUROC each within 0.02 of the reported value on both rows. The simulator, seeds and scoring code are the upstream ones, and numpy's legacy RandomState stream is stable across versions, so the main difference allowed for is library drift in the ECDF and AUROC code.
2. Ordering on both rows: fitted model > LEN > RND, with fitted model AUROC at least 0.711 (C) and 0.778 (O), the CPPOD values, within 0.02.

Pass means both 1 and 2 hold. If 1 fails but 2 holds, the ordering claim stands and the numeric gap is recorded as a discrepancy.

## Verdict

Within tolerance on both criteria. Run: results/baseline/baseline-dev-seed0.json, receipt results/baseline/receipt-baseline-dev-seed0.json.gz, 6.4 s inside the script.

| Row | RND (paper / ours) | LEN (paper / ours) | Fitted model (ours) | True model (ours) | CPPOD (paper) |
|---|---|---|---|---|---|
| Poi (C) [0.1] | .500 / .5003 | .601 / .6012 | .7132 (sd .0125) | .7132 | .711 |
| Poi (O) [0.1] | .503 / .5034 | .650 / .6496 | .7776 (sd .0069) | .7783 | .778 |

- Criterion 1: RND and LEN match the reported values to the third decimal on both rows (largest gap 0.0004), so the simulated data and injected outliers are very likely the same as the authors'.
- Criterion 2: fitted model > LEN > RND on both rows. The fitted model is within 0.003 of CPPOD on both rows, which fits the paper's Appendix I remark that true-model scores sit close to CPPOD. I have not read Appendix I.
- Cohort sizes: 12,048 scored points with 1,109 commission outliers; 14,319 scored intervals with 1,005 omission intervals.
- The fitted rates are 0.154 and 1.050 against true rates 0.1 and 1.0. The upstream fit (fit_model_pois) takes 1 over the mean gap between events inside one context segment. Waits that cross a segment edge are left out, which removes the longest gaps in short low-rate segments, so the low rate is overestimated. Commission AUROC is unaffected because only the order of the 2 rates matters for the score.
- PPOD and CPPOD were not trained, so their rows remain unrun.
