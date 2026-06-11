"""Baseline experiment for the Heston project.

Running this script produces a first set of figures:
- asset price paths,
- variance paths,
- terminal price distribution,
- implied volatility smile.
"""

from __future__ import annotations

from src.config import BASE_HESTON_PARAMS, SIMULATION_CONFIG, SMILE_CONFIG
from src.heston_simulation import HestonParams, simulate_heston_paths
from src.sensitivity import build_heston_smile
from src.visualization import (
    plot_smile,
    plot_spot_paths,
    plot_terminal_distribution,
    plot_variance_paths,
)



def main() -> None:
    params = HestonParams(
        s0=BASE_HESTON_PARAMS["s0"],
        v0=BASE_HESTON_PARAMS["v0"],
        r=BASE_HESTON_PARAMS["r"],
        kappa=BASE_HESTON_PARAMS["kappa"],
        theta=BASE_HESTON_PARAMS["theta"],
        xi=BASE_HESTON_PARAMS["xi"],
        rho=BASE_HESTON_PARAMS["rho"],
    )

    maturity = BASE_HESTON_PARAMS["maturity"]
    n_paths = SIMULATION_CONFIG["n_paths"]
    n_steps = SIMULATION_CONFIG["n_steps"]
    seed = SIMULATION_CONFIG["seed"]

    times, spots, variances = simulate_heston_paths(
        params=params,
        maturity=maturity,
        n_steps=n_steps,
        n_paths=n_paths,
        seed=seed,
    )

    plot_spot_paths(times, spots, "results/figures")
    plot_variance_paths(times, variances, "results/figures")
    plot_terminal_distribution(spots[:, -1], "results/figures")

    smile_df = build_heston_smile(
        params=params,
        strikes=SMILE_CONFIG["strikes"],
        maturity=maturity,
        n_steps=n_steps,
        n_paths=n_paths,
        seed=seed,
    )
    plot_smile(smile_df, "results/figures")

    print("Baseline Heston experiment completed.")
    print("Figures saved to results/figures/")
    print(smile_df)


if __name__ == "__main__":
    main()
