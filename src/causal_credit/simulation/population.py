"""Shared client population of the fictional lender (amounts in soles, PEN)."""

import numpy as np
import pandas as pd

REGIONS = ["Lima", "Norte", "Sur", "Centro", "Oriente"]
REGION_PROBS = [0.45, 0.20, 0.15, 0.12, 0.08]
PRODUCTS = ["consumo", "pyme", "vehicular"]
PRODUCT_PROBS = [0.60, 0.25, 0.15]

# Fixed reference values used to standardize covariates inside the generative equations.
# They are constants (not sample statistics) so every dataset uses the same equations.
SCORE_MEAN, SCORE_SD = 620.0, 60.0
LOG_INCOME_MEAN, LOG_INCOME_SD = np.log(2_500.0), 0.5


def expit(x: np.ndarray) -> np.ndarray:
    return 1.0 / (1.0 + np.exp(-x))


def z_score(score: np.ndarray) -> np.ndarray:
    return (score - SCORE_MEAN) / SCORE_SD


def z_log_income(income: np.ndarray) -> np.ndarray:
    return (np.log(income) - LOG_INCOME_MEAN) / LOG_INCOME_SD


def draw_population(rng: np.random.Generator, n: int) -> pd.DataFrame:
    """Draw `n` clients from `rng`. Streams are drawn in a fixed order."""
    score = np.clip(rng.normal(SCORE_MEAN, SCORE_SD, n), 300, 900).round(0)
    zs = z_score(score)

    # Hidden: how stable the client's job is. Never part of the observed data.
    job_stability = rng.normal(0.0, 1.0, n)

    # Better scores come with somewhat higher incomes (median about S/ 2,500 a month).
    income = np.exp(LOG_INCOME_MEAN + 0.20 * zs + rng.normal(0.0, 0.45, n)).round(2)

    age = np.clip(rng.normal(40.0, 11.0, n).round(), 21, 75).astype(int)
    months = rng.gamma(2.0, 20.0, n).round().astype(int)
    months_as_client = np.clip(months, 3, (age - 18) * 12)

    # Riskier clients use a larger share of their current limit.
    utilization = np.clip(expit(-0.2 - 0.5 * zs + rng.normal(0.0, 0.8, n)), 0.01, 0.99).round(3)
    limit_pre = income * np.exp(rng.normal(np.log(2.0), 0.3, n))
    balance_pre = (utilization * limit_pre).round(2)

    num_active_lenders = 1 + rng.poisson(np.exp(0.8 * (utilization - 0.45) - 0.1 * zs), n)

    # Most clients never pay late; among those who did, the worst delay is skewed.
    paid_late = rng.uniform(size=n) < expit(-1.6 - 0.9 * zs + 1.0 * (utilization - 0.45))
    worst_delay = np.minimum(rng.geometric(1 / 15, n), 120)
    max_days_past_due = np.where(paid_late, worst_delay, 0)

    region = rng.choice(REGIONS, size=n, p=REGION_PROBS)
    # Younger clients are more likely to come through the digital channel.
    digital = rng.uniform(size=n) < expit(0.3 - 0.06 * (age - 40))
    channel = np.where(digital, "digital", "agencia")
    product = rng.choice(PRODUCTS, size=n, p=PRODUCT_PROBS)

    return pd.DataFrame(
        {
            "client_id": np.arange(1, n + 1),
            "bureau_score": score,
            "monthly_income_pen": income,
            "age": age,
            "months_as_client": months_as_client,
            "utilization_pre": utilization,
            "balance_pre_pen": balance_pre,
            "num_active_lenders": num_active_lenders,
            "max_days_past_due_12m": max_days_past_due,
            "region": region,
            "channel": channel,
            "product": product,
            "job_stability": job_stability,
        }
    )


def simulate_population(n: int, seed: int) -> pd.DataFrame:
    """Shared population, including the hidden `job_stability` column."""
    return draw_population(np.random.default_rng(seed), n)
