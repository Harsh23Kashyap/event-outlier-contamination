import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import common
import run_extension


def test_upstream_hashes_match():
    common.check_upstream()


def test_contamination_adds_events_and_keeps_clean_copy():
    train, _ = common.simulate(seed=999, n_train=2, n_test=1)
    before = [len(s["time_target"]) for s in train]
    dirty = common.contaminate(train, 0.3, seed=5)
    assert [len(s["time_target"]) for s in train] == before
    assert sum(len(s["time_target"]) for s in dirty) > sum(before)
    assert common.contaminate(train, 0.0, seed=5)[0]["time_target"].tolist() == train[0]["time_target"].tolist()


def _rows(delta):
    rows = []
    for seed in range(1, 9):
        for beta in (0.0, 0.1, 0.3):
            for kind in ("commiss", "omiss"):
                for method in ("model", "len"):
                    shift = delta + 0.0005 * (1 if seed % 2 else -1) if (method, kind) == ("model", "omiss") and beta else 0.0
                    rows.append({"seed": seed, "beta": beta, "method": method, "outlier": kind,
                                 "auroc": 0.7 + shift, "rates": [0.15, 1.05]})
    return rows


@pytest.mark.parametrize("delta,word", [(-0.008, "supported"), (-0.05, "refuted: drop"), (0.0, "refuted: no")])
def test_verdict_rules(delta, word):
    s = run_extension.summarize(_rows(delta))
    assert s["verdict"].startswith(word)
    assert s["mechanism_check"]["model_commission_delta_all_zero"]


def test_refuses_when_results_exist(tmp_path, monkeypatch):
    monkeypatch.setattr(run_extension, "OUT_DIR", str(tmp_path))
    (tmp_path / "extension-results.json").write_text("{}")
    from prt import integrity
    monkeypatch.setattr(integrity, "check_seal", lambda pkg: [])
    with pytest.raises(SystemExit, match="already exist"):
        run_extension.main()


def test_refuses_when_seal_broken(monkeypatch):
    from prt import integrity
    monkeypatch.setattr(integrity, "check_seal", lambda pkg: ["changed: PROTOCOL.md"])
    with pytest.raises(SystemExit, match="seal check failed"):
        run_extension.main()
