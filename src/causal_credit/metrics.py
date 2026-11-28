"""Write and read the per-notebook metrics JSON that the slow tests check."""

import json
from pathlib import Path
from typing import Any

import numpy as np


def _repo_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "pyproject.toml").exists():
            return parent
    raise FileNotFoundError("pyproject.toml not found above metrics.py")


def _metrics_path(notebook: str) -> Path:
    return _repo_root() / "outputs" / f"{notebook}_metrics.json"


def _to_builtin(obj: Any) -> Any:
    if isinstance(obj, np.generic):
        return obj.item()
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def write_metrics(notebook: str, metrics: dict[str, Any]) -> Path:
    """Write `outputs/<notebook>_metrics.json` as UTF-8 and return its path."""
    path = _metrics_path(notebook)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2, default=_to_builtin),
        encoding="utf-8",
    )
    return path


def read_metrics(notebook: str) -> dict[str, Any]:
    return json.loads(_metrics_path(notebook).read_text(encoding="utf-8"))
