"""Run the eight finite diagnostics and compare their complete JSON outputs."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TESTS = [
    ("square-root/limits.py", ("inequalities",), "arithmetic checks"),
    ("square-root/changes.py", ("counts", "cases"), "adaptive cost cases"),
    ("square-root/repair.py", ("totals", "outputs"), "binary repairs"),
    ("square-root/tiles.py", ("counts", "block_products"), "subset products"),
    ("square-root/assign.py", ("counts", "ordered_deals"), "ordered deals"),
    ("matching/test_fusion19.py", ("lifts",), "matching lifts"),
    ("matching/test_prob19.py", ("drift_profiles",), "deletion profiles"),
    ("matching/test_repair19.py", ("prescriptions",), "prescribed labels"),
]


def main():
    if not __debug__ or sys.version_info < (3, 10):
        raise SystemExit("Use Python 3.10 or later with assertions enabled.")
    expected = json.loads((HERE / "expected.json").read_text(encoding="utf-8"))
    if set(expected) != {path for path, _, _ in TESTS}:
        raise SystemExit("Unexpected test list in expected.json")
    for path, keys, unit in TESTS:
        output = subprocess.check_output(
            [sys.executable, "-E", "-B", "-X", "utf8", str(HERE / path)],
            cwd=HERE,
            encoding="utf-8",
        )
        actual = json.loads(output)
        if actual != expected[path]:
            raise SystemExit(f"{path} disagrees with expected.json\n{output}")
        count = actual
        for key in keys:
            count = count[key]
        print(f"PASS  {path:32} {count:>7,} {unit}", flush=True)
    print("All eight finite checks matched. The general proofs require mathematical review.")


if __name__ == "__main__":
    main()
