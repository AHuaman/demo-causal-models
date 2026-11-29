import pytest


@pytest.mark.slow
def test_cross_fitting_and_doubleml_agree(run_notebook):
    m = run_notebook("05_double_ml")
    t = m["true_ate"]
    assert abs(m["dml_no_crossfit"] - t) > abs(m["dml_crossfit"] - t)
    assert abs(m["dml_crossfit"] - m["doubleml_irm"]) < 0.005
    assert m["doubleml_ci_low"] < m["doubleml_irm"] < m["doubleml_ci_high"]
