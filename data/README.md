# Simulation data

This root-level directory contains generated simulation datasets and intermediate numerical arrays. Run `python src/slab_flow.py` from the repository root to create `data/slab_flow.json`, the approximately 31.5 MB dataset used by `src/figs.py` and `src/diagnose_verification.py`. The large dataset is reproducible and is not included in the initial repository snapshot.

The dataset contains subluminal stationary-wall solutions and superluminal interior solutions with prescribed horizon fluxes. Its finite-domain numerical results do not determine the backward-parabolic exterior or prove nonlinear convergence. Compact diagnostic metrics and their qualifications are retained in `calculations/validation/`. Symbolic tensor expressions, calculation reports and exact residuals belong in `calculations/`; exported physical tables belong in `tables/`.
