from causal_credit.simulation import simulate_automated_rule


def test_sharp_assignment():
    r = simulate_automated_rule(n=5_000)
    o = r.observed
    assert ((o.bureau_score >= 650) == (o.limit_increase == 1)).all()


def test_local_effect_differs_from_ate():
    p = simulate_automated_rule().params
    assert p["true_effect_at_cutoff"] > 0
    assert abs(p["true_effect_at_cutoff"] - p["true_ate"]) >= 0.005


def test_manipulation_creates_bunching():
    clean = simulate_automated_rule(manipulation=False).observed.bureau_score
    manip = simulate_automated_rule(manipulation=True).observed.bureau_score

    def ratio(s):
        return ((s >= 650) & (s < 653)).sum() / ((s >= 647) & (s < 650)).sum()

    assert ratio(manip) > 1.5 * ratio(clean)
