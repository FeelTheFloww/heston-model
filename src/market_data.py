"""Helpers for downloading and preparing option market data.

This module is intentionally lightweight: it provides a clean foundation for
future calibration work without claiming a production data pipeline.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

try:
    import yfinance as yf
except ImportError:  # pragma: no cover
    yf = None



def download_option_chain(symbol: str, expiration: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Download call and put option chains from Yahoo Finance.

    Parameters
    ----------
    symbol : str
        Underlying ticker, e.g. 'SPY'.
    expiration : str
        Expiration date in 'YYYY-MM-DD' format.
    """
    if yf is None:
        raise ImportError("yfinance is required to download option chains.")

    ticker = yf.Ticker(symbol)
    chain = ticker.option_chain(expiration)
    calls = chain.calls.copy()
    puts = chain.puts.copy()
    calls["option_type"] = "call"
    puts["option_type"] = "put"
    return calls, puts



def clean_option_chain(df: pd.DataFrame) -> pd.DataFrame:
    """Clean a raw option chain for calibration experiments."""
    required = ["strike", "bid", "ask", "impliedVolatility"]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    cleaned = df.copy()
    cleaned = cleaned.dropna(subset=["strike", "bid", "ask"])
    cleaned = cleaned[(cleaned["bid"] >= 0) & (cleaned["ask"] >= 0)]
    cleaned = cleaned[cleaned["ask"] >= cleaned["bid"]]
    cleaned["mid"] = 0.5 * (cleaned["bid"] + cleaned["ask"])
    return cleaned.reset_index(drop=True)



def save_dataset(df: pd.DataFrame, output_path: str | Path) -> Path:
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    return output_path
