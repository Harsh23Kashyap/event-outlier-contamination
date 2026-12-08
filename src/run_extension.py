"""Sealed extension: training-data contamination (Assumption 3.1) and the fitted context Poisson detector.

Evaluation cohort: seeds 1 to 8. Refuses to start if the seal is broken or if results already exist.
"""
import json
import os
import sys
import time

import numpy as np
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common

SEEDS = list(range(1, 9))
BETAS = (0.0, 0.1, 0.3)
METHODS = ("rand", "len", "model")
OUT_DIR = os.path.join(common.PKG, "results", "extension")
FLOOR = 0.002
HARM = -0.02


def summarize(rows):
    def deltas(method, kind, beta):
        base = {r["seed"]: r["auroc"] for r in rows if (r["method"], r["outlier"], r["beta"]) == (method, kind, 0.0)}
        return np.array([r["auroc"] - base[r["seed"]] for r in rows
                         if (r["method"], r["outlier"], r["beta"]) == (method, kind, beta)])

    def ci(d):
        n = len(d)
        half = float(stats.t.ppf(0.975, n - 1) * d.std(ddof=1) / np.sqrt(n)) if n > 1 else float("nan")
        return {"n": n, "mean": float(d.mean()), "sd": float(d.std(ddof=1)), "ci95": [float(d.mean()) - half, float(d.mean()) + half], "half_width": half}

    primary = ci(deltas("model", "omiss", 0.3))
    lo, hi = primary["ci95"]
    if primary["half_width"] > FLOOR:
        verdict = "inconclusive: CI half-width above the 0.002 precision floor"
    elif hi < 0 and lo > HARM:
        verdict = "supported: small real drop, CI inside (-0.02, 0)"
    elif primary["mean"] <= HARM:
        verdict = "refuted: drop of 0.02 or more"
    elif lo <= 0 <= hi:
        verdict = "refuted: no detectable drop"
    else:
        verdict = "inconclusive: CI crosses -0.02"

    rate_ok = all(r["rates"][0] < r["rates"][1] for r in rows if r["method"] == "model")
    comm = deltas("model", "commiss", 0.3).tolist() + deltas("model", "commiss", 0.1).tolist()
    mechanism = {"fitted_rate_order_kept": rate_ok, "model_commission_delta_all_zero": all(abs(x) < 1e-12 for x in comm)}
    secondary = {f"{m}_{k}_beta{b}": ci(deltas(m, k, b)) for m in ("model", "len") for k in ("commiss", "omiss") for b in (0.1, 0.3)}
    return {"primary_model_omiss_beta0.3": primary, "verdict": verdict, "mechanism_check": mechanism, "secondary": secondary}


def main():
    from prt import integrity
    broken = integrity.check_seal(common.PKG)
    if broken:
        sys.exit(f"seal check failed: {broken}")
    final = os.path.join(OUT_DIR, "extension-results.json")
    if os.path.exists(final):
        sys.exit("results already exist; start a new run directory under an amendment")
    progress = os.path.join(OUT_DIR, "progress.jsonl")
    rows = []
    t0 = time.time()
    for seed in SEEDS:
        train, test = common.simulate(seed)
        tests = common.make_tests(train, test, seed_inject=seed)
        for beta in BETAS:
            tr = common.contaminate(train, beta, seed=seed + 7)
            rates = common.fitted_rates(tr)
            for method in METHODS:
                for kind, (lab, sc, _) in common.scores(method, tr, tests).items():
                    row = {"seed": seed, "beta": beta, "method": method, "outlier": kind,
                           "auroc": common.auroc(lab, sc), "rates": rates, "n_points": int(len(lab)), "n_outliers": int(lab.sum())}
                    rows.append(row)
                    integrity.append_progress(progress, row)
    record = {"seeds": SEEDS, "betas": list(BETAS), "rows": rows, "summary": summarize(rows), "seconds": round(time.time() - t0, 1)}
    with integrity.open_new(final) as f:
        json.dump(record, f, indent=1)
    print(json.dumps(record["summary"], indent=1))


if __name__ == "__main__":
    main()
