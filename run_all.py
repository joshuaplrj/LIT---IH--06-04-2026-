from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
import time
from pathlib import Path

from production_core.dataset_manager import DATA_ROOT, MANIFEST_PATH, ensure_datasets
from production_core.problem_catalog import PROBLEMS


ROOT = Path(__file__).resolve().parent
PROBLEM_ROOT = ROOT / "problem_solutions"
RESULTS_ROOT = ROOT / "results"


def run_problem(problem_folder: Path) -> tuple[int, str]:
    run_py = problem_folder / "run.py"
    if not run_py.exists():
        return 1, "missing run.py"
    proc = subprocess.run(
        [sys.executable, str(run_py)],
        cwd=problem_folder,
        capture_output=True,
        text=True,
        timeout=900,
    )
    if proc.returncode != 0:
        detail = (proc.stdout + "\n" + proc.stderr).strip()[-2000:]
        return proc.returncode, detail
    return 0, proc.stdout.strip()[-1000:]


def run_tests(problem_folder: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "tests", "-q"],
        cwd=problem_folder,
        capture_output=True,
        text=True,
        timeout=900,
    )
    detail = (proc.stdout + "\n" + proc.stderr).strip()[-2000:]
    return proc.returncode, detail


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run all generated production solutions"
    )
    parser.add_argument(
        "--prepare-data",
        action="store_true",
        help="Download and cache all public datasets",
    )
    parser.add_argument(
        "--build", action="store_true", help="Regenerate scaffolds before running"
    )
    parser.add_argument(
        "--only", nargs="*", default=[], help="Optional list of problem codes to run"
    )
    args = parser.parse_args()

    if args.build:
        subprocess.run([sys.executable, "build_all_solutions.py"], cwd=ROOT, check=True)

    if args.prepare_data:
        manifest = ensure_datasets()
        print(f"Prepared {len(manifest)} datasets at {DATA_ROOT}")
        print(f"Manifest: {MANIFEST_PATH}")

    RESULTS_ROOT.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, str]] = []

    selected = [p for p in PROBLEMS if not args.only or p.code in set(args.only)]
    for spec in selected:
        folder = PROBLEM_ROOT / spec.folder
        start = time.time()
        run_code, run_log = run_problem(folder)
        test_code, test_log = run_tests(folder)
        elapsed = time.time() - start

        status = "pass" if run_code == 0 and test_code == 0 else "fail"
        rows.append(
            {
                "problem_code": spec.code,
                "discipline": spec.discipline,
                "status": status,
                "run_rc": str(run_code),
                "test_rc": str(test_code),
                "elapsed_sec": f"{elapsed:.2f}",
                "folder": spec.folder,
            }
        )

        log_path = RESULTS_ROOT / f"{spec.code}_log.txt"
        log_path.write_text(
            f"RUN RC: {run_code}\n{run_log}\n\nTEST RC: {test_code}\n{test_log}\n",
            encoding="utf-8",
        )
        print(f"[{status.upper()}] {spec.code} ({elapsed:.1f}s)")

    csv_path = RESULTS_ROOT / "scorecard.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "problem_code",
                "discipline",
                "status",
                "run_rc",
                "test_rc",
                "elapsed_sec",
                "folder",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "total": len(rows),
        "pass": sum(1 for r in rows if r["status"] == "pass"),
        "fail": sum(1 for r in rows if r["status"] == "fail"),
        "scorecard": str(csv_path),
    }
    (RESULTS_ROOT / "summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
