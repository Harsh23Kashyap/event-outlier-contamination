# Substance

## What an expert learns

On the paper's Poisson setting, training contamination at beta 0.3 lowers omission AUROC of a correctly specified context Poisson detector by about 0.01 (8 of 8 replicates, CI 0.0076 to 0.0116) and leaves its commission AUROC unchanged, because the added events raise both state rates without changing their order.

## Strongest objection

The detector is a correctly specified 2-state parametric model, not CPPOD. An LSTM intensity fitted to contaminated data can absorb outliers differently, for example by modelling them as a third regime, so this small, order-preserving effect may not carry over to the method the paper proposes. The precision margin is also thin (half-width 0.00198 against a 0.002 floor).

## Auditor verdict

Accept. All 11 claims trace to saved outputs and match the site text. The primary result passed an independent validator (18 of 18 checks, 6 of 6 planted corruptions rejected) and a clean rerun (144 of 144 rows bitwise equal). The effect is small and the precision margin is thin, and the site and email both say so. The objection above stands as a stated limit: CPPOD and PPOD were not trained.
