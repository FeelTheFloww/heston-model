"""Calibration utilities for the Heston model.

The implementation below is intentionally conservative: it provides a clear,
portfolio-friendly starting point for calibration experiments rather than a
fully optimized industrial calibration engine.
"""

from __future__ import annotations

from dataclasses import asdict
from typing import Iterable, Literal

import numpy as np
from scipy.optimize import minimize

from .heston_simulation import HestonParams
from .implied_volatility import compute_iv_curve
from .monte_carlo_pricing import price_strike_grid

CalibrationTarget = Literal["price", "iv"]



def _vector_to_params(template: HestonParams, x: np.ndarray) -> HestonParams:
    return HestonParams(
        s0=template.s0,
        v0=float(x[0]),
        r=template.r,
        kappa=float(x[1]),
        theta=float(x[2]),
        xi=float(x[3]),
        rho=float(x[4]),
    )



def calibration_objective(
    x: np.ndarray,
    template: HestonParams,
    strikes: Iterable[float],
    maturity: float,
    targets: np.ndarray,
    target_type: CalibrationTarget,
    n_steps: int,
    n_paths: int,
    seed: int | None = None,
) -> float:
    """Objective function for simple Heston calibration experiments."""
    params = _vector_to_params(template, x)
    strikes = list(strikes)

    pricing_results = price_strike_grid(params, strikes, maturity, n_steps, n_paths, option_type="call", seed=seed)
    model_prices = np.asarray([item["price"] for item in pricing_results], dtype=float)

    if target_type == "price":
        errors = model_prices - targets
    elif target_type == "iv":
        model_ivs = compute_iv_curve(model_prices, params.s0, strikes, params.r, maturity, option_type="call")
        errors = model_ivs - targets
    else:
        raise ValueError("target_type must be 'price' or 'iv'.")

    errors = np.asarray(errors, dtype=float)
    errors = errors[np.isfinite(errors)]
    if errors.size == 0:
        return 1e6
    return float(np.sqrt(np.mean(errors**2)))



def calibrate_heston(
    template: HestonParams,
    strikes: Iterable[float],
    maturity: float,
    targets: np.ndarray,
    target_type: CalibrationTarget = "iv",
    n_steps: int = 252,
    n_paths: int = 10000,
    seed: int | None = 42,
) -> dict:
    """Calibrate Heston parameters with a simple RMSE objective."""
    x0 = np.array([template.v0, template.kappa, template.theta, template.xi, template.rho], dtype=float)
    bounds = [
        (1e-4, 1.0),   # v0
        (1e-3, 10.0),  # kappa
        (1e-4, 1.0),   # theta
        (1e-3, 5.0),   # xi
        (-0.999, 0.999),
    ]

    result = minimize(
        calibration_objective,
        x0=x0,
        args=(template, list(strikes), maturity, np.asarray(targets, dtype=float), target_type, n_steps, n_paths, seed),
        method="L-BFGS-B",
        bounds=bounds,
    )

    calibrated = _vector_to_params(template, result.x)
    return {
        "success": bool(result.success),
        "message": result.message,
        "objective": float(result.fun),
        "params": asdict(calibrated),
        "raw_result": result,
    }
