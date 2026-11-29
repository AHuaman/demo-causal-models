"""Hand-written causal estimators: IPW, AIPW, cross-fitted nuisances and balance checks."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal

import numpy as np
import pandas as pd
from lightgbm import LGBMClassifier
from sklearn.base import ClassifierMixin
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from causal_credit.simulation import CATEGORICAL

Z95 = 1.96


@dataclass(frozen=True)
class Estimate:
    """A point estimate with an optional 95% confidence interval."""

    label: str
    value: float
    ci_low: float | None = None
    ci_high: float | None = None


@dataclass(frozen=True)
class Nuisances:
    """Propensity `e` and outcome predictions `mu0`, `mu1` for every row."""

    e: np.ndarray
    mu0: np.ndarray
    mu1: np.ndarray


def design_matrix(df: pd.DataFrame, covariates: list[str]) -> pd.DataFrame:
    """One-hot encode the categorical covariates (drop first) and return floats."""
    cats = [c for c in covariates if c in CATEGORICAL]
    return pd.get_dummies(df[covariates], columns=cats, drop_first=True).astype(float)


def difference_in_means(df: pd.DataFrame, treatment: str, outcome: str) -> Estimate:
    """Naive treated-minus-control mean with an unpooled normal 95% CI."""
    y1 = df.loc[df[treatment] == 1, outcome]
    y0 = df.loc[df[treatment] == 0, outcome]
    diff = y1.mean() - y0.mean()
    se = np.sqrt(y1.var(ddof=1) / len(y1) + y0.var(ddof=1) / len(y0))
    return Estimate("Naive", float(diff), float(diff - Z95 * se), float(diff + Z95 * se))


FLEXIBLE_LGBM_PARAMS = {
    "num_leaves": 63,
    "min_child_samples": 5,
    "n_estimators": 300,
    "verbose": -1,
    "n_jobs": 1,
}
# Weakly flexible trees: shallow, large leaves and a small learning rate, so cross-fitting
# lands near the truth instead of chasing noise.
REGULARIZED_LGBM_PARAMS = {
    "num_leaves": 8,
    "min_child_samples": 200,
    "n_estimators": 200,
    "learning_rate": 0.03,
}


def _make_learner(learner: str, seed: int, lgbm_params: dict | None = None) -> ClassifierMixin:
    """Build a fresh classifier: standardized logistic or LightGBM (flexible by default)."""
    if learner == "logistic":
        return make_pipeline(StandardScaler(), LogisticRegression(C=1e4, max_iter=1000))
    if learner != "lightgbm":
        raise ValueError(f"learner must be 'logistic' or 'lightgbm', got {learner!r}")
    return LGBMClassifier(random_state=seed, **{**FLEXIBLE_LGBM_PARAMS, **(lgbm_params or {})})


def _fit_predict(x, t, y, train, test, learner: str, seed: int, lgbm_params) -> list[np.ndarray]:
    """Fit e, mu0, mu1 on the `train` rows and predict them for the `test` rows."""
    x_train, x_test, t_train, y_train = x.iloc[train], x.iloc[test], t[train], y[train]
    out = [
        _make_learner(learner, seed, lgbm_params).fit(x_train, t_train).predict_proba(x_test)[:, 1]
    ]
    for arm in (0, 1):
        m = _make_learner(learner, seed, lgbm_params).fit(
            x_train[t_train == arm], y_train[t_train == arm]
        )
        out.append(m.predict_proba(x_test)[:, 1])
    return out


def fit_nuisances(
    df: pd.DataFrame,
    treatment: str,
    outcome: str,
    covariates: list[str],
    learner: Literal["logistic", "lightgbm"] = "logistic",
    cross_fit: bool = False,
    n_folds: int = 5,
    seed: int = 0,
    clip: float = 0.01,
    lgbm_params: dict | None = None,
) -> Nuisances:
    """Fit propensity and per-arm outcome models, optionally cross-fitted."""
    x = design_matrix(df, covariates)
    t, y = df[treatment].to_numpy(), df[outcome].to_numpy()
    e, mu0, mu1 = (np.zeros(len(df)) for _ in range(3))
    if cross_fit:
        folds = StratifiedKFold(n_folds, shuffle=True, random_state=seed).split(x, t)
    else:
        folds = [(np.arange(len(df)),) * 2]
    for train, test in folds:
        e[test], mu0[test], mu1[test] = _fit_predict(
            x, t, y, train, test, learner, seed, lgbm_params
        )
    return Nuisances(np.clip(e, clip, 1 - clip), mu0, mu1)


def regression_adjustment(nuis: Nuisances) -> float:
    """Average of the predicted difference mu1 - mu0 (the g-formula)."""
    return float(np.mean(nuis.mu1 - nuis.mu0))


def ipw_ate(y: np.ndarray, t: np.ndarray, e: np.ndarray) -> float:
    """Inverse probability weighting with normalized (Hajek) weights."""
    w1, w0 = t / e, (1 - t) / (1 - e)
    return float(np.sum(w1 * y) / np.sum(w1) - np.sum(w0 * y) / np.sum(w0))


def aipw_scores(y, t, e, mu0, mu1) -> np.ndarray:
    """Per-row doubly robust score whose mean is the ATE."""
    return mu1 - mu0 + t * (y - mu1) / e - (1 - t) * (y - mu0) / (1 - e)


def aipw_ate(y, t, e, mu0, mu1) -> float:
    """Augmented IPW estimate of the ATE."""
    return float(np.mean(aipw_scores(y, t, e, mu0, mu1)))


def aipw_estimate(y, t, nuis: Nuisances, label: str) -> Estimate:
    """AIPW estimate with a 95% CI from the standard error of the scores."""
    s = aipw_scores(y, t, nuis.e, nuis.mu0, nuis.mu1)
    se = s.std(ddof=1) / np.sqrt(len(s))
    return Estimate(label, float(s.mean()), float(s.mean() - Z95 * se), float(s.mean() + Z95 * se))


def bootstrap_ci(
    stat: Callable[[pd.DataFrame], float], df: pd.DataFrame, n_boot: int = 200, seed: int = 0
) -> tuple[float, float]:
    """Percentile 95% CI of `stat` over resamples of the rows."""
    rng = np.random.default_rng(seed)
    draws = [stat(df.iloc[rng.integers(0, len(df), len(df))]) for _ in range(n_boot)]
    low, high = np.percentile(draws, [2.5, 97.5])
    return float(low), float(high)


def standardized_mean_differences(
    df: pd.DataFrame, treatment: str, covariates: list[str], weights: np.ndarray | None = None
) -> pd.Series:
    """Weighted standardized mean difference (treated minus control) per design column."""
    x = design_matrix(df, covariates)
    t = df[treatment].to_numpy()
    w = np.ones(len(df)) if weights is None else np.asarray(weights, dtype=float)
    stats = {}
    for arm in (0, 1):
        wa, xa = w[t == arm], x[t == arm]
        mean = xa.mul(wa, axis=0).sum() / wa.sum()
        var = (xa - mean).pow(2).mul(wa, axis=0).sum() / wa.sum()
        stats[arm] = (mean, var)
    pooled_sd = np.sqrt((stats[0][1] + stats[1][1]) / 2)
    return (stats[1][0] - stats[0][0]) / pooled_sd


def effective_sample_size(weights: np.ndarray) -> float:
    """Kish effective sample size: sum(w)**2 / sum(w**2)."""
    return float(np.sum(weights) ** 2 / np.sum(np.square(weights)))
