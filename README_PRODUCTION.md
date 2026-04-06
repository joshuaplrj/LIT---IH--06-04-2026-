# Production Build Guide

This workspace now includes executable, testable solution code for all 40 problem folders under `problem_solutions/`.

## 1) Install dependencies

```powershell
pip install -r requirements.txt
```

## 2) Build/refresh all executable solution scaffolds

```powershell
python build_all_solutions.py
```

## 3) Download all real public datasets for offline use

```powershell
python run_all.py --prepare-data
```

Datasets are stored under `offline_datasets/` and tracked in `offline_datasets/manifest.json`.

## 4) Run all problems and tests

```powershell
python run_all.py
```

Or run subset:

```powershell
python run_all.py --only CSE_P1 CSE_P2 EEE_P1
```

## 5) Validate generated artifacts

```powershell
python validate_all.py
```

## Outputs

- `results/scorecard.csv`
- `results/summary.json`
- `results/validation.csv`
- `results/validation_summary.json`

Each problem folder produces:

- `artifacts/metrics.csv`
- `artifacts/metrics.json`
- `artifacts/profile.png`
- `artifacts/result.json`
