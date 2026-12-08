"""AMENDMENT-1 runner: the sealed src/run_extension.py, unmodified, with its output directory
moved to results/extension-amend1/ and created before the first progress line is written.

Seeds, betas, methods, scoring and the verdict rule all come from the sealed module.
"""
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
import run_extension  # noqa: E402

run_extension.OUT_DIR = os.path.join(PKG, "results", "extension-amend1")
if os.path.exists(os.path.join(run_extension.OUT_DIR, "progress.jsonl")):
    sys.exit("amendment-1 run directory already has progress; start AMENDMENT-2")
os.makedirs(run_extension.OUT_DIR, exist_ok=True)
run_extension.main()
