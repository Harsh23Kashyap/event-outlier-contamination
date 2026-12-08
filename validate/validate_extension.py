"""Independent validator for results/extension-amend1/.

Reads only raw outputs (progress.jsonl, extension-results.json), PROTOCOL.md and results/freeze.json.
Imports no package code. Rules come from PROTOCOL.md: cohort seeds 1 to 8, betas 0, 0.1, 0.3,
methods rand, len, model, outlier types commiss and omiss, paired change against beta 0,
one-sample t interval, verdict rules in the order given there.

AUROC itself cannot be recomputed here: the runner saved AUROC values, not per-point scores.

Usage: python3 validate/validate_extension.py [out.json]
"""
import copy
import hashlib
import json
import math
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUN = "results/extension-amend1"
SEEDS = list(range(1, 9))
BETAS = [0.0, 0.1, 0.3]
METHODS = ["rand", "len", "model"]
KINDS = ["commiss", "omiss"]
T975_DF7 = 2.3646242515927844  # Student t 0.975 quantile, 7 degrees of freedom
TOL = 1e-12


def sha(rel):
    with open(os.path.join(PKG, rel), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load():
    with open(os.path.join(PKG, RUN, "extension-results.json")) as f:
        res = json.load(f)
    with open(os.path.join(PKG, RUN, "progress.jsonl")) as f:
        prog = [json.loads(line) for line in f if line.strip()]
    return res, prog


def ci(xs):
    n = len(xs)
    mean = sum(xs) / n
    sd = math.sqrt(sum((x - mean) ** 2 for x in xs) / (n - 1)) if n > 1 else 0.0
    hw = T975_DF7 * sd / math.sqrt(n) if n == 8 else float("nan")
    return {"n": n, "mean": mean, "sd": sd, "ci95": [mean - hw, mean + hw], "half_width": hw}


def verdict(c):
    lo, hi = c["ci95"]
    if c["half_width"] > 0.002:
        return "inconclusive"
    if lo > -0.02 and hi < 0:
        return "supported"
    if c["mean"] <= -0.02:
        return "refuted"
    if lo <= 0 <= hi:
        return "refuted"
    return "inconclusive"


def close(a, b):
    if isinstance(a, dict):
        return isinstance(b, dict) and set(a) == set(b) and all(close(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return isinstance(b, list) and len(a) == len(b) and all(close(x, y) for x, y in zip(a, b))
    return abs(a - b) <= 1e-9


def check(res, prog):
    checks = []

    def add(name, ok, detail=""):
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    rows = res["rows"]
    expected = [(s, b, m, k) for s in SEEDS for b in BETAS for m in METHODS for k in KINDS]
    keys = [(r["seed"], r["beta"], r["method"], r["outlier"]) for r in rows]
    add("row count", len(rows) == 144, f"{len(rows)} of 144 (8 seeds x 3 betas x 3 methods x 2 types)")
    add("grid order and membership", keys == expected, "rows follow seed, beta, method, type order with no gaps or extras")
    add("cohort split", res.get("seeds") == SEEDS and res.get("betas") == BETAS
        and not ({r["seed"] for r in rows} & ({0} | set(range(1000, 1005)))),
        "seeds 1 to 8 only; seed 0 and 1000 to 1004 absent")
    add("progress.jsonl equals rows", prog == rows, f"{len(prog)} progress lines")
    add("auroc range", all(0.0 <= r["auroc"] <= 1.0 for r in rows))

    if keys != expected:
        return checks, None, "invalid", None  # later checks need the full grid
    idx = {k: r for k, r in zip(keys, rows)}
    # test data are shared across betas and methods in a replicate, so counts must agree
    cnt_ok = all(len({(idx[(s, b, m, k)]["n_points"], idx[(s, b, m, k)]["n_outliers"]) for b in BETAS for m in METHODS}) == 1
                 for s in SEEDS for k in KINDS)
    add("test counts shared within seed and type", cnt_ok)
    frac = [idx[(s, 0.0, "model", k)]["n_outliers"] / idx[(s, 0.0, "model", k)]["n_points"] for s in SEEDS for k in KINDS]
    add("outlier fraction near alpha 0.1", all(0.05 < f < 0.12 for f in frac), f"range {min(frac):.4f} to {max(frac):.4f}")
    comm_more = all(idx[(s, 0.0, "model", "omiss")]["n_points"] != idx[(s, 0.0, "model", "commiss")]["n_points"] for s in SEEDS)
    add("commission and omission test sets differ", comm_more)
    rates_ok = all(len({tuple(idx[(s, b, m, k)]["rates"]) for m in METHODS for k in KINDS}) == 1 for s in SEEDS for b in BETAS)
    add("fitted rates shared across methods within seed and beta", rates_ok)
    add("rand independent of training", all(len({idx[(s, b, "rand", k)]["auroc"] for b in BETAS}) == 1 for s in SEEDS for k in KINDS))

    def deltas(m, k, b):
        return [idx[(s, b, m, k)]["auroc"] - idx[(s, 0.0, m, k)]["auroc"] for s in SEEDS]

    prim = ci(deltas("model", "omiss", 0.3))
    summ = res["summary"]
    add("primary endpoint recomputed", close(prim, summ["primary_model_omiss_beta0.3"]),
        f"mean {prim['mean']:.6f}, CI ({prim['ci95'][0]:.6f}, {prim['ci95'][1]:.6f}), half-width {prim['half_width']:.6f}")
    v = verdict(prim)
    add("verdict recomputed", summ["verdict"].split(":")[0] == v, f"recomputed {v}; reported '{summ['verdict']}'")
    sec = {f"{m}_{k}_beta{b}": ci(deltas(m, k, b)) for m in ("model", "len") for k in KINDS for b in (0.1, 0.3)}
    add("secondary measures recomputed", close(sec, summ["secondary"]), f"{len(sec)} of {len(summ['secondary'])}")
    mech = {"fitted_rate_order_kept": all(r["rates"][0] < r["rates"][1] for r in rows if r["method"] == "model"),
            "model_commission_delta_all_zero": all(abs(x) < TOL for b in (0.1, 0.3) for x in deltas("model", "commiss", b))}
    add("mechanism check recomputed", mech == summ["mechanism_check"], json.dumps(mech))
    add("len omission change exactly 0", all(abs(x) < TOL for b in (0.1, 0.3) for x in deltas("len", "omiss", b)))
    clean = {m: {k: sum(idx[(s, 0.0, m, k)]["auroc"] for s in SEEDS) / 8 for k in KINDS} for m in METHODS}
    add("paper ordering on clean training (model > len > rand)",
        all(clean["model"][k] > clean["len"][k] > clean["rand"][k] for k in KINDS),
        json.dumps({m: {k: round(x, 4) for k, x in d.items()} for m, d in clean.items()}))
    return checks, prim, v, clean


def seal_checks():
    with open(os.path.join(PKG, "results/freeze.json")) as f:
        fz = json.load(f)
    bad = [p for p, h in fz["files"].items() if sha(p) != h]
    return {"name": "sealed file hashes", "ok": not bad, "detail": f"{len(fz['files']) - len(bad)} of {len(fz['files'])} match freeze.json"}


def corruptions(res, prog):
    out = []

    def run(name, mutate):
        r, p = copy.deepcopy(res), copy.deepcopy(prog)
        mutate(r, p)
        checks, *_ = check(r, p)
        out.append({"name": name, "rejected": not all(c["ok"] for c in checks),
                    "failed_checks": [c["name"] for c in checks if not c["ok"]]})

    def reorder(r, p):
        r["rows"][4], r["rows"][10] = r["rows"][10], r["rows"][4]
        p[4], p[10] = p[10], p[4]

    def score(r, p):
        i = next(j for j, x in enumerate(r["rows"]) if (x["seed"], x["beta"], x["method"], x["outlier"]) == (3, 0.3, "model", "omiss"))
        r["rows"][i]["auroc"] += 0.003
        p[i]["auroc"] += 0.003

    def membership(r, p):
        for x in r["rows"] + p:
            if x["seed"] == 8:
                x["seed"] = 1003

    def label(r, p):
        for x in (r["rows"][5], p[5]):
            x["outlier"] = "commiss"

    def label_swap(r, p):
        for rr in (r["rows"], p):
            i = next(j for j, x in enumerate(rr) if (x["seed"], x["beta"], x["method"], x["outlier"]) == (2, 0.3, "model", "commiss"))
            rr[i]["auroc"], rr[i + 1]["auroc"] = rr[i + 1]["auroc"], rr[i]["auroc"]

    def progress_only(r, p):
        p[20]["auroc"] -= 1e-6

    run("reorder two rows", reorder)
    run("score change on one primary row", score)
    run("membership change: seed 8 replaced by development seed 1003", membership)
    run("label flip: omission row relabelled commission", label)
    run("label flip: commission and omission values swapped on one pair", label_swap)
    run("progress.jsonl differs from final rows", progress_only)
    return out


def main():
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(PKG, "results", "extension-validation.json")
    res, prog = load()
    checks, prim, v, clean = check(res, prog)
    if prim is None:
        sys.exit("grid check failed; no record written: " + json.dumps(checks))
    checks.append(seal_checks())
    corr = corruptions(res, prog)
    rec = {
        "validator": "validate/validate_extension.py",
        "inputs": {f"{RUN}/extension-results.json": sha(f"{RUN}/extension-results.json"),
                   f"{RUN}/progress.jsonl": sha(f"{RUN}/progress.jsonl"),
                   "PROTOCOL.md": sha("PROTOCOL.md"), "results/freeze.json": sha("results/freeze.json")},
        "passed": all(c["ok"] for c in checks) and all(t["rejected"] for t in corr),
        "checks": checks,
        "corruption_tests": corr,
        "recomputed": {"primary_endpoint": prim["mean"], "primary_ci95": prim["ci95"],
                       "primary_half_width": prim["half_width"], "verdict": v, "clean_means": clean},
        "not_checked": "AUROC from per-point scores: the runner saved AUROC values only, so the Mann-Whitney step is not recomputed here.",
    }
    if os.path.exists(out_path):
        sys.exit(f"{out_path} exists; write a new record")
    with open(out_path, "x") as f:
        json.dump(rec, f, indent=1)
    print(json.dumps({"passed": rec["passed"], "failed": [c["name"] for c in checks if not c["ok"]],
                      "corruptions_rejected": sum(t["rejected"] for t in corr), "of": len(corr)}))


if __name__ == "__main__":
    main()
