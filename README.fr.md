# Quant Research – Modèle de Heston

[English](README.md) | **Français**

Implémentation orientée recherche du **modèle à volatilité stochastique de Heston** : pricing d'options européennes par Monte Carlo (schéma d'Euler full truncation), reconstruction du smile de volatilité implicite par inversion numérique de Black–Scholes, études de sensibilité aux paramètres (κ, θ, ξ, ρ, v₀) et workflow de calibration sur données de marché.

Le projet est organisé comme un petit pipeline de recherche quantitative : `src/` (simulation, pricing, vol implicite, calibration), `notebooks/` (5 notebooks d'analyse), `results/figures/` et `docs/` (méthodologie et rapport d'analyse).

Voir le [README anglais](README.md) pour la documentation complète.
