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


def test_nb02_has_observational_section_before_exercises():
    nb = nbformat.read(ROOT / "notebooks" / "02_prediccion_o_causalidad.ipynb", 4)
    md = [c.source for c in nb.cells if c.cell_type == "markdown" and c.source]
    heads = [s.splitlines()[0] for s in md]
    i_plot = heads.index("## Estimaciones frente a la verdad")
    i_new = heads.index("## Experimento u observación: lo que cuesta no sortear")
    i_ex = heads.index("## Para pensar")
    assert i_plot < i_new < i_ex
    section = "\n".join(md[i_new:i_ex])
    for s in ("663", "29%", "83%", "45,307"):
        assert s in section, s
