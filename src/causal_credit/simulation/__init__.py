"""Seeded simulators of a fictional Peruvian lender, with known ground truth."""

from causal_credit.simulation._types import SimulationResult
from causal_credit.simulation.campaign import (
    ANALYST_DAG_EDGES,
    CATEGORICAL,
    COVARIATES,
    TRUE_DAG_EDGES,
    default_probability,
    simulate_limit_campaign,
)
from causal_credit.simulation.population import simulate_population

__all__ = [
    "ANALYST_DAG_EDGES",
    "CATEGORICAL",
    "COVARIATES",
    "TRUE_DAG_EDGES",
    "SimulationResult",
    "default_probability",
    "simulate_limit_campaign",
    "simulate_population",
]
