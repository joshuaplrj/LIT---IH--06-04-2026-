from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


PROBLEM_ROOT = Path(__file__).resolve().parents[1]


def test_metrics_exist() -> None:
    metrics_path = PROBLEM_ROOT / "artifacts" / "metrics.csv"
    result_path = PROBLEM_ROOT / "artifacts" / "result.json"
    assert metrics_path.exists(), f"missing {metrics_path}"
    assert result_path.exists(), f"missing {result_path}"
    df = pd.read_csv(metrics_path)
    assert len(df) == 1
    payload = json.loads(result_path.read_text(encoding="utf-8"))
    assert payload["problem_code"] == "Cyber_P5"


def test_artifacts_present() -> None:
    profile = PROBLEM_ROOT / "artifacts" / "profile.png"
    assert profile.exists(), f"missing {profile}"
    assert profile.stat().st_size > 1000
