"""Check a replicate card exported from the bench against the site's data.json. Exit 0 when it is accepted."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = ("commiss", "omiss")
METHODS = ("model", "len", "rand")


def load_data():
    for rel in ("../dist/data.json", "../public/data.json"):
        path = os.path.join(HERE, rel)
        if os.path.exists(path):
            return json.load(open(path))
    sys.exit("data.json not found next to the site")


def rows_for(data, seed, beta):
    return [r for r in data["rows"] if r["seed"] == seed and r["beta"] in (0.0, beta) and r["method"] in METHODS]


def check(card, data):
    problems = []
    for key in ("schema", "package_version", "data_sha256", "claim_ids", "replicate", "beta", "readings"):
        if key not in card:
            problems.append(f"missing {key}")
    if problems:
        return problems
    if card["data_sha256"] != data["data_sha256"]:
        problems.append("data_sha256 does not match this site's data")
    if card["package_version"] != data["package_version"]:
        problems.append("package_version differs")
    known = {c["id"] for c in data["claims"]}
    problems += [f"unknown claim id {c}" for c in card["claim_ids"] if c not in known]
    if card["beta"] not in data["betas"] or card["beta"] == 0.0:
        problems.append("beta must be one of the contaminated levels")
    seeds = [card["replicate"]] + ([card["compare_with"]] if card.get("compare_with") is not None else [])
    expected = []
    for seed in seeds:
        if seed not in data["seeds"]:
            problems.append(f"replicate {seed} is not in the cohort")
            continue
        src = {(r["method"], r["outlier"], r["beta"]): r for r in rows_for(data, seed, card["beta"])}
        for m in METHODS:
            for k in KINDS:
                clean, cont = src[(m, k, 0.0)], src[(m, k, card["beta"])]
                expected.append({"replicate": seed, "method": m, "outlier": k, "clean_auroc": clean["auroc"],
                                 "contaminated_auroc": cont["auroc"], "change": cont["auroc"] - clean["auroc"]})
    got = card["readings"]
    if len(got) != len(expected):
        problems.append(f"expected {len(expected)} readings, found {len(got)}")
    for e, g in zip(expected, got):
        for key, value in e.items():
            if key not in g:
                problems.append(f"reading lacks {key}")
            elif isinstance(value, float) and abs(g[key] - value) > 1e-12:
                problems.append(f"{e['method']} {e['outlier']} replicate {e['replicate']}: {key} differs")
            elif not isinstance(value, float) and g[key] != value:
                problems.append(f"{e['method']} {e['outlier']} replicate {e['replicate']}: {key} differs")
    return problems


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: check_export.py <card.json>")
    card = json.load(open(sys.argv[1]))
    problems = check(card, load_data())
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
