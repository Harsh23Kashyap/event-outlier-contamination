# Environment

Fresh machine setup (macOS or Linux, uv 0.11 or later):

1. `git clone https://github.com/siqil/CPPOD` into `../../cache/repos/CPPOD` relative to the package, then `git checkout f97bea52090d53b213b6572eb7fa5fa285031a4d`. The runners check sha256 of simulation.py, baselines.py and util.py against that commit. Set `CPPOD_DIR` to use another path.
2. `cd environment && uv sync` installs the locked set in `uv.lock` (Python 3.12, numpy 2.1.3, scipy 1.14.1, pandas 2.2.3, statsmodels 0.14.4, scikit-learn 1.5.2, matplotlib 3.9.2, pytest 8.3.4).
3. The runners import `prt` from the research toolkit for the seal check and no-overwrite outputs: set `PYTHONPATH` to the toolkit folder.
4. Tests: `PYTHONPATH=<toolkit> environment/.venv/bin/python -m pytest -q tests`.

No GPU, no network at run time, no credentials. Data are simulated in memory.
