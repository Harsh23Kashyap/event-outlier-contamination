"""Development-slice baseline: Table 1 Poisson [0.1] rows for RND, LEN, fitted and true context Poisson models."""
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common

OUT = os.path.join(common.PKG, "results", "baseline", "baseline-dev-seed0.json")


def main():
    t0 = time.time()
    train, test = common.simulate(seed=0)
    tests = common.make_tests(train, test, seed_inject=0)
    rows = []
    for method in ("rand", "len", "model", "true"):
        for kind, (lab, sc, seq) in common.scores(method, train, tests).items():
            rows.append({
                "method": method, "outlier": kind, "auroc": round(common.auroc(lab, sc), 4),
                "boot_sd": round(common.seq_bootstrap_sd(lab, sc, seq), 4),
                "n_points": int(len(lab)), "n_outliers": int(lab.sum()),
            })
    record = {"slice": "development, seed 0", "fitted_rates": common.fitted_rates(train), "rows": rows,
              "seconds": round(time.time() - t0, 1)}
    from prt import integrity
    with integrity.open_new(OUT) as f:
        json.dump(record, f, indent=1)
    print(json.dumps(record, indent=1))


if __name__ == "__main__":
    main()
