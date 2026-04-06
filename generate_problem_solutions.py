from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
STATEMENTS_FILE = ROOT / "Engineering_Problem_Statements.docx.txt"
JUDGES_FILE = ROOT / "Judges_Evaluation_Guide.md"
PITFALLS_FILE = ROOT / "ps pit.docx.txt"
OUT_ROOT = ROOT / "problem_solutions"


DISCIPLINE_PREFIX = {
    "Computer Science & Engineering (CSE)": "CSE",
    "CSE - Cybersecurity": "Cyber",
    "Information Technology (IT)": "IT",
    "Electrical & Electronics Engineering (EEE)": "EEE",
    "Electronics & Communication Engineering (ECE)": "ECE",
    "Mechanical Engineering (MECH)": "MECH",
    "Artificial Intelligence & Data Science (AIDS)": "AIDS",
    "Master of Business Administration (MBA)": "MBA",
}


def normalize_text(s: str) -> str:
    repl = {
        "â€”": "-",
        "—": "-",
        "–": "-",
        "−": "-",
        "â€“": "-",
        "�": "-",
        "’": "'",
        "‘": "'",
        "“": '"',
        "”": '"',
        "″": '"',
        "×": "x",
        "Ã—": "x",
        "≥": ">=",
        "≤": "<=",
        "±": "+/-",
        "Îµ": "epsilon",
        "Î»": "lambda",
        "Î±": "alpha",
        "Î²": "beta",
        "Î": "Delta",
        "Ï": "rho",
        "â†’": "->",
        "âˆ’": "-",
        "''": "'",
        "Â": "",
    }
    out = s
    for k, v in repl.items():
        out = out.replace(k, v)
    out = " ".join(out.strip().split())
    return out


def to_ascii(s: str) -> str:
    return normalize_text(s).encode("ascii", "ignore").decode("ascii").strip()


def slugify(s: str) -> str:
    s = to_ascii(s)
    s = re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")
    return s[:90] if s else "problem"


def parse_statements(path: Path) -> list[dict[str, str]]:
    lines = [
        normalize_text(x)
        for x in path.read_text(encoding="utf-8", errors="ignore").splitlines()
    ]
    current_discipline = ""
    problems: list[dict[str, str]] = []

    for i, line in enumerate(lines):
        if not line:
            continue

        if line in DISCIPLINE_PREFIX:
            current_discipline = line
            continue

        m = re.match(r"^P([1-5])\s+-\s+(.+)$", line)
        if not m or not current_discipline:
            continue

        statement = ""
        deliverables = ""
        if i + 1 < len(lines) and lines[i + 1].startswith("Problem Statement:"):
            statement = lines[i + 1].replace("Problem Statement:", "", 1).strip()
        if i + 2 < len(lines) and lines[i + 2].startswith("Expected Deliverables:"):
            deliverables = lines[i + 2].replace("Expected Deliverables:", "", 1).strip()

        problems.append(
            {
                "discipline": current_discipline,
                "prefix": DISCIPLINE_PREFIX[current_discipline],
                "problem": f"P{m.group(1)}",
                "title": m.group(2).strip(),
                "statement": statement,
                "deliverables": deliverables,
            }
        )

    if len(problems) != 40:
        raise ValueError(
            f"Expected 40 problems in statements file, got {len(problems)}"
        )
    return problems


