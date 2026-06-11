"""Black–Scholes pricing utilities and implied volatility inversion."""

from __future__ import annotations

import math
from typing import Literal

from scipy.optimize import brentq
from scipy.stats import norm

OptionType = Literal["call", "put"]


def _validate_inputs(spot: float, strike: float, maturity: float, sigma: float) -> None:
    if spot <= 0:
        raise ValueError("spot must be strictly positive.")
    if strike <= 0:
        raise ValueError("strike must be strictly positive.")
    if maturity < 0:
        raise ValueError("maturity must be non-negative.")
    if sigma < 0:
        raise ValueError("sigma must be non-negative.")


def d1(spot: float, strike: float, rate: float, maturity: float, sigma: float) -> float:
    _validate_inputs(spot, strike, maturity, sigma)
    if maturity == 0 or sigma == 0:
        return math.inf if spot > strike else -math.inf
    return (math.log(spot / strike) + (rate + 0.5 * sigma**2) * maturity) / (sigma * math.sqrt(maturity))



def d2(spot: float, strike: float, rate: float, maturity: float, sigma: float) -> float:
    if maturity == 0 or sigma == 0:
        return d1(spot, strike, rate, maturity, sigma)
    return d1(spot, strike, rate, maturity, sigma) - sigma * math.sqrt(maturity)



def bs_price(
    spot: float,
    strike: float,
    rate: float,
    maturity: float,
    sigma: float,
    option_type: OptionType = "call",
) -> float:
    """Return the Black–Scholes price for a European option."""
    _validate_inputs(spot, strike, maturity, sigma)

    if maturity == 0:
        intrinsic = max(spot - strike, 0.0) if option_type == "call" else max(strike - spot, 0.0)
        return intrinsic

    if sigma == 0:
        forward = spot * math.exp(rate * maturity)
        discounted = math.exp(-rate * maturity)
        intrinsic_forward = max(forward - strike, 0.0) if option_type == "call" else max(strike - forward, 0.0)
        return discounted * intrinsic_forward

    d_1 = d1(spot, strike, rate, maturity, sigma)
    d_2 = d2(spot, strike, rate, maturity, sigma)

    if option_type == "call":
        return spot * norm.cdf(d_1) - strike * math.exp(-rate * maturity) * norm.cdf(d_2)
    if option_type == "put":
        return strike * math.exp(-rate * maturity) * norm.cdf(-d_2) - spot * norm.cdf(-d_1)
    raise ValueError("option_type must be 'call' or 'put'.")



def vega(spot: float, strike: float, rate: float, maturity: float, sigma: float) -> float:
    """Return the Black–Scholes vega."""
    _validate_inputs(spot, strike, maturity, sigma)
    if maturity == 0 or sigma == 0:
        return 0.0
    d_1 = d1(spot, strike, rate, maturity, sigma)
    return spot * norm.pdf(d_1) * math.sqrt(maturity)



def implied_volatility(
    price: float,
    spot: float,
    strike: float,
    rate: float,
    maturity: float,
    option_type: OptionType = "call",
    vol_lower: float = 1e-6,
    vol_upper: float = 5.0,
) -> float:
    """Compute implied volatility from a European option price using Brent's method."""
    if price <= 0:
        return math.nan

    def objective(sigma: float) -> float:
        return bs_price(spot, strike, rate, maturity, sigma, option_type) - price

    try:
        f_low = objective(vol_lower)
        f_high = objective(vol_upper)
        if f_low * f_high > 0:
            return math.nan
        return brentq(objective, vol_lower, vol_upper, maxiter=500)
    except Exception:
        return math.nan
