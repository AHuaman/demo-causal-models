import pytest


@pytest.mark.slow
def test_randomization_recovers_the_truth(run_notebook):
    m = run_notebook("02_prediccion_o_causalidad")
    assert m["rct_ci_low"] <= m["true_ate_rct"] <= m["rct_ci_high"]
    assert m["obs_naive"] < 0 < m["true_ate"]
    assert abs(m["true_att"] - m["true_ate"]) > 0.001
