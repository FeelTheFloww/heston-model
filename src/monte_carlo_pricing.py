"""Monte Carlo pricing routines under the Heston model."""

from __future__ import annotations

from typing import Literal

import numpy as np

from .heston_simulation import HestonParams, simulate_heston_paths
from .utils import confidence_interval

OptionType = Literal["call", "put"]



def european_option_payoff(terminal_spot: np.ndarray, strike: float, option_type: OptionType) -> np.ndarray:
    if option_type == "call":
        return np.maximum(terminal_spot - strike, 0.0)
    if option_type == "put":
        return np.maximum(strike - terminal_spot, 0.0)
    raise ValueError("option_type must be 'call' or 'put'.")



def price_european_option_heston(
    params: HestonParams,
    strike: float,
    maturity: float,
    n_steps: int,
    n_paths: int,
    option_type: OptionType = "call",
    seed: int | None = None,
) -> dict:
    """Price a European option under Heston via Monte Carlo."""
    _, spots, _ = simulate_heston_paths(params, maturity, n_steps, n_paths, seed)
    payoff = european_option_payoff(spots[:, -1], strike, option_type)
    discounted = np.exp(-params.r * maturity) * payoff
    price = float(discounted.mean())
    std = float(discounted.std(ddof=1)) if discounted.size > 1 else 0.0
    ci_low, ci_high = confidence_interval(discounted)

    return {
        "price": price,
        "std": std,
        "ci_low": float(ci_low),
        "ci_high": float(ci_high),
        "terminal_spots": spots[:, -1],
    }



def price_strike_grid(
    params: HestonParams,
    strikes: list[float] | np.ndarray,
    maturity: float,
    n_steps: int,
    n_paths: int,
    option_type: OptionType = "call",
    seed: int | None = None,
) -> list[dict]:
    """Price a list of strikes using a single path simulation for efficiency."""
    _, spots, _ = simulate_heston_paths(params, maturity, n_steps, n_paths, seed)
    terminal_spots = spots[:, -1]
    results: list[dict] = []

    for strike in strikes:
        payoff = european_option_payoff(terminal_spot=terminal_spots, strike=float(strike), option_type=option_type)
        discounted = np.exp(-params.r * maturity) * payoff
        price = float(discounted.mean())
        ci_low, ci_high = confidence_interval(discounted)
        results.append(
            {
                "strike": float(strike),
                "price": price,
                "ci_low": float(ci_low),
                "ci_high": float(ci_high),
            }
        )
    return results