def parse_judges(path: Path) -> dict[tuple[str, str], dict[str, object]]:
    lines = [
        normalize_text(x)
        for x in path.read_text(encoding="utf-8", errors="ignore").splitlines()
    ]
    out: dict[tuple[str, str], dict[str, object]] = {}

    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^###\s+([A-Za-z]+)\s+(P[1-5])\s+-\s+(.+)$", line)
        if not m:
            i += 1
            continue

        prefix = m.group(1)
        pid = m.group(2)
        title = m.group(3).strip()

        section: list[str] = []
        i += 1
        while i < len(lines) and not lines[i].startswith("### "):
            section.append(lines[i])
            i += 1

        steps: list[str] = []
        criteria: list[dict[str, str]] = []
        key_deliverables: list[str] = []

        j = 0
        while j < len(section):
            cur = section[j]

            if cur == "#### Canonical Solution Approach":
                j += 1
                while j < len(section) and not section[j].startswith("#### "):
                    step_line = section[j]
                    m_step = re.match(r"^\d+\.\s+\*\*(.+?)\*\*:?\s*(.*)$", step_line)
                    if m_step:
                        head = m_step.group(1).strip().rstrip(":")
                        tail = m_step.group(2).strip()
                        steps.append(f"{head}: {tail}" if tail else head)
                    else:
                        m_step_plain = re.match(r"^\d+\.\s+(.+)$", step_line)
                        if m_step_plain:
                            steps.append(m_step_plain.group(1).strip())
                    j += 1
                continue

            if cur == "#### Key Deliverables Checklist":
                j += 1
                while j < len(section) and not section[j].startswith("#### "):
                    dline = section[j]
                    if dline.startswith("- [ ]"):
                        key_deliverables.append(dline.replace("- [ ]", "", 1).strip())
                    j += 1
                continue

            if cur == "#### Evaluation Criteria":
                j += 1
                while j < len(section) and not section[j].startswith("|"):
                    if section[j].startswith("#### "):
                        break
                    j += 1

                while j < len(section) and section[j].startswith("|"):
                    row = section[j]
                    parts = [p.strip() for p in row.strip("|").split("|")]
                    if len(parts) >= 3:
                        first = parts[0]
                        if first.lower() not in {"criterion", "---"} and set(first) != {
                            "-"
                        }:
                            criteria.append(
                                {
                                    "criterion": parts[0],
                                    "points": parts[1],
                                    "look_for": parts[2],
                                }
                            )
                    j += 1
                continue

            j += 1

        out[(prefix, pid)] = {
            "title": title,
            "steps": steps,
            "criteria": criteria,
            "key_deliverables": key_deliverables,
        }

    if len(out) != 40:
        raise ValueError(f"Expected 40 problems in judges file, got {len(out)}")
    return out


def parse_pitfalls(path: Path) -> dict[tuple[str, str], list[str]]:
    lines = [
        normalize_text(x)
        for x in path.read_text(encoding="utf-8", errors="ignore").splitlines()
    ]

    out: dict[tuple[str, str], list[str]] = {}
    current_prefix = ""
    current_pid = ""

    for line in lines:
        if not line:
            continue

        low = line.lower()
        if low.startswith("cse - core cs"):
            current_prefix = "CSE"
            current_pid = ""
            continue
        if low.startswith("cse - cybersecurity"):
            current_prefix = "Cyber"
            current_pid = ""
            continue
        if low.startswith("information technology"):
            current_prefix = "IT"
            current_pid = ""
            continue
        if low.startswith("electrical & electronics engineering"):
            current_prefix = "EEE"
            current_pid = ""
            continue
        if low.startswith("electronics & communication engineering"):
            current_prefix = "ECE"
            current_pid = ""
            continue
        if low.startswith("mechanical engineering"):
            current_prefix = "MECH"
            current_pid = ""
            continue
        if low.startswith("artificial intelligence & data science"):
            current_prefix = "AIDS"
            current_pid = ""
            continue
        if low.startswith("master of business administration"):
            current_prefix = "MBA"
            current_pid = ""
            continue

        m = re.match(r"^P([1-5])\s+-\s+(.+)$", line)
        if m and current_prefix:
            current_pid = f"P{m.group(1)}"
            out[(current_prefix, current_pid)] = []
            continue

        if current_prefix and current_pid:
            out[(current_prefix, current_pid)].append(line)

    # Remove obvious non-pitfall overflow lines if any appear.
    for key, vals in list(out.items()):
        cleaned = []
        for v in vals:
            if re.match(
                r"^(CSE|Information Technology|Electrical & Electronics Engineering|Electronics & Communication Engineering|Mechanical Engineering|Artificial Intelligence & Data Science|Master of Business Administration)\b",
                v,
            ):
                continue
            cleaned.append(v)
        out[key] = cleaned[:5]

    if len(out) != 40:
        raise ValueError(f"Expected 40 problems in pitfalls file, got {len(out)}")
    return out


