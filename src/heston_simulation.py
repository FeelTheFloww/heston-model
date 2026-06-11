"""Simulation of the Heston stochastic volatility model."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class HestonParams:
    s0: float
    v0: float
    r: float
    kappa: float
    theta: float
    xi: float
    rho: float



def simulate_heston_paths(
    params: HestonParams,
    maturity: float,
    n_steps: int,
    n_paths: int,
    seed: int | None = None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Simulate Heston paths using a full truncation Euler scheme.

    Returns
    -------
    times : ndarray of shape (n_steps + 1,)
    spots : ndarray of shape (n_paths, n_steps + 1)
    variances : ndarray of shape (n_paths, n_steps + 1)
    """
    if maturity <= 0:
        raise ValueError("maturity must be strictly positive.")
    if n_steps <= 0 or n_paths <= 0:
        raise ValueError("n_steps and n_paths must be strictly positive.")
    if not -1.0 <= params.rho <= 1.0:
        raise ValueError("rho must be between -1 and 1.")

    rng = np.random.default_rng(seed)
    dt = maturity / n_steps
    sqrt_dt = np.sqrt(dt)

    times = np.linspace(0.0, maturity, n_steps + 1)
    spots = np.empty((n_paths, n_steps + 1), dtype=float)
    variances = np.empty((n_paths, n_steps + 1), dtype=float)

    spots[:, 0] = params.s0
    variances[:, 0] = max(params.v0, 0.0)

    z1 = rng.standard_normal(size=(n_paths, n_steps))
    z2 = rng.standard_normal(size=(n_paths, n_steps))
    w1 = z1
    w2 = params.rho * z1 + np.sqrt(max(1.0 - params.rho**2, 0.0)) * z2

    for t in range(n_steps):
        v_prev = np.maximum(variances[:, t], 0.0)
        sqrt_v_prev = np.sqrt(v_prev)

        variances[:, t + 1] = (
            variances[:, t]
            + params.kappa * (params.theta - v_prev) * dt
            + params.xi * sqrt_v_prev * sqrt_dt * w2[:, t]
        )
        v_next = np.maximum(variances[:, t + 1], 0.0)

        spots[:, t + 1] = spots[:, t] * np.exp(
            (params.r - 0.5 * v_prev) * dt + sqrt_v_prev * sqrt_dt * w1[:, t]
        )
        variances[:, t + 1] = v_next

    return times, spots, variances
