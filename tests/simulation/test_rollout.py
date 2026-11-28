import pyfixest as pf
import pytest

from causal_credit.simulation import simulate_digital_rollout

# pyfixest still passes inplace=True to pandas 3.1 (upstream deprecation, not ours).
pytestmark = pytest.mark.filterwarnings("ignore:The inplace keyword")


def test_panel_shape_and_cohorts():
    o = simulate_digital_rollout().observed
    assert len(o) == 120 * 36
    assert set(o.first_treated.unique()) == {0, 13, 19, 25}
    assert (o.loc[o.first_treated == 0, "treated"] == 0).all()


def test_effects_grow_and_differ_by_wave():
    r = simulate_digital_rollout()
    df = r.observed.merge(r.truth, on=["agency_id", "month"])
    lima = df[(df.first_treated == 13) & (df.treated == 1)].groupby("month").true_effect.mean()
    assert lima.iloc[11] < lima.iloc[0] < 0
    assert r.params["true_overall_att"] < 0


@pytest.mark.parametrize("seed", [2028, 2029, 2030])
def test_twfe_misses_the_overall_att(seed):
    r = simulate_digital_rollout(seed=seed)
    truth = r.params["true_overall_att"]
    twfe = pf.feols("arrears_rate ~ treated | agency_id + month", r.observed).coef()["treated"]
    assert abs(twfe - truth) > 0.25 * abs(truth)
