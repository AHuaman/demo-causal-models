import numpy as np
import pytest

from causal_credit.estimators import (
    REGULARIZED_LGBM_PARAMS,
    aipw_ate,
    difference_in_means,
    effective_sample_size,
    fit_nuisances,
    ipw_ate,
    standardized_mean_differences,
)
from causal_credit.simulation import COVARIATES, simulate_limit_campaign


@pytest.fixture(scope="module")
def camp():
    return simulate_limit_campaign()


@pytest.fixture(scope="module")
def rct():
    return simulate_limit_campaign(randomized=True)


def _yt(r):
    return r.observed.default_12m.to_numpy(), r.observed.limit_increase.to_numpy()


def test_difference_in_means_covers_truth_in_rct(rct):
    est = difference_in_means(rct.observed, "limit_increase", "default_12m")
    assert est.ci_low <= rct.params["true_ate"] <= est.ci_high


def test_ipw_and_aipw_recover_truth_in_rct(rct):
    y, t = _yt(rct)
    n = fit_nuisances(rct.observed, "limit_increase", "default_12m", COVARIATES)
    assert abs(ipw_ate(y, t, n.e) - rct.params["true_ate"]) < 0.01
    assert abs(aipw_ate(y, t, n.e, n.mu0, n.mu1) - rct.params["true_ate"]) < 0.01


def test_aipw_much_closer_than_naive_with_downward_gap(camp):
    y, t = _yt(camp)
    n = fit_nuisances(camp.observed, "limit_increase", "default_12m", COVARIATES)
    naive = difference_in_means(camp.observed, "limit_increase", "default_12m").value
    aipw = aipw_ate(y, t, n.e, n.mu0, n.mu1)
    truth = camp.params["true_ate"]
    assert abs(aipw - truth) < 0.3 * abs(naive - truth)
    assert -0.012 <= aipw - truth <= -0.001  # job_stability is omitted: biased downward


def test_cross_fitting_reduces_error(camp):
    y, t = _yt(camp)
    kw = dict(learner="lightgbm", seed=0)
    args = (camp.observed, "limit_increase", "default_12m", COVARIATES)
    nocf = fit_nuisances(*args, cross_fit=False, **kw)
    cf = fit_nuisances(*args, cross_fit=True, **kw)
    truth = camp.params["true_ate"]
    a_nocf = aipw_ate(y, t, nocf.e, nocf.mu0, nocf.mu1)
    a_cf = aipw_ate(y, t, cf.e, cf.mu0, cf.mu1)
    assert abs(a_nocf - truth) > abs(a_cf - truth)
    assert abs(a_nocf - a_cf) > 0.005


def test_regularized_cross_fit_lands_near_truth(camp):
    y, t = _yt(camp)
    n = fit_nuisances(
        camp.observed,
        "limit_increase",
        "default_12m",
        COVARIATES,
        learner="lightgbm",
        cross_fit=True,
        lgbm_params=REGULARIZED_LGBM_PARAMS,
        seed=0,
    )
    assert abs(aipw_ate(y, t, n.e, n.mu0, n.mu1) - camp.params["true_ate"]) < 0.012


def test_aipw_finite_with_extreme_propensities():
    y = np.array([0, 1, 0, 1])
    t = np.array([0, 1, 1, 0])
    e = np.clip(np.array([0.0, 1.0, 0.5, 0.5]), 0.01, 0.99)
    assert np.isfinite(aipw_ate(y, t, e, np.full(4, 0.3), np.full(4, 0.4)))


def test_weighting_balances_covariates(camp):
    n = fit_nuisances(camp.observed, "limit_increase", "default_12m", COVARIATES)
    t = camp.observed.limit_increase.to_numpy()
    w = np.where(t == 1, 1 / n.e, 1 / (1 - n.e))
    smd = standardized_mean_differences
    before = smd(camp.observed, "limit_increase", COVARIATES).abs().max()
    after = smd(camp.observed, "limit_increase", COVARIATES, w).abs().max()
    assert before > 0.1 > after
    assert 0 < effective_sample_size(w) < len(w)


def test_fit_nuisances_rejects_unknown_learner(camp):
    with pytest.raises(ValueError, match="learner"):
        fit_nuisances(camp.observed, "limit_increase", "default_12m", COVARIATES, learner="lgbm")
