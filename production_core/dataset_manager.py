from __future__ import annotations

import hashlib
import json
import shutil
import time
import urllib.request
import zipfile
from pathlib import Path

from .data_registry import DATASETS, DEFAULT_DATASET_KEYS, DatasetSpec, dataset_path


ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = ROOT / "offline_datasets"
MANIFEST_PATH = DATA_ROOT / "manifest.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _download(spec: DatasetSpec, target: Path) -> dict[str, str | int | float]:
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(target.suffix + ".tmp")
    if tmp.exists():
        tmp.unlink()

    with (
        urllib.request.urlopen(spec.url, timeout=120) as response,
        tmp.open("wb") as out,
    ):
        shutil.copyfileobj(response, out)

    tmp.replace(target)
    record: dict[str, str | int | float] = {
        "url": spec.url,
        "path": str(target.relative_to(DATA_ROOT)).replace("\\", "/"),
        "size_bytes": target.stat().st_size,
        "sha256": sha256_file(target),
        "downloaded_at_epoch": time.time(),
    }
    return record


def _extract_archives(key: str, path: Path) -> list[str]:
    extracted: list[str] = []
    if key in {"bank_zip", "student_zip"} and path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path, "r") as zf:
            out_dir = path.parent / path.stem
            out_dir.mkdir(parents=True, exist_ok=True)
            zf.extractall(out_dir)
            extracted = sorted(
                str((out_dir / name).relative_to(DATA_ROOT)).replace("\\", "/")
                for name in zf.namelist()
            )
    return extracted


def ensure_datasets(
    keys: tuple[str, ...] | None = None, force: bool = False
) -> dict[str, dict[str, object]]:
    DATA_ROOT.mkdir(parents=True, exist_ok=True)
    selected = keys or DEFAULT_DATASET_KEYS
    manifest: dict[str, dict[str, object]] = {}
    if MANIFEST_PATH.exists():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    updated = False
    for key in selected:
        if key not in DATASETS:
            raise KeyError(f"Unknown dataset key: {key}")
        spec = DATASETS[key]
        dst = dataset_path(DATA_ROOT, key)
        if force or not dst.exists():
            record = _download(spec, dst)
            extracted = _extract_archives(key, dst)
            if extracted:
                record["extracted_files"] = extracted
            manifest[key] = record
            updated = True
        else:
            current_sha = sha256_file(dst)
            if key not in manifest or manifest[key].get("sha256") != current_sha:
                manifest[key] = {
                    "url": spec.url,
                    "path": str(dst.relative_to(DATA_ROOT)).replace("\\", "/"),
                    "size_bytes": dst.stat().st_size,
                    "sha256": current_sha,
                    "downloaded_at_epoch": time.time(),
                }
                updated = True

    if updated or not MANIFEST_PATH.exists():
        MANIFEST_PATH.write_text(
            json.dumps(manifest, indent=2, sort_keys=True), encoding="utf-8"
        )
    return manifest


def get_dataset_file(key: str) -> Path:
    if key not in DATASETS:
        raise KeyError(f"Unknown dataset key: {key}")
    path = dataset_path(DATA_ROOT, key)
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset '{key}' is missing at {path}. Run `python run_all.py --prepare-data` first."
        )
    return path


if __name__ == "__main__":
    manifest = ensure_datasets()
    print(f"Prepared {len(manifest)} datasets under {DATA_ROOT}")
