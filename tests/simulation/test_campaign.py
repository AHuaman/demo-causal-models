import numpy as np
import pandas as pd
import pytest
import statsmodels.formula.api as smf

from causal_credit.simulation import COVARIATES, simulate_limit_campaign


@pytest.fixture(scope="module")
def camp():
    return simulate_limit_campaign()


def test_deterministic():
    a, b = simulate_limit_campaign(n=2_000, seed=5), simulate_limit_campaign(n=2_000, seed=5)
    pd.testing.assert_frame_equal(a.observed, b.observed)
    pd.testing.assert_frame_equal(a.truth, b.truth)


def test_observed_outcome_matches_potential_outcomes(camp):
    t = camp.observed["limit_increase"].to_numpy()
    y = np.where(t == 1, camp.truth["y1"], camp.truth["y0"])
    assert (camp.observed["default_12m"].to_numpy() == y).all()


def test_truth_never_leaks_into_observed(camp):
    assert not {"job_stability", "propensity", "p0", "p1", "y0", "y1"} & set(camp.observed.columns)


@pytest.mark.parametrize("seed", [2026, 1, 7])
def test_design_targets_hold_across_seeds(seed):
    r = simulate_limit_campaign(seed=seed)
    obs, p = r.observed, r.params
    naive = (
        obs.loc[obs.limit_increase == 1, "default_12m"].mean()
        - obs.loc[obs.limit_increase == 0, "default_12m"].mean()
    )
    assert 0.01 <= p["true_ate"] <= 0.03
    assert naive <= -0.02
    assert p["true_nde"] < 0 < p["true_nie"]
    assert 0.25 <= obs.limit_increase.mean() <= 0.40
    assert 0.08 <= obs.default_12m.mean() <= 0.15
    e = r.truth["propensity"]
    assert ((e > 0.02) & (e < 0.98)).mean() >= 0.95


def test_conditioning_on_mediator_flips_sign(camp):
    df = camp.observed.assign(log_bal=np.log(camp.observed.balance_6m_pen))
    num = [c for c in COVARIATES if c not in ("region", "channel", "product")]
    f = (
        "default_12m ~ limit_increase + log_bal + "
        + " + ".join(num)
        + " + C(region) + C(channel) + C(product)"
    )
    assert smf.logit(f, df).fit(disp=0).params["limit_increase"] < 0


def test_randomized_variant(camp):
    r = simulate_limit_campaign(randomized=True)
    assert r.truth["propensity"].eq(0.30).all()
    assert abs(r.params["true_ate"] - camp.params["true_ate"]) < 0.005
