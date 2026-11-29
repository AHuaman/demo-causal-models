import pytest


@pytest.mark.slow
def test_refuters_pass_and_hidden_confounder_does_not_flip_sign(run_notebook):
    m = run_notebook("06_refutacion_y_sensibilidad")
    assert abs(m["placebo_effect"]) < 0.005
    assert abs(m["random_common_cause_effect"] - m["dowhy_estimate"]) < 0.003
    assert m["robustness_value"] > 0
    assert m["lower_bound_at_true_confounder"] > 0
    assert m["oracle_estimate"] > m["observed_estimate"]
    assert abs(m["oracle_estimate"] - m["true_ate"]) < abs(m["observed_estimate"] - m["true_ate"])
