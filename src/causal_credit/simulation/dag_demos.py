"""Three-variable toy DAGs: fork, chain and collider, each with a known effect of x on y."""

import numpy as np
import pandas as pd

from causal_credit.simulation._types import SimulationResult

FORK_EFFECT = 0.5  # x -> y in the fork
CHAIN_A, CHAIN_B = 0.8, 0.625  # x -> z and z -> y; the total effect is their product (0.5)


def _result(x, z, y, effect: float) -> SimulationResult:
    observed = pd.DataFrame({"x": x, "z": z, "y": y})
    return SimulationResult(
        observed=observed, truth=observed.copy(), params={"true_effect_x_on_y": effect}
    )


def simulate_fork(n: int = 5_000, seed: int = 11) -> SimulationResult:
    """z -> x, z -> y, x -> y. Not adjusting for the common cause z biases x on y."""
    rng = np.random.default_rng(seed)
    z = rng.normal(size=n)
    x = 0.8 * z + rng.normal(size=n)
    y = FORK_EFFECT * x + 0.8 * z + rng.normal(size=n)
    return _result(x, z, y, FORK_EFFECT)


def simulate_chain(n: int = 5_000, seed: int = 11) -> SimulationResult:
    """x -> z -> y. Adjusting for the mediator z hides the whole effect."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=n)
    z = CHAIN_A * x + rng.normal(size=n)
    y = CHAIN_B * z + rng.normal(size=n)
    return _result(x, z, y, CHAIN_A * CHAIN_B)


def simulate_collider(n: int = 5_000, seed: int = 11) -> SimulationResult:
    """x -> z <- y. x and y are independent; adjusting for the collider z creates association."""
    rng = np.random.default_rng(seed)
    x = rng.normal(size=n)
    y = rng.normal(size=n)
    z = x + y + 0.5 * rng.normal(size=n)
    return _result(x, z, y, 0.0)
