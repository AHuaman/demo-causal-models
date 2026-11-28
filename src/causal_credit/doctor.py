"""Environment check: run before class with `python -m causal_credit.doctor`."""

import importlib
import sys
import time
from dataclasses import dataclass
from importlib import metadata

LIBRARIES = (
    "dowhy",
    "doubleml",
    "rdrobust",
    "rddensity",
    "pyfixest",
    "moderndid",
    "lightgbm",
    "xgboost",
    "shap",
)
MIN_PYTHON = (3, 13)


@dataclass(frozen=True)
class Check:
    name: str
    ok: bool
    detail: str


def _check_python() -> Check:
    version = ".".join(str(part) for part in sys.version_info[:3])
    return Check("python", sys.version_info[:2] >= MIN_PYTHON, version)


def _check_library(name: str) -> Check:
    start = time.perf_counter()
    try:
        importlib.import_module(name)
    except Exception as exc:  # any import failure means the library is unusable
        return Check(name, False, f"{type(exc).__name__}: {exc}")
    seconds = time.perf_counter() - start
    try:
        version = metadata.version(name)
    except metadata.PackageNotFoundError:
        version = "?"
    detail = f"{version}, import en {seconds:.1f} s" if name == "dowhy" else version
    return Check(name, True, detail)


def run_checks() -> list[Check]:
    return [_check_python(), *(_check_library(name) for name in LIBRARIES)]


def main() -> int:
    checks = run_checks()
    for check in checks:
        print(f"{'✓' if check.ok else '✗'} {check.name}: {check.detail}")
    ok = all(check.ok for check in checks)
    print("Todo listo para la sesión." if ok else "Corrige los ✗ antes de clase.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to cp1252
    sys.exit(main())
