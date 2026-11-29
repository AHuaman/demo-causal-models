"""Dataset C: a staggered rollout of a digital collections channel across agencies.

Agencies adopt in waves (a different month per region). The effect on the arrears rate
(percent of the portfolio late, in percentage points) grows with months since adoption and
is largest in the earliest wave. Untreated outcomes follow parallel trends by construction,
but the heterogeneous, growing effects make two-way fixed effects (TWFE) a poor estimator.
"""

import numpy as np
import pandas as pd

from causal_credit.simulation._types import SimulationResult
from causal_credit.simulation.population import REGION_PROBS, REGIONS

# Month of adoption per region; 0 means never treated.
FIRST_TREATED = {"Lima": 13, "Norte": 19, "Sur": 19, "Centro": 25, "Oriente": 0}
# true_effect = -(base + slope * min(months since adoption, 12)), in percentage points.
EFFECT_BASE = {"Lima": 0.40, "Norte": 0.20, "Sur": 0.20, "Centro": 0.10}
EFFECT_SLOPE = {"Lima": 0.40, "Norte": 0.10, "Sur": 0.10, "Centro": 0.05}
EFFECT_CAP_MONTHS = 12

LEVEL = 8.0  # baseline arrears rate
AGENCY_SD = 1.5  # persistent differences between agencies
TREND_PER_MONTH = 0.03  # common drift
SEASON_AMPLITUDE = 0.5  # common yearly seasonality
NOISE_SD = 0.15  # month-by-agency shock


def _agencies_per_region(n_agencies: int) -> np.ndarray:
    """Fixed proportions (largest remainder), so every region has agencies."""
    raw = np.array(REGION_PROBS) * n_agencies
    counts = np.floor(raw).astype(int)
    order = np.argsort(-(raw - counts))
    counts[order[: n_agencies - counts.sum()]] += 1
    return counts


def simulate_digital_rollout(
    n_agencies: int = 120, n_months: int = 36, seed: int = 2028
) -> SimulationResult:
    """Simulate `n_agencies` agencies observed over `n_months` months."""
    rng = np.random.default_rng(seed)
    region = rng.permutation(np.repeat(REGIONS, _agencies_per_region(n_agencies)))
    agency_effect = rng.normal(0.0, AGENCY_SD, n_agencies)
    noise = rng.normal(0.0, NOISE_SD, (n_agencies, n_months))

    months = np.arange(1, n_months + 1)
    month_effect = TREND_PER_MONTH * months + SEASON_AMPLITUDE * np.sin(2 * np.pi * months / 12)
    first = np.array([FIRST_TREATED[r] for r in region])

    since = months[None, :] - first[:, None]  # months since adoption (0 in the first month)
    treated = ((first[:, None] > 0) & (since >= 0)).astype(int)
    base = np.array([EFFECT_BASE.get(r, 0.0) for r in region])[:, None]
    slope = np.array([EFFECT_SLOPE.get(r, 0.0) for r in region])[:, None]
    true_effect = -treated * (base + slope * np.minimum(np.maximum(since, 0), EFFECT_CAP_MONTHS))

    arrears = LEVEL + agency_effect[:, None] + month_effect[None, :] + true_effect + noise
    agency_id = np.repeat(np.arange(1, n_agencies + 1), n_months)
    month = np.tile(months, n_agencies)
    observed = pd.DataFrame(
        {
            "agency_id": agency_id,
            "region": np.repeat(region, n_months),
            "month": month,
            "first_treated": np.repeat(first, n_months),
            "treated": treated.ravel(),
            "arrears_rate": arrears.ravel(),
        }
    )
    truth = pd.DataFrame(
        {"agency_id": agency_id, "month": month, "true_effect": true_effect.ravel()}
    )
    params = {"true_overall_att": float(true_effect[treated == 1].mean())}
    return SimulationResult(observed=observed, truth=truth, params=params)