def split_deliverables(deliverables_text: str) -> list[str]:
    text = to_ascii(deliverables_text)
    if not text:
        return []
    items = [x.strip().rstrip(".") for x in re.split(r",\s*", text) if x.strip()]
    return items


def mitigation_for(pitfall: str) -> str:
    p = pitfall.lower()

    if "false positive" in p or "fpr" in p:
        return "Calibrate thresholds on imbalanced validation data and report precision, recall, and FPR with confidence intervals."
    if "latency" in p or "200ms" in p or "<5 ms" in p or "500 ms" in p:
        return "Instrument end-to-end timestamps and add automated SLA tests that fail when latency budgets are exceeded."
    if "privacy" in p or "threat model" in p or "key" in p or "zk" in p:
        return "Document trust boundaries, prove what metadata leaks, and run adversarial tests against the stated threat model."
    if "benchmark" in p or "comparison" in p or "baseline" in p:
        return "Use fair budgets, fixed seeds, and identical data splits; publish scripts so every baseline is reproducible."
    if "convergence" in p or "non-convergence" in p or "oscillat" in p:
        return "Track run-to-run stability across multiple seeds and stop only when convergence criteria are met."
    if "partition" in p or "split-brain" in p:
        return "Include explicit fault-injection scenarios for partition and split-brain, then verify expected safety behavior."
    if "drift" in p or "non-stationary" in p:
        return "Evaluate under temporal shift and include adaptive retraining or drift detection with trigger thresholds."
    if "fairness" in p or "demographic" in p:
        return "Report per-group performance, identify worst-case disparity, and apply mitigation before final scoring."
    if "look-ahead" in p or "temporal" in p:
        return "Use strict time-ordered splits and point-in-time features to avoid leakage."
    if "constraint" in p or "violation" in p:
        return "Add explicit hard-constraint checks and reject any candidate output that violates feasibility rules."
    if "calibration" in p or "confidence" in p:
        return "Evaluate reliability curves and calibration metrics, then tune thresholds on validation data only."
    if "thermal" in p:
        return "Run both steady-state and transient thermal simulations and enforce safe margins at worst operating points."
    if "misalignment" in p:
        return "Validate across the full specified offset range and separate safety faults from performance degradation events."
    if "policy" in p or "synthes" in p:
        return "Define formal policy constraints, runtime budgets, and a safe fallback if synthesis does not converge in time."

    return "Turn this into a pass/fail validation gate with measurable thresholds and include the evidence in the final report."


