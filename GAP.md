# Gap

## Demonstrated

On synthetic event streams (a 2-state Markov jump context driving an inhomogeneous Poisson or Gamma renewal target, 20 training and 20 test sequences, t_max 1000), the paper shows that scoring commission outliers by -lambda_0(t) and omission intervals by the integral of lambda_0 beats random and inter-event-length scores. CPPOD (context-aware continuous-time LSTM) beats PPOD (target history only) in all 12 synthetic Table 1 columns, for example .711 against .684 on Poi (C) [0.1] and .778 against .737 on Poi (O) [0.1]. Figure 2 shows the FDR and FPR bounds hold on the Gamma data with the true model. All of this assumes clean training data (Assumption 3.1) and constant-rate outlier processes (Assumptions 3.2 and 3.3). The MIMIC-III half has no guarantees, as the paper says.

## Reproducible here

- Table 1 Poisson [0.1] rows for RND and LEN: reproduced to the third decimal on the paper's seed (BASELINE_FIDELITY.md).
- The same scoring rule with a fitted, correctly specified 2-state Poisson intensity: .713 (C) and .778 (O), within 0.003 of the reported CPPOD values. This runs in seconds on CPU.
- PPOD and CPPOD training: not run at quick depth (5 hidden sizes, up to 500 epochs each).
- MIMIC-III: out of scope (credentialed access).

## Weakness

Assumption 3.1 says the training data come from the normal process. The paper itself says the MIMIC data may already contain outliers and names robust training as future work, but it does not measure what contaminated training does to detection. On the synthetic Poisson data the effect has a clear mechanism: commission outliers in training raise both fitted rates by about the same absolute amount, which preserves their order (so commission ranking cannot change) and shrinks their ratio (so omission integrals lose some contrast between states).

## Prior work

Not searched (quick depth). Within the paper, the discussion lists robust learning with outliers in training as future work, and no experiment in the parts I read trains on contaminated data. I did not read the appendices.

## Outcomes

- Useful: a measured omission AUROC change, with a CI tight enough (half-width 0.002 or less) to say whether it is below 0.02, plus confirmation that commission AUROC does not move. This tells a reader how much Assumption 3.1 matters for this model family.
- Tie: CI covers 0, meaning contamination at 0.3 does not detectably hurt.
- Failure: CI half-width above 0.002, or a broken mechanism check (fitted rate order flips), which would make the result uninterpretable.
