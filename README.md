# Quant Research – Heston Model

**English** | [Français](README.fr.md)

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white) ![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?logo=scipy&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white) ![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

Research-oriented implementation of the Heston stochastic volatility model for option pricing, implied volatility smile analysis, parameter sensitivity studies, and comparison with the Black–Scholes framework.

## Overview

This repository rebuilds a quantitative finance project centered on the **Heston stochastic volatility model**. The goal is not only to simulate a model, but to study how stochastic variance dynamics affect option prices, implied volatility smiles, and the empirical limitations of Black–Scholes.

The project is structured as a small **quant research pipeline**:

1. simulate the Heston dynamics for the asset and variance,
2. price European options by Monte Carlo,
3. invert Black–Scholes numerically to recover implied volatilities,
4. analyze the role of model parameters,
5. prepare a calibration workflow on market option data.

## Why this project matters

One of the first major limitations of Black–Scholes in practice is the assumption of **constant volatility**. Market option prices exhibit:

- volatility smiles,
- volatility skews,
- maturity effects,
- regime-dependent uncertainty.

The Heston model addresses this by allowing the instantaneous variance itself to evolve randomly through time. This makes it a natural next step for a portfolio focused on:

- derivatives pricing,
- stochastic modeling,
- numerical methods,
- calibration-oriented quantitative analysis.

## Project goals

- Implement the Heston stochastic volatility model from scratch
- Simulate the joint dynamics of asset price and variance
- Price European options under stochastic volatility
- Compare Heston outputs with Black–Scholes benchmarks
- Reconstruct implied volatility smiles from model prices
- Analyze parameter sensitivity and model behavior
- Prepare a calibration framework on real market option data

## The Heston model

Under the risk-neutral measure, the Heston model is written as:

$$
\begin{aligned}
dS_t &= r S_t \, dt + \sqrt{v_t} S_t \, dW_t^{(1)}, \\
dv_t &= \kappa(\theta - v_t) \, dt + \xi \sqrt{v_t} \, dW_t^{(2)},
\end{aligned}
$$

with

$$
dW_t^{(1)} dW_t^{(2)} = \rho \, dt.
$$

Where:

- `S_t`: asset price,
- `v_t`: instantaneous variance,
- `r`: risk-free rate,
- `kappa`: mean reversion speed,
- `theta`: long-run variance,
- `xi`: volatility of volatility,
- `rho`: correlation between asset and variance shocks,
- `v0`: initial variance.

## Main components

### 1. Stochastic volatility simulation

The project simulates the joint evolution of `S_t` and `v_t` using a **full truncation Euler scheme** for the variance process. This is a standard practical choice because it is simple, transparent, and helps preserve numerical stability when variance approaches zero.

### 2. Monte Carlo option pricing

European call and put prices are estimated via discounted expected payoffs:

$$
C = e^{-rT} \mathbb{E}[(S_T - K)^+], \qquad
P = e^{-rT} \mathbb{E}[(K - S_T)^+].
$$

The code also computes Monte Carlo standard errors and confidence intervals.

### 3. Implied volatility smile analysis

Once model prices are generated across a strike grid, the project inverts the Black–Scholes formula numerically using a robust **Brent root-finding method**. This makes it possible to express Heston prices in the market language of implied volatility smiles and skews.

### 4. Parameter sensitivity

The repository studies how changes in:

- `rho` affect skew,
- `xi` affect smile curvature,
- `kappa` affect variance persistence,
- `theta` affect long-run volatility levels,
- `v0` affect short-term behavior.

### 5. Calibration groundwork

The repository includes a clean starting point for calibrating Heston parameters on market option chains, either:

- directly on option prices, or
- on implied volatilities.

The current implementation is intended as a **portfolio-quality research baseline**, not as a production calibration engine.

## Repository structure

```text
Quant-Research-Heston-Model/
├── README.md
├── requirements.txt
├── main.py
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── black_scholes.py
│   ├── heston_simulation.py
│   ├── monte_carlo_pricing.py
│   ├── implied_volatility.py
│   ├── sensitivity.py
│   ├── market_data.py
│   ├── calibration.py
│   ├── visualization.py
│   └── utils.py
├── docs/
│   ├── methodology.md
│   ├── analysis_report.md
│   └── quant_discussion.md
├── notebooks/
│   ├── 01_heston_simulation.ipynb
│   ├── 02_heston_vs_black_scholes.ipynb
│   ├── 03_implied_volatility_smile.ipynb
│   ├── 04_parameter_sensitivity.ipynb
│   └── 05_calibration_workflow.ipynb
├── data/
│   ├── raw/
│   └── processed/
└── results/
    ├── figures/
    └── tables/
```

## Quick start

### Installation

```bash
pip install -r requirements.txt
```

### Run a baseline experiment

```bash
python main.py
```

This generates:

- simulated Heston asset paths,
- simulated variance paths,
- terminal price distribution,
- a model-implied volatility smile.

Figures are saved under `results/figures/`.

## Numerical design choices

### Variance discretization

The variance process uses a **full truncation Euler scheme**. This is a deliberate choice:

- easy to explain,
- commonly used as a baseline,
- numerically more robust than naive Euler when variance becomes small.

### Implied volatility inversion

Implied volatilities are recovered with **Brent's method** rather than Newton's method:

- more robust,
- does not require a strong initial guess,
- behaves better when vega is small.

### Current scope

This repository currently focuses on:

- European options,
- Monte Carlo pricing,
- research-oriented parameter studies,
- calibration foundations.

It does **not** claim:

- full production-grade calibration,
- high-frequency market integration,
- exotic pricing framework,
- optimized industrial performance.

## Suggested quantitative questions

This repo is designed to answer practical quant questions such as:

- Why does Black–Scholes fail to reproduce market smiles?
- How does stochastic volatility change option prices?
- Which Heston parameters control skew and smile curvature?
- How stable is a Monte Carlo pricing pipeline?
- What are the challenges of calibration on real option data?

## Future work

Planned extensions include:

- richer calibration experiments on market option chains,
- implied volatility surface reconstruction,
- calibration on prices versus calibration on IVs,
- variance reduction methods for Monte Carlo,
- comparison with other stochastic volatility models,
- extension toward exotic option pricing.

## Conservative project statement

A credible way to describe the project on GitHub, CV, or LinkedIn is:

> Research-oriented implementation of the Heston stochastic volatility model for derivative pricing, including variance simulation, implied volatility smile analysis, parameter sensitivity studies, and comparison with the Black–Scholes framework.

---

## 🗺️ Roadmap

- [ ] Semi-analytical pricing via the Heston characteristic function (COS / Fourier methods) to benchmark Monte Carlo
- [ ] Variance reduction: antithetic variates, control variates
- [ ] Full calibration on live option chains (loss surface, parameter stability analysis)
- [ ] American options via Longstaff–Schwartz
- [ ] Greeks under stochastic volatility (pathwise / likelihood ratio)

## License

[MIT](LICENSE)
