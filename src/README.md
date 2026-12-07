# Python source

Run the commands below from the repository root after installing `requirements.txt`. All output paths are resolved from the source-file location, so the calculation modules do not depend on the caller's working directory.

## Complete tensor report

```sh
python src/verify_all_tensors.py --pdf
```

This is the reproducible entry point for the tensor calculations. It writes the detailed report, full JSON audit, run summary, and execution log to `calculations/`; component and residual CSVs to `data/`; and verification, coverage, numerical diagnostic, and asymptotic tables to `tables/`. The `--pdf` option compiles both `calculations/tensor_calculations.pdf` and `tables/results_tables.pdf`. The detailed PDF contains explicit component expressions and their check summaries. The JSON retains full component tables and individual residuals. `tables/equation_coverage.csv` maps every inventoried manuscript display to its calculation group or to its explicit definition, model-law or analytical scope. A nonzero exact residual or an unmapped tensor identity makes the driver fail; compilation failure also gives a nonzero exit status.

The modules have the following roles:

| Module | Role |
| --- | --- |
| [`verify_all_tensors.py`](verify_all_tensors.py) | Execute the calculation groups, check manuscript-label coverage, save expressions and residuals, and generate the LaTeX/PDF report. |
| [`export_research_tables.py`](export_research_tables.py) | Export component/residual data and readable CSV/LaTeX summary tables from the audit packet and recorded numerical diagnostics. |
| [`build_submission.py`](build_submission.py) | Assemble the manuscript, vector figures and Appendix B code into `paper/submission.zip`. |
| [`tensor_core.py`](tensor_core.py) | Coordinate metric differentiation, connection and curvature construction, contractions, adapted-frame transformations, and exact simplification. |
| [`tensor_geometry_checks.py`](tensor_geometry_checks.py) | General shift, full curvature, planar geometry, conformal and stationary sectors, and representative spacetime examples. |
| [`tensor_additional_checks.py`](tensor_additional_checks.py) | Foliation/projector identities, source compatibility, normal and shell geometry, and related supplementary calculations. |
| [`tensor_flow_checks.py`](tensor_flow_checks.py) | Coordinate changes, flow linearisation, conditional conservation/asymptotic algebra, and the vector Burgers control. |
| [`tensor_coverage_spec.json`](tensor_coverage_spec.json) | Inventory of the manuscript's 182 equation labels, including 165 leaf labels, with roles and verification requirements. |

The calculations start from the metric and differentiate it before imposing field equations or source restrictions. The three-component shift remains an unrestricted function of all four spacetime coordinates in the general sector. Restrictions such as planarity, stationarity, positive Killing norm or a chosen shell gluing are recorded with the corresponding group. Definitions and analytical results are not relabelled as symbolic proofs.

A standard LaTeX installation is needed only to compile the generated PDFs. To compute the results and write LaTeX without compiling it, omit `--pdf`. To rebuild the presentation from saved JSON without recomputing the tensors, use:

```sh
python src/verify_all_tensors.py --render-only --pdf
```

That command also refreshes the CSV/LaTeX exports and writes `calculations/report_render.log`; it is a rendering operation, not a fresh verification run. To export the saved results without recomputing tensors or compiling PDFs, run `python src/export_research_tables.py`. Numerical tables are taken from archived diagnostics; export does not rerun their simulations. The primary command records software versions and source/manuscript hashes in the JSON output. See [`../calculations/README.md`](../calculations/README.md) for the output schema and interpretation of a zero residual.

## Original independent checks

The earlier scripts remain useful controls:

```sh
python src/symbolic_verification.py
python src/verify_zhao_benchmark.py
python src/check_new.py
python src/check_manuscript.py
python src/check_examples.py
```

`geom.py` supplies the original coordinate-curvature utilities. These scripts cover general and restricted shifts, conformal transformations, representative examples and the independent vector Burgers benchmark. Several original scripts print diagnostic results without raising exceptions; inspect their output. The consolidated driver evaluates its own residuals and fails on unsuccessful checks. Original printed equation numbers refer to the earlier manuscript snapshot; current label correspondence is recorded in [`../tables/equation_coverage.csv`](../tables/equation_coverage.csv).

To retain the output of an auxiliary script, redirect it to a new log in `calculations/validation/`, for example:

```sh
python src/check_new.py > calculations/validation/check_new_current.log
```

The consolidated driver manages its own execution log; do not redirect it to the same log file it writes.

## Numerical evolution and PNG figures

```sh
python src/slab_flow.py
python src/figs.py
python src/asym.py
python src/create_figures.py
```

`slab_flow.py` writes `data/slab_flow.json` (approximately 31.5 MB), and `figs.py` reads that dataset. Both figure-generation scripts write PNG files at 300 dpi to `figures/generated/`, leaving the six PNG copies in `figures/` unchanged. The manuscript uses the original vector PDFs in `paper/figs/`. `asym.py` performs the wider-domain comparison using the manuscript coefficient directly. The optional research diagnostic `diagnose_verification.py` writes `numerical_metrics.json` and `wide_asym_metrics.json` to `calculations/validation/`; it is excluded from the submission package. The latest corrected wide-domain run does not constitute a rerun of the separate finite-domain slab dataset.

## Recorded qualifications

The corrected `asym.py` uses the coefficient in the manuscript decay law. The measured wider-domain curvature-to-prediction ratios are approximately 0.970, 0.997, 0.9997 and 0.9999 at flow parameters 10, 100, 1000 and 3000. Finite computational intervals and prescribed superluminal horizon fluxes remain explicit in the manuscript. Numerical evidence is not a nonlinear convergence proof.

Create the submission package with `python src/build_submission.py` after building the current paper. The bundle uses `code/` for the scripts cited in Appendix B, whereas the research repository uses `src/`. It excludes the optional diagnostic script and historical reports.

The original flat-space benchmark uses local code aliases: `f` is the manuscript amplitude psi, `W` is its radial speed V_B, and `a` is the constant angular vector c. The scalar finite-volume solver uses `W` for the positive Killing norm and `rho` for the tortoise coordinate. These local names do not denote relativistic matter or physical-time evolution.
