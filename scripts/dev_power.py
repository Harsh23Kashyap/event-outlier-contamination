"""Development-slice discriminating-power check (seeds 1000 to 1004, never reused in the evaluation cohort)."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import common

rows = []
for seed in range(1000, 1005):
    train, test = common.simulate(seed)
    tests = common.make_tests(train, test, seed_inject=seed)
    for beta in (0.0, 0.1, 0.3):
        tr = common.contaminate(train, beta, seed=seed + 7)
        for method in ("len", "model"):
            for kind, (lab, sc, _) in common.scores(method, tr, tests).items():
                rows.append({"seed": seed, "beta": beta, "method": method, "outlier": kind,
                             "auroc": common.auroc(lab, sc), "rates": common.fitted_rates(tr)})
print(json.dumps(rows))
