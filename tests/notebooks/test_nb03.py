import pytest

from causal_credit.simulation import COVARIATES


@pytest.mark.slow
def test_bad_controls_move_away_from_the_truth(run_notebook):
    m = run_notebook("03_dags_y_controles")
    t = m["true_ate"]
    assert m["collider_bias_with_z"] > 0.2 and m["collider_bias_without_z"] < 0.05
    assert set(m["backdoor_set"].split(",")) == set(COVARIATES)
    assert "balance_6m_pen" not in m["backdoor_set"]
    assert abs(m["est_with_mediator"] - t) > 0.01
    assert abs(m["est_active_only"] - t) > 0.005
    assert abs(m["est_backdoor"] - t) < min(
        abs(m["est_with_mediator"] - t), abs(m["est_active_only"] - t)
    )
