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
from causal_credit.simulation.cutoff import simulate_automated_rule
from causal_credit.simulation.dag_demos import simulate_chain, simulate_collider, simulate_fork
from causal_credit.simulation.population import simulate_population
from causal_credit.simulation.rollout import simulate_digital_rollout

__all__ = [
    "ANALYST_DAG_EDGES",
    "CATEGORICAL",
    "COVARIATES",
    "TRUE_DAG_EDGES",
    "SimulationResult",
    "default_probability",
    "simulate_automated_rule",
    "simulate_chain",
    "simulate_collider",
    "simulate_digital_rollout",
    "simulate_fork",
    "simulate_limit_campaign",
    "simulate_population",
]
