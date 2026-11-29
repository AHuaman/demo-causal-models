import pytest


@pytest.mark.slow
def test_rd_covers_local_truth_and_density_test_catches_manipulation(run_notebook):
    m = run_notebook("07_regresion_discontinua")
    assert m["rd_ci_low"] <= m["true_effect_at_cutoff"] <= m["rd_ci_high"]
    assert m["density_p_clean"] > 0.05 and m["density_p_manipulated"] < 0.01
