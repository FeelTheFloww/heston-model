# Analysis Report

## 1. Simulation layer

The first layer of the project studies the qualitative behavior of the Heston dynamics. The purpose is not merely to generate paths, but to verify whether the numerical outputs are economically interpretable.

### What to observe

- Are variance paths mean-reverting?
- Does the variance remain non-negative under the chosen scheme?
- How dispersed are terminal asset prices?
- Does negative correlation create asymmetric downside risk patterns?

This part matters because all downstream conclusions depend on the quality of the path simulation. If the variance process is unstable or economically implausible, the option pricing and smile analysis become difficult to defend.

## 2. Pricing layer

Once paths are simulated, European calls and puts are priced by Monte Carlo.

### Key checks

- Price monotonicity with respect to strike
- Stability as the number of paths increases
- Width of confidence intervals
- Relative deviation versus Black–Scholes prices


This stage turns the model into a pricing engine. A research-oriented study should not stop at a single price; it should analyze numerical stability and the economic meaning of pricing differences relative to constant-volatility benchmarks.

## 3. Implied volatility layer

The implied volatility smile provides a direct link between model-generated prices and market practice.

### Observations

The Heston-generated implied volatilities exhibit a clear downward-sloping pattern across strikes, with higher implied volatility for low strikes and lower implied volatility for high strikes.

This corresponds to a volatility skew, rather than a symmetric smile.

### Interpretation

This behavior is consistent with equity markets, where downside risk is associated with higher uncertainty.

The model reproduces this feature through the correlation parameter (`rho < 0`), which links negative price shocks to increases in volatility.

This confirms that stochastic volatility is sufficient to generate non-flat implied volatility structures, even without calibration to market data.

## 4. Parameter sensitivity

Parameter sensitivity analysis reveals how each component of the model contributes to observed option price patterns.

### Observations

- Negative values of `rho` generate a clear downward skew in implied volatility.
- Increasing `xi` leads to a more pronounced curvature of the smile, indicating stronger tail effects.
- Higher values of `kappa` reduce the persistence of volatility shocks, flattening the smile.
- Changes in `theta` and `v0` shift the overall level of implied volatility.

### Interpretation

Each parameter has a distinct economic role:

- `rho` controls asymmetry (skew),
- `xi` controls tail thickness (curvature),
- `kappa` controls volatility persistence,
- `theta` and `v0` determine the general volatility level.

This decomposition is essential for understanding how model parameters map to observable market features.

## 5. Calibration layer

Calibration connects the model to real market data but introduces several challenges.

### Observations

Preliminary calibration attempts show that the model can reproduce the general level and shape of implied volatility but struggles to fit all regions of the surface simultaneously.

In particular, extreme strikes and short maturities tend to be less well fitted.

### Interpretation

This reflects a known limitation of the Heston model: while it captures first-order effects such as skew and curvature, it lacks the flexibility required to perfectly match complex volatility surfaces.

Calibration should therefore be interpreted as an approximation rather than an exact fit.

## 6. Limits to discuss explicitly

A strong project should explicitly state its boundaries:

- Monte Carlo cost can be significant,
- calibration may be sensitive to initialization,
- parameters may be only weakly identifiable,
- discretization choices influence results,
- Heston remains a model with structural simplifications.

## 7. Deliverables to enrich later

This report is intended to grow with actual numerical outputs. The next additions should be:

- saved figures from path simulations,
- smile plots under different parameter sets,
- calibration tables,
- a short discussion of where Heston still fails.

## Empirical example

The following implied volatility values were obtained from model-generated option prices:

| Strike | Implied Volatility |
|--------|--------------------|
| 70     | 27.9%              |
| 80     | 24.5%              |
| 90     | 21.5%              |
| 100    | 18.9%              |
| 110    | 16.6%              |
| 120    | 15.0%              |
| 130    | 14.1%              |

### Interpretation

Implied volatility decreases as the strike increases, which indicates a strong volatility skew.

This confirms that the model generates higher implied volatility for downside scenarios (low strikes), consistent with equity market behavior.