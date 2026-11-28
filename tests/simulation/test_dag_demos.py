from causal_credit.simulation import simulate_chain, simulate_collider, simulate_fork


def test_demo_truths():
    assert simulate_fork().params["true_effect_x_on_y"] == 0.5
    assert simulate_chain().params["true_effect_x_on_y"] == 0.5
    assert simulate_collider().params["true_effect_x_on_y"] == 0.0


def test_collider_conditioning_creates_association():
    o = simulate_collider().observed
    import statsmodels.formula.api as smf

    assert abs(smf.ols("y ~ x", o).fit().params["x"]) < 0.05
    assert abs(smf.ols("y ~ x + z", o).fit().params["x"]) > 0.2
