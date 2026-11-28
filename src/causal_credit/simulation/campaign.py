"""Dataset A: a credit-limit increase campaign with known potential outcomes.

The story: the bank offers a limit increase mostly to clients it already considers safe,
so a naive comparison makes the increase look protective. In truth the increase raises
default slightly: it gives a liquidity buffer (a protective direct effect), but clients
also run up a larger revolving balance, and that indirect effect is larger and harmful.
A hidden confounder, `job_stability`, makes clients both more likely to be offered the
increase and less likely to default, so adjusting for the observed covariates still
leaves a small downward bias.
"""

import numpy as np
import pandas as pd

from causal_credit.simulation._types import SimulationResult
from causal_credit.simulation.population import draw_population, expit, z_log_income, z_score

COVARIATES = [
    "bureau_score",
    "monthly_income_pen",
    "age",
    "months_as_client",
    "utilization_pre",
    "balance_pre_pen",
    "num_active_lenders",
    "max_days_past_due_12m",
    "region",
    "channel",
    "product",
]
CATEGORICAL = ["region", "channel", "product"]

TREATMENT, MEDIATOR, OUTCOME, ACTIVE = (
    "limit_increase",
    "balance_6m_pen",
    "default_12m",
    "account_active_12m",
)

# The DAG an analyst can draw: every covariate drives both who gets the increase and who
# defaults (`balance_pre_pen` reaches default through the 6-month balance). Edges among the
# covariates themselves are left out because they do not change identification.
ANALYST_DAG_EDGES = (
    [(c, TREATMENT) for c in COVARIATES]
    + [(c, OUTCOME) for c in COVARIATES if c != "balance_pre_pen"]
    + [
        ("balance_pre_pen", MEDIATOR),
        (TREATMENT, MEDIATOR),
        (MEDIATOR, OUTCOME),
        (TREATMENT, OUTCOME),
        (TREATMENT, ACTIVE),
        (OUTCOME, ACTIVE),
    ]
)
# The DAG the simulator actually uses: the analyst's plus the hidden confounder.
TRUE_DAG_EDGES = ANALYST_DAG_EDGES + [("job_stability", TREATMENT), ("job_stability", OUTCOME)]

RANDOMIZED_PROPENSITY = 0.30

# --- Who gets the offer (logit of the propensity) -------------------------------------
A_INTERCEPT = -0.70
A_SCORE = 0.80  # per SD of bureau score: the bank targets good scores
A_INCOME = 0.35  # per SD of log income
A_UTILIZATION = 1.20  # per unit of utilization (0 to 1): maxed-out clients are skipped
A_JOB = 0.35  # hidden job stability: account managers notice it
A_TENURE = 0.06  # per year as client
A_AGE = 0.005  # per year of age above 40
A_BALANCE = 0.05  # per S/ 1,000 of current balance: a large user of the card is a target
A_LENDERS = -0.15  # per active lender beyond one
A_DPD = -0.03  # per day of worst delay in the last 12 months
A_REGION = {"Lima": 0.15, "Norte": 0.0, "Sur": 0.0, "Centro": -0.05, "Oriente": -0.15}
A_DIGITAL = 0.20
A_PRODUCT = {"consumo": 0.0, "pyme": -0.20, "vehicular": 0.10}

# --- Revolving balance six months after the campaign -----------------------------------
C_LIMIT = 0.30  # log-growth of the balance caused by the increase
C_NOISE_SD = 0.30  # spread of balance growth, shared between both potential balances

# Reference values to standardize log(balance / income).
LOG_DEBT_RATIO_MEAN, LOG_DEBT_RATIO_SD = -0.20, 0.67

# --- Probability of default within 12 months (logit) ----------------------------------
D_INTERCEPT = -3.15
D_SCORE = 0.75  # per SD of bureau score (protective)
D_INCOME = 0.25  # per SD of log income (protective)
D_DEBT_RATIO = 0.80  # per SD of log(balance_6m / income): the harmful mediator path
D_LIMIT = 0.12  # direct effect of the increase: a liquidity buffer (protective)
D_JOB = 0.25  # hidden job stability (protective)
D_TENURE = -0.03  # per year as client
D_AGE = -0.010  # per year of age above 40
D_UTILIZATION = 0.40  # per unit of pre-campaign utilization
D_LENDERS = 0.10  # per active lender beyond one
D_DPD = 0.015  # per day of worst delay in the last 12 months
D_REGION = {"Lima": 0.0, "Norte": 0.05, "Sur": 0.0, "Centro": 0.05, "Oriente": 0.20}
D_DIGITAL = 0.10
D_PRODUCT = {"consumo": 0.0, "pyme": 0.20, "vehicular": -0.15}


