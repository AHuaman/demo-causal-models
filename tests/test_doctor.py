from causal_credit.doctor import main, run_checks


def test_all_checks_pass_in_dev_env():
    checks = run_checks()
    names = {c.name for c in checks}
    assert {
        "python",
        "dowhy",
        "doubleml",
        "rdrobust",
        "rddensity",
        "pyfixest",
        "moderndid",
        "lightgbm",
        "xgboost",
        "shap",
    } <= names
    assert all(c.ok for c in checks), [c for c in checks if not c.ok]


def test_main_returns_zero(capsys):
    assert main() == 0
    assert "✓" in capsys.readouterr().out
