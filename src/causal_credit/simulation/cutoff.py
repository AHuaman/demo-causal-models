"""Dataset B: an automated rule that raises the limit when the bureau score reaches a cutoff.

Same population and outcome mechanism as dataset A, but assignment is a deterministic
function of the recorded score (a sharp regression discontinuity). With `manipulation=True`
some clients just below the cutoff get their recorded score nudged above it, which breaks
the continuity of the score density; their outcomes still come from their true score.
"""

import numpy as np
import pandas as pd

from causal_credit.simulation._types import SimulationResult
from causal_credit.simulation.campaign import (
    C_LIMIT,
    C_NOISE_SD,
    COVARIATES,
    default_probability,
)
from causal_credit.simulation.population import draw_population

MANIPULATION_WINDOW = 8  # clients within this many points below the cutoff can be moved
MANIPULATION_SHARE = 0.5  # share of those clients that get moved
MANIPULATION_SPAN = 3  # moved scores land in [cutoff, cutoff + 3)
LOCAL_BANDWIDTH = 2  # points around the cutoff used for the local true effect


def simulate_automated_rule(
    n: int = 40_000, seed: int = 2027, cutoff: float = 650.0, manipulation: bool = False
) -> SimulationResult:
    """Simulate the automated rule `limit_increase = 1[bureau_score >= cutoff]`."""
    rng = np.random.default_rng(seed)
    pop = draw_population(rng, n)
    # Every random stream is drawn here, in this order, whatever `manipulation` is.
    u_move = rng.uniform(size=n)
    moved_offset = rng.integers(0, MANIPULATION_SPAN, size=n)
    eps_balance = rng.normal(0.0, C_NOISE_SD, n)
    u_default = rng.uniform(size=n)
    u_active = rng.uniform(size=n)

    true_score = pop["bureau_score"].to_numpy()
    recorded = true_score.copy()
    if manipulation:
        near = (true_score >= cutoff - MANIPULATION_WINDOW) & (true_score < cutoff)
        moved = near & (u_move < MANIPULATION_SHARE)
        recorded[moved] = np.ceil(cutoff) + moved_offset[moved]

    t = (recorded >= cutoff).astype(int)

    # Outcomes depend on the true score, so `pop` (true scores) feeds the mechanism.
    balance_pre = pop["balance_pre_pen"].to_numpy()
    balance_0 = balance_pre * np.exp(eps_balance)
    balance_1 = balance_pre * np.exp(C_LIMIT + eps_balance)
    p0 = default_probability(pop, np.zeros(n), balance_0)
    p1 = default_probability(pop, np.ones(n), balance_1)
    default = np.where(t == 1, u_default < p1, u_default < p0).astype(int)
    active = (u_active > 0.10 + 0.55 * default - 0.07 * t).astype(int)

    observed = pop[["client_id", *COVARIATES]].assign(
        bureau_score=recorded,
        limit_increase=t,
        balance_6m_pen=np.where(t == 1, balance_1, balance_0).round(2),
        account_active_12m=active,
        default_12m=default,
    )
    truth = pd.DataFrame(
        {"client_id": pop["client_id"].to_numpy(), "p0": p0, "p1": p1, "true_score": true_score}
    )
    near_cutoff = np.abs(true_score - cutoff) <= LOCAL_BANDWIDTH
    params = {
        "cutoff": float(cutoff),
        "true_effect_at_cutoff": float(np.mean((p1 - p0)[near_cutoff])),
        "true_ate": float(np.mean(p1 - p0)),
    }
    return SimulationResult(observed=observed, truth=truth, params=params)
