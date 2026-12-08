# Ideas

## Candidates

1. Training contamination (Assumption 3.1): inject commission outliers into the training sequences at 0.1 and 0.3 times the empirical rate, refit, and measure the AUROC change on clean-trained versus contaminated-trained detectors. Cheap with the fitted context Poisson model.
2. Non-constant outlier rate and the FDR bound: check Theorem 3.1's commission FDR bound under the [sin] and [pc] regulators, which break Assumption 3.2. Uses the true model, no training.
3. Unknown number of context states: fit the context Poisson model with K = 1 (no context, a PPOD analogue) and K = 3 to see how much of the CPPOD over PPOD gain is the context itself.

## Novelty check

Not searched (quick depth). The closest paper I met in the reading is the source paper itself (Liu and Hauskrecht, ICML 2021, http://proceedings.mlr.press/v139/liu21g/liu21g.pdf), whose discussion names robust training with outliers as future work without testing it. Its point-process model builds on Mei and Eisner (2017), which I did not read.

## Chosen hypothesis

Candidate 1, on the Poisson data with the fitted 2-state context Poisson detector (the paper's scoring rule on a correctly specified intensity; it scored within 0.003 of CPPOD on the development slice).

Mechanism: training contamination at rate beta adds about beta times the overall target rate (about 0.55) to both fitted state rates. The order of the 2 rates is kept, so the commission score -lambda_0 ranks test events identically and commission AUROC changes by exactly 0. The rate ratio shrinks (about 6.9 to 3.9 at beta 0.3 on the development slice), so omission integrals separate low-rate and high-rate intervals less well.

Prediction at beta 0.3: omission AUROC drops, and the 95% CI of the paired drop lies inside (-0.02, 0); commission AUROC change is exactly 0 in every replicate. Outcomes that can be told apart:

- Supported: CI inside (-0.02, 0), commission change 0.
- Refuted, no effect: CI covers 0.
- Refuted, large effect: mean drop of 0.02 or more.
- Mechanism broken: fitted rate order flips in any replicate, or commission change is not 0.
