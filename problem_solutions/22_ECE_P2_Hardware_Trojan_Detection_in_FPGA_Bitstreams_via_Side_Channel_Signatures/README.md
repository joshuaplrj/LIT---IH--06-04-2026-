# ECE_P2 - Hardware Trojan Detection in FPGA Bitstreams via Side-Channel

Production implementation for `ECE_P2` using real public offline datasets.

## Run

```powershell
python run.py
```

## Test

```powershell
python -m pytest tests -q
```

## Outputs

- `artifacts/metrics.csv`
- `artifacts/metrics.json`
- `artifacts/profile.png`
- `artifacts/result.json`

## Dataset Keys

- `nsl_kdd_train`

## Notes

- Existing `SOLUTION.md` stays as the formal design and rubric mapping.
- This folder now includes executable code, tests, and reproducible artifacts.
