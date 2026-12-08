# Data and licenses

## Data

All data are simulated in memory by the upstream simulators in https://github.com/siqil/CPPOD at commit f97bea52090d53b213b6572eb7fa5fa285031a4d (MIT). No dataset is downloaded and no real records are used. MIMIC-III, which the paper also uses, was not touched.

## Code

- Our code (src/, scripts/, tests/, validate/, website/): MIT, see LICENSE.
- CPPOD (simulation.py, baselines.py, util.py): MIT, "Copyright (c) 2021 Siqi Liu". Imported from a local clone, not copied into this package; the runners check the sha256 of each file against that commit.
- Direct Python dependencies, pinned with their transitive set in environment/uv.lock: numpy, scipy, pandas, scikit-learn and statsmodels (BSD 3-Clause), matplotlib (its own PSF-based license), pytest (MIT).
- Site build tools: Vite (MIT) and TypeScript (Apache 2.0), dev dependencies only.

## Paper

The paper PDF is kept privately and is not redistributed. Cite: Siqi Liu and Milos Hauskrecht, Event Outlier Detection in Continuous Time, ICML 2021, PMLR 139.
