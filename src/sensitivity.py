"""Sensitivity analysis utilities for the Heston model."""

from __future__ import annotations

from copy import deepcopy
from typing import Iterable

import pandas as pd

from .heston_simulation import HestonParams
from .implied_volatility import compute_iv_curve
from .monte_carlo_pricing import price_strike_grid



def build_heston_smile(
    params: HestonParams,
    strikes: Iterable[float],
    maturity: float,
    n_steps: int,
    n_paths: int,
    option_type: str = "call",
    seed: int | None = None,
) -> pd.DataFrame:
    """Generate a Heston smile by pricing across strikes and inverting to IV."""
    strike_list = list(strikes)
    pricing_results = price_strike_grid(params, strike_list, maturity, n_steps, n_paths, option_type, seed)
    prices = [item["price"] for item in pricing_results]
    ivs = compute_iv_curve(prices, params.s0, strike_list, params.r, maturity, option_type)
    return pd.DataFrame({"strike": strike_list, "price": prices, "implied_vol": ivs})



def parameter_sweep(
    base_params: HestonParams,
    parameter_name: str,
    values: Iterable[float],
    strikes: Iterable[float],
    maturity: float,
    n_steps: int,
    n_paths: int,
    seed: int | None = None,
) -> pd.DataFrame:
    """Run a one-factor sensitivity analysis on a Heston parameter."""
    rows: list[pd.DataFrame] = []
    for value in values:
        if not hasattr(base_params, parameter_name):
            raise AttributeError(f"Unknown Heston parameter: {parameter_name}")
        params = deepcopy(base_params)
        setattr(params, parameter_name, float(value))
        smile = build_heston_smile(params, strikes, maturity, n_steps, n_paths, seed=seed)
        smile[parameter_name] = value
        rows.append(smile)
    return pd.concat(rows, ignore_index=True)
