import pytest


@pytest.mark.slow
def test_shap_points_the_wrong_way(run_notebook):
    m = run_notebook("01_shap_no_es_causal")
    assert m["auc_holdout"] > 0.70
    assert m["shap_mean_limit_increase_treated"] < 0
    assert m["true_ate"] > 0
