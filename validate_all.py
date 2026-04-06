from __future__ import annotations

import csv
import json
from pathlib import Path

from production_core.problem_catalog import PROBLEMS


ROOT = Path(__file__).resolve().parent
PROBLEM_ROOT = ROOT / "problem_solutions"
RESULTS = ROOT / "results"


def validate_problem(folder: Path, problem_code: str) -> list[str]:
    errors: list[str] = []
    required = [
        folder / "src" / "solution.py",
        folder / "run.py",
        folder / "tests" / "test_solution.py",
        folder / "README.md",
        folder / "configs" / "problem_config.json",
        folder / "artifacts" / "metrics.csv",
        folder / "artifacts" / "metrics.json",
        folder / "artifacts" / "profile.png",
        folder / "artifacts" / "result.json",
    ]
    for p in required:
        if not p.exists():
            errors.append(f"missing:{p}")

    result_path = folder / "artifacts" / "result.json"
    if result_path.exists():
        payload = json.loads(result_path.read_text(encoding="utf-8"))
        if payload.get("problem_code") != problem_code:
            errors.append(f"result_code_mismatch:{problem_code}")
    return errors


def main() -> None:
    rows: list[dict[str, str]] = []
    for spec in PROBLEMS:
        folder = PROBLEM_ROOT / spec.folder
        errs = validate_problem(folder, spec.code)
        rows.append(
            {
                "problem_code": spec.code,
                "status": "pass" if not errs else "fail",
                "errors": " | ".join(errs),
            }
        )

    RESULTS.mkdir(parents=True, exist_ok=True)
    out_csv = RESULTS / "validation.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["problem_code", "status", "errors"])
        writer.writeheader()
        writer.writerows(rows)

    summary = {
        "total": len(rows),
        "pass": sum(1 for r in rows if r["status"] == "pass"),
        "fail": sum(1 for r in rows if r["status"] == "fail"),
        "validation_csv": str(out_csv),
    }
    (RESULTS / "validation_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
