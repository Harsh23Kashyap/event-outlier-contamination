"""Run one command and keep a gzip receipt (prt.integrity.run_with_receipt).

Usage: receipt_run.py <receipt.json.gz> <timeout_seconds> -- <command ...>
"""
import os
import sys

from prt import integrity

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    receipt_path, timeout = sys.argv[1], int(sys.argv[2])
    cmd = sys.argv[sys.argv.index("--") + 1:]
    inputs = [os.path.join(PKG, p) for p in ("PROTOCOL.md", "src/common.py", "src/run_extension.py", "environment/uv.lock")]
    r = integrity.run_with_receipt(cmd, receipt_path, cwd=PKG, timeout=timeout, inputs=inputs)
    sys.stdout.write(r["stdout"])
    sys.stderr.write(r["stderr"])
    print(f"returncode={r['returncode']} timed_out={r['timed_out']} seconds={r['seconds']}")
    sys.exit(1 if r["returncode"] is None else r["returncode"])


if __name__ == "__main__":
    main()