def _propensity(pop: pd.DataFrame) -> np.ndarray:
    logit = (
        A_INTERCEPT
        + A_SCORE * z_score(pop["bureau_score"].to_numpy())
        + A_INCOME * z_log_income(pop["monthly_income_pen"].to_numpy())
        - A_UTILIZATION * pop["utilization_pre"].to_numpy()
        + A_JOB * pop["job_stability"].to_numpy()
        + A_TENURE * pop["months_as_client"].to_numpy() / 12
        + A_AGE * (pop["age"].to_numpy() - 40)
        + A_BALANCE * pop["balance_pre_pen"].to_numpy() / 1_000
        + A_LENDERS * (pop["num_active_lenders"].to_numpy() - 1)
        + A_DPD * pop["max_days_past_due_12m"].to_numpy()
        + pop["region"].map(A_REGION).to_numpy(dtype=float)
        + A_DIGITAL * (pop["channel"].to_numpy() == "digital")
        + pop["product"].map(A_PRODUCT).to_numpy(dtype=float)
    )
    return expit(logit)


def default_probability(
    pop: pd.DataFrame, treated: np.ndarray, balance_6m: np.ndarray
) -> np.ndarray:
    """P(default within 12 months) given the clients, the treatment and the 6-month balance."""
    income = pop["monthly_income_pen"].to_numpy()
    z_debt_ratio = (np.log(balance_6m / income) - LOG_DEBT_RATIO_MEAN) / LOG_DEBT_RATIO_SD
    logit = (
        D_INTERCEPT
        - D_SCORE * z_score(pop["bureau_score"].to_numpy())
        - D_INCOME * z_log_income(income)
        + D_DEBT_RATIO * z_debt_ratio
        - D_LIMIT * np.asarray(treated, dtype=float)
        - D_JOB * pop["job_stability"].to_numpy()
        + D_TENURE * pop["months_as_client"].to_numpy() / 12
        + D_AGE * (pop["age"].to_numpy() - 40)
        + D_UTILIZATION * pop["utilization_pre"].to_numpy()
        + D_LENDERS * (pop["num_active_lenders"].to_numpy() - 1)
        + D_DPD * pop["max_days_past_due_12m"].to_numpy()
        + pop["region"].map(D_REGION).to_numpy(dtype=float)
        + D_DIGITAL * (pop["channel"].to_numpy() == "digital")
        + pop["product"].map(D_PRODUCT).to_numpy(dtype=float)
    )
    return expit(logit)


def simulate_limit_campaign(
    n: int = 30_000, seed: int = 2026, randomized: bool = False
) -> SimulationResult:
    """Simulate the limit-increase campaign. `randomized=True` offers it at random (30%)."""
    rng = np.random.default_rng(seed)
    pop = draw_population(rng, n)
    # Every random stream is drawn here, in this order, whatever `randomized` is.
    u_treat = rng.uniform(size=n)
    eps_balance = rng.normal(0.0, C_NOISE_SD, n)
    u_default = rng.uniform(size=n)
    u_active = rng.uniform(size=n)

    if randomized:
        propensity = np.full(n, RANDOMIZED_PROPENSITY)
    else:
        propensity = _propensity(pop)
    t = (u_treat < propensity).astype(int)

    # Potential balances: the same growth shock with and without the increase.
    balance_pre = pop["balance_pre_pen"].to_numpy()
    balance_0 = balance_pre * np.exp(eps_balance)
    balance_1 = balance_pre * np.exp(C_LIMIT + eps_balance)

    zeros, ones = np.zeros(n), np.ones(n)
    p0 = default_probability(pop, zeros, balance_0)
    p1 = default_probability(pop, ones, balance_1)
    p1_direct = default_probability(pop, ones, balance_0)  # direct path only: balance_0
    # The same uniform draw decides both potential outcomes, so y0 and y1 are coupled.
    y0 = (u_default < p0).astype(int)
    y1 = (u_default < p1).astype(int)

    default = np.where(t == 1, y1, y0)
    # Defaulted accounts are mostly closed; the increase keeps a few more accounts open.
    active = (u_active > 0.10 + 0.55 * default - 0.07 * t).astype(int)

    observed = pop[["client_id", *COVARIATES]].assign(
        **{
            TREATMENT: t,
            MEDIATOR: np.where(t == 1, balance_1, balance_0).round(2),
            ACTIVE: active,
            OUTCOME: default,
        }
    )
    truth = pd.DataFrame(
        {
            "client_id": pop["client_id"].to_numpy(),
            "job_stability": pop["job_stability"].to_numpy(),
            "propensity": propensity,
            "p0": p0,
            "p1": p1,
            "y0": y0,
            "y1": y1,
            "balance_6m_0": balance_0,
            "balance_6m_1": balance_1,
        }
    )
    true_ate = float(np.mean(p1 - p0))
    true_nde = float(np.mean(p1_direct - p0))
    params = {
        "true_ate": true_ate,
        "true_att": float(np.mean((p1 - p0)[t == 1])),
        "true_nde": true_nde,
        "true_nie": true_ate - true_nde,
    }
    return SimulationResult(observed=observed, truth=truth, params=params)
