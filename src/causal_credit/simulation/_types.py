"""Container returned by every simulator."""

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class SimulationResult:
    """A simulated dataset with its ground truth.

    `observed` is what an analyst at the lender would see. `truth` is row-aligned with it
    (same `client_id` column) and holds what only the simulator knows: the hidden
    confounder, propensities and potential outcomes. `params` holds the true estimands.
    """

    observed: pd.DataFrame
    truth: pd.DataFrame
    params: dict[str, float]
