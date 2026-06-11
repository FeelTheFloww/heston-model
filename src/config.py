"""Project configuration and default parameter sets."""

BASE_HESTON_PARAMS = {
    "s0": 100.0,
    "v0": 0.04,
    "r": 0.02,
    "kappa": 2.0,
    "theta": 0.04,
    "xi": 0.50,
    "rho": -0.70,
    "maturity": 1.0,
}

SIMULATION_CONFIG = {
    "n_paths": 20000,
    "n_steps": 252,
    "seed": 42,
}

SMILE_CONFIG = {
    "strikes": [70, 80, 90, 95, 100, 105, 110, 120, 130],
}
