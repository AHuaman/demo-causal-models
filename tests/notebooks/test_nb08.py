import pytest


@pytest.mark.slow
def test_twfe_misses_and_callaway_santanna_recovers_the_att(run_notebook):
    m = run_notebook("08_diferencias_en_diferencias")
    t = m["true_overall_att"]
    assert abs(m["twfe"] - t) > 0.25 * abs(t)
    assert abs(m["cs_simple_att"] - t) < 0.10 * abs(t)
    assert m["max_abs_pre_period_coef"] < 0.25 * abs(t)
