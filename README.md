# Training contamination and the context Poisson outlier score

A small study built on Event Outlier Detection in Continuous Time (Siqi Liu and Milos Hauskrecht, ICML 2021; code https://github.com/siqil/CPPOD at f97bea5, MIT). It reproduces the paper's Poisson baselines with the authors' simulators, runs one sealed extension, and shows the results on a static site with a replicate bench.

## Question

The paper's scores assume clean training data (Assumption 3.1). If commission outliers leak into the training sequences, does a model-based detector still rank test outliers as well?

## Finding

At contamination beta = 0.3 times the empirical target rate, over 8 of 8 evaluation replicates (seeds 1 to 8), the fitted 2-state context Poisson detector lost omission AUROC by a mean of 0.0096, 95% CI (0.0076, 0.0116) lower, half-width 0.00198 against a sealed precision floor of 0.002. The sealed verdict rule gives "supported". Commission AUROC changed by exactly 0 in 8 of 8 replicates at both betas.

Control: the same detector trained on the clean sequences of the same replicate, scored on the same test sequences. Clean-trained mean AUROC, commission / omission: fitted model .706 / .782, LEN .600 / .654, RND .502 / .501.

Main limit: the detector is a correctly specified parametric model, not CPPOD or PPOD, the paper's LSTM detectors, so these results say nothing direct about CPPOD under contamination.

## What was done

- Reproduced (actual local execution, development slice, seed 0): RND .5003 / .5034, LEN .6012 / .6496, fitted model .7132 / .7776 against reported RND .500 / .503, LEN .601 / .650 and CPPOD .711 / .778 (Table 1, Poisson). All within 0.02.
- Extended and measured (locally frozen, then actual local execution): 144 of 144 rows (8 seeds x 3 betas x 3 methods x 2 outlier types). The first sealed run failed on a missing output directory; AMENDMENT-1.md records the fix.
- Checked: an independent validator (separately implemented local validation) passed 18 of 18 checks and rejected 6 of 6 planted corruptions. A clean rerun matched 144 of 144 AUROC values bitwise.
- Site: method, the Table 1 Poisson rows, the reproduction, the extension chart and a replicate bench with export (locally QA checked, 40 of 40).

## Install and run

Commands run from this folder. `<toolkit>` is the research toolkit folder that provides `prt`.

```
git clone https://github.com/siqil/CPPOD ../../cache/repos/CPPOD
git -C ../../cache/repos/CPPOD checkout f97bea52090d53b213b6572eb7fa5fa285031a4d
cd environment && uv sync && cd ..
PYTHONPATH=<toolkit> environment/.venv/bin/python -m pytest -q tests
python3 validate/validate_extension.py "$(mktemp -d)/validation.json"
PYTHONPATH=<toolkit> python3 -m prt check-seal .
```

The extension and the rerun commands are in AMENDMENT-1.md and HANDOFF.md. The rerun script refuses to write into an existing `results/rerun-clean/`.

Site:

```
cd website && npm ci && npm run build && npm run check
npm run preview
```

`SITE_BASE` sets the base path (default `./`).

## Evidence labels

actual local execution (baseline, extension), locally frozen (PROTOCOL.md and its sealed files), separately implemented local validation (validate/), clean rerun (results/rerun.json), locally QA checked (qa/), awaiting deployment (site), unrun (PPOD, CPPOD, Gamma rows, omission contamination).

## Limits

- Only the Poisson setting with constant outlier rate 0.1. Gamma, non-constant outlier rates and MIMIC-III were not tested.
- Only commission outliers were injected into training.
- The CI half-width (0.00198) is close to the 0.002 floor.
- AUROC was not recomputed from per-point scores; the runner saved AUROC values only.
- The drop is small: 0.0096 against a clean omission AUROC of .782.

## Licenses and credits

Our code: MIT (LICENSE). The CPPOD simulators, injectors and scoring functions are used unmodified from the upstream repository under its MIT license; see THIRD_PARTY_NOTICES.md and DATA_AND_LICENSES.md. All data are simulated.

Built by Harsh Kashyap with AI assistance (Claude Code); he reviewed the results. Not affiliated with or endorsed by the paper's authors or the University of Pittsburgh.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
