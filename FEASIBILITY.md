# Feasibility

## Tools and versions

- uv 0.11.31 (Homebrew), CPython 3.12.13.
- Locked with `uv lock` in environment/ (environment/pyproject.toml, environment/uv.lock): numpy 2.1.3, scipy 1.14.1, pandas 2.2.3, statsmodels 0.14.4, scikit-learn 1.5.2, matplotlib 3.9.2, pytest 8.3.4. The paper's stack (Python 3.6, torch 1.7) was not installed; torch is not needed for the baselines.
- Install commands used: `uv lock`, `uv sync` in environment/.

## Pinned inputs

- CPPOD code https://github.com/siqil/CPPOD at f97bea52090d53b213b6572eb7fa5fa285031a4d, MIT. sha256: simulation.py c92ca2fb3d789661d20990ecd0d56e2101daeea7fc64ace181f4e8c933e6318a, baselines.py 00e130e5c5ecc65ad91c931de73602a5646b47d002bdbe2006a46b21059afd6e, util.py d4f83fc37b9a6dcd57b2bceb34e6cb98e6e7a8247706f6be4169e90aa627c062, LICENSE 300473f185a56eb76bf19c8ac24451098c9ac3df55b1a666e134a5f3d3c5c9bd. Used unmodified from cache/, imported by src/common.py.
- Data: simulated in memory by the upstream simulator. No pickles are written or loaded.

## Preflight

- Imports: all 7 packages import at the locked versions.
- Tests: 7 of 7 pass (`pytest -q tests`).
- Baseline on the development slice (seed 0): exit 0, 13.4 s wall clock including startup, 6.4 s in the script.
- Discriminating-power check (scripts/dev_power.py, seeds 1000 to 1004, 3 contamination levels): exit 0, outputs in results/dev/.
- Upstream code path note: detect_model_true uses np.trapz, which still exists in numpy 2.1.3; it is not called (the Poisson path uses detect_model_pois with the true parameters).

## Fit

The sealed extension is 8 seeds by 3 contamination levels by 3 methods. I estimate a few minutes of CPU from the 6.4 s baseline (1 seed, 4 methods with bootstrap); this is not measured. CPPOD training is out of the time box and is listed as unrun.
