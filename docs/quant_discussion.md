# Quant Discussion

## Why Black–Scholes fails empirically

Black–Scholes assumes a constant volatility input. In practice, this is not what market option prices imply. When traders invert market prices into Black–Scholes implied volatilities, they observe smiles and skews that vary by strike and maturity.

This means the constant-volatility assumption is too restrictive if the goal is to describe real option markets.

## Why stochastic volatility helps

The Heston model improves on this by making variance itself random and mean-reverting. This creates richer distributions for the terminal asset price and allows option prices to depend on strike in a way that Black–Scholes cannot generate from a single constant volatility number.

## Why correlation matters so much

The parameter `rho` is one of the most important economic knobs in the model.

- In equity markets, negative return shocks are often associated with higher future volatility.
- A negative `rho` helps create the downward skew typically observed in equity implied volatilities.

This is one of the main reasons Heston is attractive for equity options.

## Why vol-of-vol matters

The parameter `xi` controls the intensity of volatility fluctuations.

- A larger `xi` generally increases smile curvature.
- A smaller `xi` tends to flatten the structure.

This makes `xi` a major driver when trying to reproduce smile convexity.

## Why calibration is not trivial

Calibration is often presented too simply. In reality, several issues arise:

- multiple parameter sets can produce similar errors,
- results depend on whether the target is prices or IVs,
- some regions of the surface matter more than others,
- noisy data and bid-ask spreads complicate the task.

So a quant project should not present calibration as a magic final step. It should present it as an estimation problem with trade-offs.

## Why this repository is framed conservatively

A common mistake in portfolio projects is to overclaim. A strong research portfolio is built by being precise:

- what is implemented,
- what is exploratory,
- what is still a work in progress,
- what would be needed for a production-grade setup.

This repository is therefore positioned as a **research-oriented baseline**, which is ambitious enough to be meaningful and honest enough to be defendable.
