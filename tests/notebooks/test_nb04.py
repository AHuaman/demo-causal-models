import pytest


@pytest.mark.slow
def test_weighting_estimators_beat_naive(run_notebook):
    m = run_notebook("04_ajuste_ipw_aipw")
    t = m["true_ate"]
    assert abs(m["aipw"] - t) < 0.3 * abs(m["naive"] - t)
    assert abs(m["ipw"] - t) < 0.5 * abs(m["naive"] - t)
    assert m["max_abs_smd_after"] < 0.1 < m["max_abs_smd_before"]
    assert abs(m["aipw_bad_outcome_model"] - m["aipw"]) < 0.01
    assert m["aipw"] < t
