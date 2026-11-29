"""Fast checks on the committed notebooks (no execution)."""

from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parents[2]
NB = sorted((ROOT / "notebooks").glob("*.ipynb"))


def test_notebooks_use_python3_kernel():
    for p in NB:
        assert nbformat.read(p, 4).metadata["kernelspec"]["name"] == "python3", p.name


def test_notebooks_do_not_read_outputs():
    for p in NB:
        code = "\n".join(c.source for c in nbformat.read(p, 4).cells if c.cell_type == "code")
        assert "read_metrics" not in code and "outputs/" not in code, p.name
