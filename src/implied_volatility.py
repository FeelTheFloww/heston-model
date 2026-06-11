"""Implied volatility helpers built on top of Black–Scholes inversion."""

from __future__ import annotations

from typing import Iterable

import numpy as np

from .black_scholes import implied_volatility


def compute_iv_curve(
    prices: Iterable[float],
    spot: float,
    strikes: Iterable[float],
    rate: float,
    maturity: float,
    option_type: str = "call",
) -> np.ndarray:
    """Compute an implied volatility vector from model or market prices."""
    ivs = [
        implied_volatility(price, spot, strike, rate, maturity, option_type)
        for price, strike in zip(prices, strikes)
    ]
    return np.asarray(ivs, dtype=float)
