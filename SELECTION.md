# Paper selection

Express depth. Following the speed rule, I shortlisted 2 candidates from his publication list (https://people.cs.pitt.edu/~milos/publications.html) and stopped at the first one that passed the gate.

Chosen paper: Event Outlier Detection in Continuous Time (Liu and Hauskrecht, ICML 2021).

## Candidate 1: Event Outlier Detection in Continuous Time

- Venue and year: ICML 2021, PMLR 139, pp. 6793 to 6803.
- Authors: Siqi Liu (University of Pittsburgh and Borealis AI), Milos Hauskrecht (Department of Computer Science, University of Pittsburgh). He is last of 2 authors, as senior author. Affiliations come from page 1 of the PDF.
- Title note: his publication page lists it as "Event outlier detection in real time". The PDF and the code README both say "Event Outlier Detection in Continuous Time".
- Open access: http://proceedings.mlr.press/v139/liu21g/liu21g.pdf (11 pages, sha256 a2c0fd5fcd5d59c8773185a11749be6a21580fb9fc667ef9a30ee126cccad2cf).
- Code: https://github.com/siqil/CPPOD at commit f97bea52090d53b213b6572eb7fa5fa285031a4d (2021-07-24), cited in the paper as footnote 1. License: MIT, "Copyright (c) 2021 Siqi Liu" (I read the LICENSE file).
- Data: synthetic event sequences that the repo generates itself (simulate_data_pois.py, simulate_data_gam.py): 20 training and 20 test sequences per process, t_max 1000. No download or license needed. The MIMIC-III half of the evaluation (Tables 3 and 4) needs credentialed PhysioNet access, so I left it out.

### Feasibility gate

- Authorship: pass. He is a co-author with a Pittsburgh affiliation.
- Access: pass. Open PMLR PDF.
- Artifact: pass. MIT-licensed Python code (PyTorch, numpy, scipy, statsmodels, scikit-learn, pandas); everything installs with pip and nothing compiles from source.
- Data: pass for the synthetic half (Table 1, Figure 2). The clinical half is out of scope.
- Compute fit: conditional pass. The paper's training script tunes 5 hidden sizes (64 to 1024) for up to 500 epochs each. Its continuous-time LSTM steps through events in a Python loop, so the full tuning grid on 2 datasets with 2 variants is likely several CPU hours. I estimated this from reading the code and did not measure it. The scaled run is the Poisson dataset only, hidden size 64 only, with an epoch cap. My estimate is about 4 s per epoch: about 12k event steps per epoch at an assumed 300 microseconds per step. On that estimate the scaled run fits roughly 10 to 15 minutes. This is unmeasured, and the next stage must time 1 epoch first.
- Scale: pass if the effect survives. The result I reproduce is the ordering CPPOD > PPOD > LEN > RND on AUROC for Poi (C) and Poi (O) in Table 1, for example .711 vs .684 vs .601 vs .500 at [0.1] commission. The baselines (RND, LEN, fitted and true Poisson model) run in seconds with numpy and scipy. The FDR and FPR bound check (verify_bounds.py, Figure 2) uses the true model and needs no training.
- Wall-clock timing study: no.

### Substance scores

- Scientific value 30: 22. It defines omission and commission outliers in event streams and gives decision-theoretic scores with FDR and FPR bounds.
- Centrality 25: 22. It is his outlier-alerting line (home page project "AI models for real-time clinical monitoring and alerting").
- Headroom 20: 13. The scores assume a constant outlier rate (Assumption 3.2 and 3.3) and clean training data (Assumption 3.1). Both can be stress-tested on synthetic data.
- Scale invariance 15: 10. The synthetic sequences are small by design. The open risk is whether a capped LSTM still beats PPOD.
- Application and fit 10: 8. It is a clinical monitoring method that runs on public synthetic data.
- Total: 75 of 100.

## Candidate 2: Nonparametric Regressive Point-Processes Based on Conditional Gaussian Processes

- Venue and year: NeurIPS 2019. Authors: Siqi Liu and Milos Hauskrecht.
- PDF and code zip are linked from his publication page (https://people.cs.pitt.edu/~milos/research/2019/Liu_Hauskrecht_nonparametric-regressive-point-processes_NeurIPS_2019.pdf).
- Not assessed. Candidate 1 passed first, and the speed rule says to stop there. I did not check authorship, license, data or compute.

## Why the winner won

Candidate 1 was the first to pass the gate. It has MIT-licensed pip-installable code, generates its own synthetic data, and its main synthetic table can be scaled to a CPU run. Its method is the outlier-alerting work that his home page lists as current research.
