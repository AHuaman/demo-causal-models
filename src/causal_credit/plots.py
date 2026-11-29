"""Plots shared by the notebooks. Labels are in Spanish; nothing calls `plt.show()`."""

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
from matplotlib.axes import Axes

from causal_credit.estimators import Estimate

DEFAULT_NODE_COLOR = "#dbe4ee"


def _get_ax(ax: Axes | None, figsize: tuple[float, float] = (6.4, 4.0)) -> Axes:
    if ax is None:
        _, ax = plt.subplots(figsize=figsize)
    return ax


def draw_dag(
    edges: list[tuple[str, str]],
    pos: dict[str, tuple[float, float]] | None = None,
    highlight: dict[str, str] | None = None,
    unobserved: set[str] | None = None,
    ax: Axes | None = None,
) -> Axes:
    """Draw a DAG; unobserved nodes get a dashed outline, highlighted nodes a custom color."""
    ax = _get_ax(ax, (6.4, 4.5))
    highlight = highlight or {}
    unobserved = unobserved or set()
    g = nx.DiGraph(edges)
    g.add_nodes_from(unobserved)
    if pos is None:
        pos = nx.spring_layout(g, seed=0)
    nodes = list(g.nodes)
    colors = [highlight.get(n, DEFAULT_NODE_COLOR) for n in nodes]
    for observed in (True, False):
        group = [n for n in nodes if (n not in unobserved) == observed]
        if not group:
            continue
        coll = nx.draw_networkx_nodes(
            g,
            pos,
            nodelist=group,
            node_color=[colors[nodes.index(n)] for n in group],
            node_size=1800,
            edgecolors="black",
            linewidths=1.5,
            ax=ax,
        )
        if not observed:
            coll.set_linestyle("--")
    nx.draw_networkx_edges(g, pos, arrows=True, arrowsize=18, node_size=1800, width=1.3, ax=ax)
    nx.draw_networkx_labels(
        g,
        pos,
        labels={n: f"{n}\n(no observado)" if n in unobserved else n for n in nodes},
        font_size=9,
        ax=ax,
    )
    ax.margins(0.15)
    ax.set_axis_off()
    return ax


def plot_overlap(e: np.ndarray, t: np.ndarray, ax: Axes | None = None) -> Axes:
    """Histogram of the propensity score by treatment arm."""
    ax = _get_ax(ax)
    e, t = np.asarray(e), np.asarray(t)
    bins = np.linspace(0, 1, 26)
    ax.hist(e[t == 0], bins=bins, alpha=0.6, label="Control", color="#4c78a8")
    ax.hist(e[t == 1], bins=bins, alpha=0.6, label="Tratados", color="#e45756")
    ax.set_xlabel("Propensity score (probabilidad de tratamiento)")
    ax.set_ylabel("Número de clientes")
    ax.set_title("Traslape (overlap) entre tratados y control")
    ax.legend()
    return ax


def love_plot(smd_before: pd.Series, smd_after: pd.Series, ax: Axes | None = None) -> Axes:
    """Absolute standardized mean differences before and after adjustment."""
    ax = _get_ax(ax, (6.4, max(3.0, 0.4 * len(smd_before) + 1.5)))
    names = list(smd_before.index)
    y = np.arange(len(names))
    ax.scatter(smd_before.abs().loc[names], y, label="Antes", color="#e45756", zorder=3)
    ax.scatter(smd_after.abs().reindex(names), y, label="Después", color="#4c78a8", zorder=3)
    ax.axvline(0.1, color="gray", linestyle="--", label="Umbral 0.1")
    ax.set_yticks(y, names)
    ax.set_xlabel("Diferencia media estandarizada (valor absoluto)")
    ax.set_title("Balance de covariables")
    ax.legend()
    return ax


def plot_estimates(
    estimates: list[Estimate],
    truth: float,
    truth_label: str = "Efecto verdadero",
    xlabel: str = "Efecto sobre la probabilidad de default",
    ax: Axes | None = None,
) -> Axes:
    """Forest plot: one row per estimate, with a vertical line at the true effect."""
    ax = _get_ax(ax, (7.0, max(3.0, 0.55 * len(estimates) + 1.5)))
    y = np.arange(len(estimates))[::-1]
    for yi, est in zip(y, estimates, strict=True):
        if est.ci_low is not None and est.ci_high is not None:
            ax.errorbar(
                est.value,
                yi,
                xerr=[[est.value - est.ci_low], [est.ci_high - est.value]],
                fmt="o",
                color="#4c78a8",
                capsize=4,
            )
        else:
            ax.plot(est.value, yi, "o", color="#4c78a8")
    ax.axvline(truth, color="#e45756", linestyle="--", label=truth_label)
    ax.set_yticks(y, [e.label for e in estimates])
    ax.set_xlabel(xlabel)
    ax.set_title("Estimaciones frente al efecto verdadero")
    ax.legend(loc="best")
    return ax
