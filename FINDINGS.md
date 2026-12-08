# Findings: training contamination and the context Poisson outlier detector

Paper: Event Outlier Detection in Continuous Time, Liu and Hauskrecht, ICML 2021. Code: https://github.com/siqil/CPPOD at f97bea5 (MIT).

## Primary result

The question was whether the paper's scoring rules still work when the training data contain outliers, which Assumption 3.1 rules out. I injected commission outliers into the training sequences at beta = 0.3 times the empirical target rate and kept the test sequences fixed. Over 8 of 8 evaluation replicates (seeds 1 to 8), the fitted 2-state context Poisson detector lost omission AUROC by a mean of 0.0096, 95% CI (0.0116, 0.0076) lower. The CI half-width is 0.00198, just under the sealed precision floor of 0.002. The sealed verdict rule gives "supported": a small, real drop, with the CI inside (-0.02, 0). Label: actual local execution.

## Control

The control is the same detector trained on the clean training sequences of the same replicate and scored on the same test sequences. Clean-trained mean AUROC over 8 replicates, commission / omission: fitted model .706 / .782, LEN .600 / .654, RND .502 / .501. The paper's Table 1 Poisson ordering (model-based score above LEN above RND) holds on these new seeds. Table 1 reports CPPOD .711 / .778, LEN .601 / .650 and RND .500 / .503.

## Secondary results

- Beta 0.1: fitted-model omission AUROC change -0.0023, 95% CI (-0.0031, -0.0016), n = 8.
- Fitted-model commission AUROC change was exactly 0 at both betas in 8 of 8 replicates.
- The fitted rate for state 0 stayed below state 1 in every replicate and contamination level, so the mechanism check passed: contamination raises both rates, keeps their order (commission ranking unchanged) and shrinks the ratio (weaker omission contrast).
- LEN commission AUROC rose by 0.0024 (beta 0.1) and 0.0099 (beta 0.3). LEN omission change was exactly 0, as expected, because LEN scores omission by raw interval length.

## Checks

- Independent validator (separately implemented local validation): 18 of 18 checks passed on the raw outputs. It recomputed the primary endpoint as mean -0.009578, CI (-0.011559, -0.007597). It rejected 6 of 6 planted corruptions.
- Clean rerun: 144 of 144 AUROC values matched bitwise, with 0 differences at the 1e-9 tolerance.
- Baseline before the seal (seed 0, development slice): RND .5003 / .5034, LEN .6012 / .6496 and fitted model .7132 / .7776, all within 0.02 of the reported values.

## What failed

The first run of the sealed command exited with code 1 after 2.2 seconds. The runner wrote to results/extension/progress.jsonl before creating that directory. No result was produced. AMENDMENT-1.md records the fix: a wrapper imports the sealed runner unmodified and points its output at a new directory. The failed attempt's receipt and log are kept.

## Limits

- The detector tested is the fitted 2-state context Poisson model, which applies the paper's scoring rule to a correctly specified intensity. It is not CPPOD or PPOD, the paper's LSTM detectors. These results do not show how CPPOD behaves under contamination.
- Only the Poisson setting with constant outlier rate 0.1 was used. The Gamma data, non-constant outlier rates and MIMIC-III were not tested.
- Only commission outliers were injected into training. Omission contamination was not tested.
- The CI half-width (0.00198) is close to the 0.002 floor. A slightly noisier cohort would have made the result inconclusive.
- The validator could not recompute AUROC from per-point scores, because the runner saved only AUROC values.
- The size of the drop is small: 0.0096 against a clean omission AUROC of .782.

## Unrun

- PPOD and CPPOD training and testing (upstream train_cppod.py and test_cppod.py).
- Gamma rows of Table 1 and the Figure 2 bound check (verify_bounds.py).
- Omission contamination of the training data, and beta values above 0.3.
- A literature search for prior work on this question (quick depth).
