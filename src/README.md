# Python source

All commands below run from the repository root after installing the dependencies in `requirements.txt`. The mathematical calculations are retained from the current manuscript package; only filesystem paths were adapted to this repository.

## Exact checks

```sh
python src/symbolic_verification.py
python src/verify_zhao_benchmark.py
python src/check_new.py
python src/check_manuscript.py
python src/check_examples.py
```

`geom.py` supplies coordinate curvature utilities. The scripts check the general shift sector, planar curvature, conformal transformations, representative vacuum examples and the independent vector Burgers benchmark. Several supplied scripts print their diagnostic results rather than raising exceptions; inspect their output. Their original equation numbers refer to the 6 December manuscript snapshot and should be interpreted using `paper/revision_report.md`.

## Numerical evolution and figures

```sh
python src/slab_flow.py
python src/figs.py
python src/diagnose_verification.py
python src/create_figures.py
```

`slab_flow.py` writes the generated numerical solution to `assets/data/slab_flow.json` (approximately 31.5 MB). `figs.py` reads that dataset. Both figure-generation scripts write to `assets/figures/generated/`, leaving the six canonical manuscript illustrations in `assets/figures/` unchanged. `diagnose_verification.py` writes `numerical_metrics.json` and `wide_asym_metrics.json` to `assets/test_results/`; it also reruns the wider-domain calculation in `asym.py`. These numerical runs can take longer than the exact checks.

To capture a fresh diagnostic log, redirect standard output explicitly, for example:

```sh
python src/check_new.py > assets/test_results/check_new_current.log
```

## Recorded qualifications

The supplied `asym.py` comparison prefactor differs from the manuscript by a factor of the far-field Killing norm. That original comparison is preserved and clearly identified by the supplementary diagnostic, which evaluates the manuscript coefficient separately. The finite computational intervals, prescribed superluminal horizon fluxes and figure-caption discrepancies are documented in `assets/test_results/VERIFICATION_REPORT_2026-12-07.md` and the manuscript revision notes. Numerical evidence is not a nonlinear convergence proof.

The flat-space benchmark uses internal code aliases: `f` is the manuscript amplitude psi, `W` is the radial speed V_B, and `a` is its constant angular vector c. The scalar finite-volume solver uses `W` for the positive Killing norm and `rho` for the tortoise coordinate. Those local names do not denote relativistic matter or physical-time evolution.
