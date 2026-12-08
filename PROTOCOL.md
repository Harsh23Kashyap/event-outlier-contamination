# Protocol: training contamination and the context Poisson outlier detector

## Status at registration

UNRUN; locally frozen. Sealed on 2026-12-05 before any evaluation seed was simulated. Development data seen before the seal are listed in results/exposure-ledger.md.

## Question

How much does violating Assumption 3.1 (clean training data) change omission and commission AUROC for the paper's scoring rules, on the Table 1 Poisson setting?

## Hypothesis

With commission outliers injected into training at beta = 0.3 times the empirical target rate, the fitted 2-state context Poisson detector loses omission AUROC, with the 95% CI of the paired change inside (-0.02, 0), and its commission AUROC change is exactly 0. Mechanism: contamination adds about the same absolute rate to both states, which keeps the rate order (commission ranking unchanged) and shrinks the rate ratio (weaker omission contrast).

## Data

Upstream simulator PoisMJPSim at f97bea5 with the paper's settings: q = 0.05 each way, rates 0.1 and 1.0, t_max 1000, dt 0.01, 20 training and 20 test sequences per replicate. Test outliers: commission and omission at alpha 0.1, injection seed equal to the replicate seed. Training contamination: the upstream commission injector applied to the training sequences at beta in {0, 0.1, 0.3}, seed equal to replicate seed plus 7.

## Evaluation cohort

Replicates with seeds 1 to 8 (8 replicates). Rule fixed now. Seed 0 (baseline) and seeds 1000 to 1004 (development slice) were used before the seal and are excluded.

## Methods

- Fitted context Poisson model (upstream fit_model_pois, K = 2, and detect_model_pois): commission score -lambda_0(t), omission score integral of lambda_0 over the interval.
- LEN (upstream fit_len and detect_len).
- RND (upstream detect_rand, seed 0), as a floor.
- Each method is trained on clean and on contaminated copies of the same training sequences and scored on the same test sequences.

## Control

The same detector trained on the clean training sequences of the same replicate (paired). This is the strongest equally informed comparison: identical test data, identical method, only the training contamination differs.

## Primary endpoint

Mean over the 8 replicates of the paired change in omission AUROC (contaminated beta 0.3 minus clean) for the fitted context Poisson model. Target: 95% CI inside (-0.02, 0).

## Analysis plan

- Independent unit: the replicate (one seed gives its own training and test sets). Test sequences within a replicate are pooled into one AUROC, as the paper does.
- Method: one-sample t interval on the 8 paired changes.
- Discriminating-power check (development slice, seeds 1000 to 1004): paired change at beta 0.3 had mean -0.0086 and sd 0.0021 over 5 replicates; at beta 0.1, mean -0.0023 and sd 0.0007. Fitted model > LEN held in every development replicate on both outlier types, with gaps of 0.10 or more against a bootstrap sd near 0.01; RND was not run on those seeds, and on seed 0 LEN beat RND by 0.10 (C) and 0.15 (O). So the design shows the paper's ordering and resolves the endpoint at n = 8. With sd 0.0021 the CI half-width is 0.0019 at n = 7 and 0.0017 at n = 8; I chose n = 8 to allow the sd to be about 10% larger than on the development slice and still clear the floor. Minimum detectable change at n = 8 is about 0.002.
- Precision floor: CI half-width 0.002 or less. Above it, the result is inconclusive.
- Equivalence margin for a tie: none needed for the primary; a CI covering 0 is read as no detectable effect.
- Discordant-pair floor: not applicable (continuous AUROC endpoint, not paired binary outcomes).
- Verdict rules, in order: half-width above 0.002 gives inconclusive; CI inside (-0.02, 0) gives supported; mean at or below -0.02 gives refuted (large drop); CI covering 0 gives refuted (no detectable drop); anything else is inconclusive.
- Mechanism check: in every replicate and contamination level, fitted rate for state 0 is below state 1, and the commission AUROC change for the fitted model is exactly 0.
- Seeds are fixed in the runner; no seed is added after the seal.

## Secondary measures

- The same paired change at beta 0.1, and for commission at both levels.
- LEN commission and omission changes at both levels (LEN omission uses raw interval length, so its change should be exactly 0).
- Fitted rates and their ratio per replicate.
- Clean-trained AUROC for RND, LEN and the fitted model, to repeat the paper's ordering on new seeds.

## Costs

CPU only, estimated a few minutes (not measured). No network, no GPU, no money.

## Rerun tolerance

A clean rerun with the same seeds and locked environment must give identical AUROC values to 1e-9. Any difference is a reproducibility failure to record.

## Failure handling

The runner refuses to start if the seal check fails or results/extension/extension-results.json exists. A crash keeps its receipt and progress.jsonl. Any fix goes in AMENDMENT-1.md with a new output directory; the first attempt is never deleted. A broken mechanism check is reported as is, not repaired after the fact.

## Validation scope

Covers the fitted 2-state context Poisson detector on the paper's Poisson simulator. It does not cover CPPOD or PPOD (LSTM detectors), the Gamma data, non-constant outlier rates, or MIMIC-III. A null or small effect here does not show that CPPOD is unaffected; it shows how the scoring rule behaves on a correct parametric family.

## Unrun

- The sealed extension itself: `cd <workspace>/toolkit && python3 -m prt heavy -- env PYTHONPATH=<workspace>/toolkit ./environment/.venv/bin/python ./src/run_extension.py`
- PPOD and CPPOD training and testing (upstream train_cppod.py and test_cppod.py): not run at quick depth.
- Gamma rows of Table 1 and the Figure 2 bound check (verify_bounds.py): not run.