def render_solution_doc(
    problem: dict[str, str], judge: dict[str, object], pitfalls: list[str]
) -> str:
    prefix = to_ascii(problem["prefix"])
    pid = to_ascii(problem["problem"])
    title = to_ascii(problem["title"])
    objective = to_ascii(problem["statement"])
    discipline = to_ascii(problem["discipline"])

    steps = [to_ascii(x) for x in (judge.get("steps") or [])]
    criteria = judge.get("criteria") or []
    key_delivs = [to_ascii(x) for x in (judge.get("key_deliverables") or [])]

    statement_delivs = split_deliverables(problem["deliverables"])
    merged_delivs: list[str] = []
    for item in statement_delivs + key_delivs:
        if item and item not in merged_delivs:
            merged_delivs.append(item)

    lines: list[str] = []
    lines.append(f"# {prefix} {pid} - {title}")
    lines.append("")
    lines.append("## Discipline")
    lines.append(f"{discipline}")
    lines.append("")
    lines.append("## Problem Objective")
    lines.append(objective)
    lines.append("")
    lines.append("## Full Solution Blueprint")
    if steps:
        for idx, step in enumerate(steps, start=1):
            lines.append(f"{idx}. {step}")
    else:
        lines.append("1. Define system architecture and interfaces.")
        lines.append("2. Implement core algorithm and constraints.")
        lines.append("3. Build evaluation harness with reproducible metrics.")
        lines.append("4. Stress test with edge/failure scenarios.")
        lines.append("5. Document trade-offs and final results.")
    lines.append("")

    lines.append("## Deliverables Package")
    if merged_delivs:
        for item in merged_delivs:
            lines.append(f"- {item}")
    else:
        lines.append("- Working implementation")
        lines.append("- Evaluation report with quantitative metrics")
        lines.append("- Architecture and design rationale")
    lines.append("")

    lines.append("## Rubric Coverage Matrix")
    lines.append("| Criterion | Points | Evidence to Produce |")
    lines.append("|---|---:|---|")
    if criteria:
        for row in criteria:
            c = to_ascii(str(row.get("criterion", "")))
            pts = to_ascii(str(row.get("points", "")))
            look = to_ascii(str(row.get("look_for", "")))
            evidence = f"Demonstrate {look.lower().rstrip('.')}; include metric table, plots, and reproducible run command."
            lines.append(f"| {c} | {pts} | {evidence} |")
    else:
        lines.append(
            "| Technical correctness | 30 | Functional tests pass with clear quantitative metrics. |"
        )
        lines.append(
            "| Depth of understanding | 25 | Design rationale and trade-off analysis included. |"
        )
        lines.append(
            "| Completeness | 20 | All requested artifacts are present and reproducible. |"
        )
        lines.append(
            "| Innovation | 15 | At least one strong extension beyond baseline approach. |"
        )
        lines.append(
            "| Documentation | 10 | Clear write-up with diagrams and experiment logs. |"
        )
    lines.append("")

    lines.append("## Pitfall-Proof Controls (ps pit) ")
    if pitfalls:
        for i, pit in enumerate(pitfalls, start=1):
            clean_pit = to_ascii(pit)
            lines.append(f"{i}. Risk: {clean_pit}")
            lines.append(f"   Control: {mitigation_for(clean_pit)}")
    else:
        lines.append(
            "1. Risk: Missing edge-case validation can invalidate final metrics."
        )
        lines.append(
            "   Control: Add explicit edge-case tests and include results in the report."
        )
    lines.append("")

    lines.append("## Final Acceptance Checklist")
    lines.append("- All requested deliverables are present in this folder.")
    lines.append("- Every scoring criterion has direct quantitative evidence.")
    lines.append("- Every listed pitfall has a mapped control and test.")
    lines.append("- Experiments are reproducible from a clean environment.")
    lines.append(
        "- Report clearly states assumptions, limits, and future improvements."
    )
    lines.append("")

    return "\n".join(lines) + "\n"


def write_index(
    path: Path, problems: list[dict[str, str]], folder_map: dict[tuple[str, str], str]
) -> None:
    lines: list[str] = []
    lines.append("# All Problem Solutions")
    lines.append("")
    lines.append(
        "This directory contains one dedicated folder for each problem statement."
    )
    lines.append("")
    lines.append("| # | Problem | Folder |")
    lines.append("|---:|---|---|")
    for idx, p in enumerate(problems, start=1):
        key = (p["prefix"], p["problem"])
        folder = folder_map[key]
        lines.append(
            f"| {idx} | {to_ascii(p['prefix'])} {to_ascii(p['problem'])} - {to_ascii(p['title'])} | `{folder}` |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    problems = parse_statements(STATEMENTS_FILE)
    judges = parse_judges(JUDGES_FILE)
    pitfalls = parse_pitfalls(PITFALLS_FILE)

    OUT_ROOT.mkdir(parents=True, exist_ok=True)

    folder_map: dict[tuple[str, str], str] = {}

    for idx, problem in enumerate(problems, start=1):
        key = (problem["prefix"], problem["problem"])
        if key not in judges:
            raise KeyError(f"Missing judges section for {key}")
        if key not in pitfalls:
            raise KeyError(f"Missing pitfalls section for {key}")

        folder_name = f"{idx:02d}_{problem['prefix']}_{problem['problem']}_{slugify(problem['title'])}"
        folder_path = OUT_ROOT / folder_name
        folder_path.mkdir(parents=True, exist_ok=True)
        folder_map[key] = folder_name

        solution_text = render_solution_doc(problem, judges[key], pitfalls[key])
        (folder_path / "SOLUTION.md").write_text(solution_text, encoding="utf-8")

    write_index(OUT_ROOT / "README.md", problems, folder_map)

    print(f"Created {len(problems)} solution folders in {OUT_ROOT}")


if __name__ == "__main__":
    main()
