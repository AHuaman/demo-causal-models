"""Execute a notebook from a clean state and return the metrics it wrote."""

import shutil
from collections.abc import Callable
from pathlib import Path
from typing import Any

import nbformat
import pytest
from nbclient import NotebookClient

from causal_credit.metrics import read_metrics

ROOT = Path(__file__).resolve().parents[2]
NOTEBOOKS = ROOT / "notebooks"


def _error_outputs(nb: nbformat.NotebookNode) -> list[str]:
    errors = []
    for i, cell in enumerate(nb.cells):
        for out in cell.get("outputs", []):
            if out.get("output_type") == "error":
                errors.append(f"cell {i}: {out.get('ename')}: {out.get('evalue')}")
    return errors


@pytest.fixture
def run_notebook() -> Callable[[str], dict[str, Any]]:
    """Return a function that runs `notebooks/<name>.ipynb` and reads its metrics JSON."""

    def _run(name: str) -> dict[str, Any]:
        shutil.rmtree(ROOT / "outputs", ignore_errors=True)
        nb = nbformat.read(NOTEBOOKS / f"{name}.ipynb", as_version=4)
        client = NotebookClient(
            nb,
            kernel_name="python3",
            timeout=600,
            resources={"metadata": {"path": str(NOTEBOOKS)}},
        )
        client.execute()
        errors = _error_outputs(nb)
        assert not errors, f"{name} produced error outputs: {errors}"
        return read_metrics(name)

    return _run
