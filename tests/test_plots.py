import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from causal_credit.estimators import Estimate  # noqa: E402
from causal_credit.plots import draw_dag, love_plot, plot_estimates, plot_overlap  # noqa: E402


def test_plot_estimates_draws_truth_line():
    ax = plot_estimates(
        [Estimate("naive", -0.04, -0.05, -0.03), Estimate("AIPW", 0.015)], truth=0.02
    )
    xs = [line.get_xdata()[0] for line in ax.get_lines()]
    assert 0.02 in xs
    assert ax.get_xlabel() == "Efecto sobre la probabilidad de default"
    plt.close("all")


def test_plot_estimates_xlabel_and_ax():
    _, ax = plt.subplots()
    out = plot_estimates([Estimate("a", 0.1)], truth=0.0, xlabel="Efecto en mora", ax=ax)
    assert out is ax
    assert ax.get_xlabel() == "Efecto en mora"
    plt.close("all")


def test_other_plots_smoke():
    ax = draw_dag([("x", "y"), ("u", "y")], unobserved={"u"}, highlight={"x": "red"})
    assert ax is not None
    plot_overlap(np.array([0.2, 0.8]), np.array([0, 1]))
    ax = love_plot(pd.Series({"a": 0.3}), pd.Series({"a": 0.02}))
    assert 0.1 in [line.get_xdata()[0] for line in ax.get_lines()]
    plt.close("all")
