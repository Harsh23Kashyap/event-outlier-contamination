"""Clean rerun: the sealed src/run_extension.py, unmodified, writing to results/rerun-clean/.

Started with python -B and PYTHONDONTWRITEBYTECODE=1 after removing package __pycache__ folders.
"""
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
import run_extension  # noqa: E402

run_extension.OUT_DIR = os.path.join(PKG, "results", "rerun-clean")
if os.path.exists(run_extension.OUT_DIR):
    sys.exit("results/rerun-clean exists; a rerun is never repeated into the same directory")
os.makedirs(run_extension.OUT_DIR)
run_extension.main()
