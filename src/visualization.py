"""Visualization functions for the Heston project."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .utils import ensure_dir



def plot_spot_paths(times: np.ndarray, spots: np.ndarray, output_dir: str | Path, max_paths: int = 30) -> Path:
    output_dir = ensure_dir(output_dir)
    path = output_dir / "spot_paths.png"
    plt.figure(figsize=(10, 6))
    for i in range(min(max_paths, spots.shape[0])):
        plt.plot(times, spots[i], alpha=0.7)
    plt.title("Heston asset price paths")
    plt.xlabel("Time")
    plt.ylabel("Spot")
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()
    return path



def plot_variance_paths(times: np.ndarray, variances: np.ndarray, output_dir: str | Path, max_paths: int = 30) -> Path:
    output_dir = ensure_dir(output_dir)
    path = output_dir / "variance_paths.png"
    plt.figure(figsize=(10, 6))
    for i in range(min(max_paths, variances.shape[0])):
        plt.plot(times, variances[i], alpha=0.7)
    plt.title("Heston variance paths")
    plt.xlabel("Time")
    plt.ylabel("Variance")
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()
    return path



def plot_terminal_distribution(terminal_spots: np.ndarray, output_dir: str | Path) -> Path:
    output_dir = ensure_dir(output_dir)
    path = output_dir / "terminal_distribution.png"
    plt.figure(figsize=(10, 6))
    plt.hist(terminal_spots, bins=50)
    plt.title("Terminal asset price distribution under Heston")
    plt.xlabel("S_T")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()
    return path



def plot_smile(smile_df: pd.DataFrame, output_dir: str | Path) -> Path:
    output_dir = ensure_dir(output_dir)
    path = output_dir / "heston_smile.png"
    plt.figure(figsize=(10, 6))
    plt.plot(smile_df["strike"], smile_df["implied_vol"], marker="o")
    plt.title("Implied volatility smile generated from Heston prices")
    plt.xlabel("Strike")
    plt.ylabel("Implied volatility")
    plt.tight_layout()
    plt.savefig(path, dpi=200)
    plt.close()
    return path
