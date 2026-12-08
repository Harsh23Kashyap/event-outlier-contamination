# Claims

Every sentence and number intended for the site or the email, with its evidence label and source. Machine copy: claims.json.

## C1

Over 8 of 8 evaluation replicates, training contamination at beta 0.3 lowered the fitted context Poisson detector's omission AUROC by a mean of 0.0096, 95% CI (0.0116, 0.0076) lower.

- Label: actual local execution
- Evidence: results/extension-amend1/extension-results.json#/summary/primary_model_omiss_beta0.3/mean; results/extension-amend1/extension-results.json#/summary/primary_model_omiss_beta0.3/ci95
- Display values: 8, 0.3, 0.0096, 95, 0.0116, 0.0076

## C2

The CI half-width is 0.00198, just under the sealed precision floor of 0.002, and the sealed verdict rule gives supported.

- Label: actual local execution
- Evidence: results/extension-amend1/extension-results.json#/summary/primary_model_omiss_beta0.3/half_width; results/extension-amend1/extension-results.json#/summary/verdict; PROTOCOL.md
- Display values: 0.00198, 0.002

## C3

Clean-trained mean AUROC over 8 replicates, commission / omission: fitted model .706 / .782, LEN .600 / .654, RND .502 / .501.

- Label: actual local execution
- Evidence: results/extension-amend1/extension-results.json#/rows
- Display values: 8, .706, .782, .600, .654, .502, .501

## C4

Table 1 reports CPPOD .711 / .778, LEN .601 / .650 and RND .500 / .503 on the Poisson rows.

- Label: released-output replay
- Evidence: BASELINE_FIDELITY.md
- Display values: 1, .711, .778, .601, .650, .500, .503

## C5

At beta 0.1 the omission AUROC change was -0.0023, 95% CI (-0.0031, -0.0016), n = 8.

- Label: actual local execution
- Evidence: results/extension-amend1/extension-results.json#/summary/secondary/model_omiss_beta0.1
- Display values: 0.1, -0.0023, 95, -0.0031, -0.0016, 8

## C6

Fitted-model commission AUROC change was exactly 0 at both betas in 8 of 8 replicates, and the fitted state rates kept their order in every replicate.

- Label: actual local execution
- Evidence: results/extension-amend1/extension-results.json#/summary/mechanism_check; results/extension-amend1/extension-results.json#/summary/secondary/model_commiss_beta0.3
- Display values: 0, 8

## C7

LEN commission AUROC rose by 0.0024 (beta 0.1) and 0.0099 (beta 0.3); LEN omission change was exactly 0.

- Label: actual local execution
- Evidence: results/extension-amend1/extension-results.json#/summary/secondary/len_commiss_beta0.1; results/extension-amend1/extension-results.json#/summary/secondary/len_commiss_beta0.3; results/extension-amend1/extension-results.json#/summary/secondary/len_omiss_beta0.3
- Display values: 0.0024, 0.1, 0.0099, 0.3, 0

## C8

An independent validator passed 18 of 18 checks on the raw outputs and rejected 6 of 6 planted corruptions.

- Label: separately implemented local validation
- Evidence: results/extension-validation.json#/passed; results/extension-validation.json#/corruption_tests
- Display values: 18, 6

## C9

A clean rerun matched 144 of 144 AUROC values bitwise, with 0 differences at the 1e-9 tolerance.

- Label: clean rerun
- Evidence: results/rerun.json#/matched; results/rerun.json#/exact_bitwise_auroc_matches
- Display values: 144, 0, 1e-9

## C10

The first run exited with code 1 after 2.2 seconds because the runner wrote progress before creating its output directory; AMENDMENT-1.md records the fix.

- Label: actual local execution
- Evidence: results/extension-run.json#/failed_attempts; AMENDMENT-1.md
- Display values: 1, 2.2

## C11

The detector tested is the fitted 2-state context Poisson model, not CPPOD or PPOD; CPPOD and PPOD under contamination are unrun.

- Label: unrun
- Evidence: PROTOCOL.md
- Display values: 2
