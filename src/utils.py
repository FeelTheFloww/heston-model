"""Utility functions shared across the project."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import numpy as np


def ensure_dir(path: str | Path) -> Path:
    path = Path(path)
    path.mkdir(parents=True, exist_ok=True)
    return path



def standard_error(values: Iterable[float]) -> float:
    arr = np.asarray(list(values), dtype=float)
    if arr.size < 2:
        return 0.0
    return float(arr.std(ddof=1) / np.sqrt(arr.size))



def confidence_interval(values: Iterable[float], level: float = 0.95) -> tuple[float, float]:
    arr = np.asarray(list(values), dtype=float)
    if arr.size == 0:
        return (np.nan, np.nan)
    mean = float(arr.mean())
    se = standard_error(arr)
    z = 1.96 if abs(level - 0.95) < 1e-9 else 1.96
    return (mean - z * se, mean + z * se)
