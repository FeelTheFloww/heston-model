# Methodology

## Research objective

The objective of this project is to study how stochastic volatility changes option pricing relative to the classical Black–Scholes framework. The project is intentionally organized as a quant-style workflow rather than a single notebook:

1. define the model and assumptions,
2. implement a stable simulation scheme,
3. price options numerically,
4. extract implied volatilities,
5. analyze parameter sensitivity,
6. prepare calibration on market data.

## Model specification

Under the risk-neutral measure, the Heston model is:

\[
\begin{aligned}
dS_t &= r S_t \, dt + \sqrt{v_t} S_t \, dW_t^{(1)}, \\
dv_t &= \kappa(\theta - v_t) \, dt + \xi \sqrt{v_t} \, dW_t^{(2)}, \\
dW_t^{(1)} dW_t^{(2)} &= \rho \, dt.
\end{aligned}
\]

This structure introduces stochastic dynamics for variance while preserving a tractable and well-known stochastic volatility framework.

## Numerical choices

### 1. Simulation scheme

A **full truncation Euler scheme** is used for the variance process. This is a practical baseline because:

- naive Euler can produce negative variances,
- full truncation is simple to explain,
- it helps maintain numerical stability,
- it is acceptable for a first research-grade implementation.

### 2. Correlated Brownian motions

The Brownian drivers are generated with the standard Cholesky-style construction:

\[
Z_2 = \rho Z_1 + \sqrt{1 - \rho^2} \tilde{Z}_2.
\]

This makes the effect of the correlation parameter directly interpretable in the simulations.

### 3. Pricing approach

European options are priced using Monte Carlo discounted payoffs. This choice is consistent with the simulation-based architecture and provides a clean base for later extensions:

- confidence intervals,
- convergence analysis,
- variance reduction,
- path-dependent payoffs.

### 4. Implied volatility inversion

Implied volatilities are recovered by inverting Black–Scholes with **Brent's method**. The rationale is practical robustness:

- no strong initial guess required,
- reduced sensitivity to poor starting values,
- better behavior when vega becomes small.

## Parameter studies

A one-factor-at-a-time sensitivity analysis is used first. This is not the only possible design, but it is the clearest baseline for interpretation.

Main expected effects:

- `rho < 0`: stronger equity-style skew,
- larger `xi`: stronger smile curvature,
- larger `kappa`: faster mean reversion of variance,
- larger `theta`: higher long-run volatility level,
- larger `v0`: stronger short-maturity effect.

## Calibration philosophy

The repository includes a simple calibration foundation. Calibration can be performed either on:

- option prices, or
- implied volatilities.

For a smile-oriented project, calibration on implied volatilities is often easier to interpret visually. However, this does not mean it is always numerically superior. One of the important methodological discussions is precisely the trade-off between the two approaches.

## Practical limits

This baseline methodology has several limitations that should be acknowledged explicitly:

- Monte Carlo pricing is computationally expensive,
- full truncation Euler is a baseline rather than the most advanced discretization,
- calibration can be unstable or non-unique,
- Heston improves realism but still does not perfectly fit all market surfaces.

These limits are not weaknesses to hide; they are part of a credible quant discussion.
