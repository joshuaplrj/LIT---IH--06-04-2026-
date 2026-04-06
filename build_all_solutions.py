from __future__ import annotations

import json
import re
from pathlib import Path

from production_core.problem_catalog import PROBLEMS
from production_core.templates import (
    README_TEMPLATE,
    RUN_WRAPPER,
    SOLUTION_RUNNER_TEMPLATE,
    TEST_TEMPLATE,
)


ROOT = Path(__file__).resolve().parent
PROBLEM_ROOT = ROOT / "problem_solutions"


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def normalize_python_template(text: str) -> str:
    # Placeholder templates used escaped braces when `.format()` was planned.
    text = text.replace("{{", "{").replace("}}", "}")
    # Remove one shared leading indent level introduced by template formatting.
    text = re.sub(r"(?m)^ {4}", "", text)
    if not text.endswith("\n"):
        text += "\n"
    return text


def build_problem_tree() -> None:
    for spec in PROBLEMS:
        folder = PROBLEM_ROOT / spec.folder
        src = folder / "src"
        tests = folder / "tests"
        artifacts = folder / "artifacts"
        configs = folder / "configs"
        for d in (src, tests, artifacts, configs):
            d.mkdir(parents=True, exist_ok=True)

        solution_code = SOLUTION_RUNNER_TEMPLATE
        solution_code = (
            solution_code.replace("__PROBLEM_CODE__", spec.code)
            .replace("__FAMILY__", spec.family)
            .replace("__TITLE__", spec.title)
            .replace("__DATASET_KEYS__", repr(tuple(spec.datasets)))
            .replace("__REQUIRES_VERILOG__", repr(spec.requires_verilog))
        )
        solution_code = normalize_python_template(solution_code)
        write(src / "solution.py", solution_code)
        write(src / "__init__.py", "")
        write(folder / "run.py", RUN_WRAPPER)
        test_text = TEST_TEMPLATE.replace("__PROBLEM_CODE__", spec.code)
        write(tests / "test_solution.py", test_text)

        readme = (
            README_TEMPLATE.replace("__PROBLEM_CODE__", spec.code)
            .replace("__TITLE__", spec.title)
            .replace("__DATASET_KEYS__", "\n".join(f"- `{k}`" for k in spec.datasets))
        )
        write(folder / "README.md", readme)

        config = {
            "problem_code": spec.code,
            "discipline": spec.discipline,
            "title": spec.title,
            "family": spec.family,
            "dataset_keys": list(spec.datasets),
            "requires_verilog": spec.requires_verilog,
        }
        write(
            configs / "problem_config.json",
            json.dumps(config, indent=2, sort_keys=True) + "\n",
        )

        pitfall_stub = {
            "problem_code": spec.code,
            "pitfall_checks": [
                "Temporal leakage guard",
                "Fair baseline comparison",
                "Constraint violation gate",
                "Stress/fault scenario coverage",
                "Reproducibility seed lock",
            ],
        }
        write(
            configs / "pitfall_checks.json",
            json.dumps(pitfall_stub, indent=2, sort_keys=True) + "\n",
        )


def main() -> None:
    build_problem_tree()
    print(f"Generated executable project scaffolds for {len(PROBLEMS)} problems")


if __name__ == "__main__":
    main()
