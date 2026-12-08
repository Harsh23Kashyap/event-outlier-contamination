"""Poisson MJP experiment helpers built on the upstream CPPOD simulators and baselines (MIT, siqil/CPPOD@f97bea5).

Data stay in memory; no pickles are written or loaded.
"""
import copy
import hashlib
import os
import sys

import matplotlib

matplotlib.use("Agg")
import numpy as np
from sklearn.metrics import roc_auc_score

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPSTREAM = os.environ.get("CPPOD_DIR", os.path.join(PKG, "..", "..", "cache", "repos", "CPPOD"))
UPSTREAM_SHA256 = {
    "simulation.py": "c92ca2fb3d789661d20990ecd0d56e2101daeea7fc64ace181f4e8c933e6318a",
    "baselines.py": "00e130e5c5ecc65ad91c931de73602a5646b47d002bdbe2006a46b21059afd6e",
    "util.py": "d4f83fc37b9a6dcd57b2bceb34e6cb98e6e7a8247706f6be4169e90aa627c062",
}

T_MAX = 1000
DT = 0.01
Q = np.array([[-0.05, 0.05], [0.05, -0.05]])
PARAM = np.array([0.1, 1.0])
N_TRAIN = 20
N_TEST = 20
ALPHA = 0.1


def check_upstream():
    bad = []
    for name, digest in UPSTREAM_SHA256.items():
        with open(os.path.join(UPSTREAM, name), "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != digest:
                bad.append(name)
    if bad:
        raise RuntimeError(f"upstream files differ from f97bea5: {bad}")
    if UPSTREAM not in sys.path:
        sys.path.insert(0, UPSTREAM)


def load_upstream():
    check_upstream()
    import baselines
    import simulation
    return simulation, baselines


def simulate(seed, n_train=N_TRAIN, n_test=N_TEST):
    """Same call order as simulate_data_pois.py: seed, train sequences, then test sequences."""
    simulation, _ = load_upstream()
    np.random.seed(seed)
    sim = simulation.PoisMJPSim(q=Q, param=PARAM)
    train = [sim.sim(T_MAX, DT) for _ in range(n_train)]
    test = [sim.sim(T_MAX, DT) for _ in range(n_test)]
    return train, test


def make_tests(train, test, seed_inject):
    simulation, _ = load_upstream()
    return {
        "commiss": simulation.sim_data_test_commiss(train, test, ALPHA, seed=seed_inject),
        "omiss": simulation.sim_data_test_omiss(train, test, ALPHA, seed=seed_inject),
    }


def contaminate(train, beta, seed):
    """Inject commission outliers into training sequences at beta times the empirical target rate."""
    if beta == 0:
        return copy.deepcopy(train)
    simulation, _ = load_upstream()
    return simulation.sim_data_test_commiss(train, train, beta, seed=seed)


def scores(method, train, test_set):
    """Return pooled (labels, scores, seq ids) per outlier type for one method."""
    _, baselines = load_upstream()
    out = {}
    for kind, seqs in test_set.items():
        np.random.seed(0)
        if method == "rand":
            df = baselines.detect_rand(seqs)
        elif method == "len":
            df = baselines.detect_len(seqs, baselines.fit_len(train))
        elif method == "model":
            df = baselines.detect_model_pois(seqs, baselines.fit_model_pois(train, 2))
        elif method == "true":
            df = baselines.detect_model_pois(seqs, PARAM)
        else:
            raise ValueError(method)
        out[kind] = (df["label"].to_numpy(), df[f"score_{kind}"].to_numpy(), df["seq"].to_numpy())
    return out


def auroc(labels, score):
    return float(roc_auc_score(labels, score))


def seq_bootstrap_sd(labels, score, seq, reps=200, rng_seed=0):
    """Resample test sequences with replacement, as summarize_results_std.py does (it uses 20 reps)."""
    rng = np.random.default_rng(rng_seed)
    ids = np.unique(seq)
    idx_by = {i: np.nonzero(seq == i)[0] for i in ids}
    vals = []
    for _ in range(reps):
        pick = np.concatenate([idx_by[i] for i in rng.choice(ids, size=len(ids))])
        vals.append(auroc(labels[pick], score[pick]))
    return float(np.std(vals, ddof=1))


def fitted_rates(train):
    _, baselines = load_upstream()
    return baselines.fit_model_pois(train, 2).tolist()
