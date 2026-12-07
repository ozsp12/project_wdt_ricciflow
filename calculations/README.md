# Tensor calculations

This directory contains the computational companion to the manuscript. Tensor-component displays and mathematical derivation reports belong here, including their LaTeX and PDF versions. They are calculation records, not illustrations for `figures/`.

## Reproduce the report

Run from the repository root:

```sh
python -m pip install -r requirements.txt
python src/verify_all_tensors.py --pdf
```

Python recomputes the tensor quantities and residuals, then generates LaTeX. The `--pdf` option compiles that source twice with `pdflatex`, which must be installed with the declared LaTeX packages. Omit `--pdf` to generate the non-PDF outputs without a TeX installation. A notebook is optional; the command and saved files provide the reproducible record.

## Outputs

| File | Purpose |
| --- | --- |
| [`tensor_calculations.pdf`](tensor_calculations.pdf) | Human-readable component expressions, assumptions, exact-check summaries, and manuscript coverage index. |
| [`tensor_calculations.tex`](tensor_calculations.tex) | Complete generated LaTeX source for the calculation report. |
| [`tensor_results.json`](tensor_results.json) | Complete expression tables, individual residuals, calculation assumptions, coverage records, software versions, and source/manuscript hashes. |
| [`summary.json`](summary.json) | Evaluated group and residual counts, failed groups, unmapped tensor labels, and elapsed time. |
| [`coverage.csv`](coverage.csv) | Manuscript label, printed number, section, role, check groups and verification scope for each inventoried display. |
| [`verification_run.log`](verification_run.log) | Console record of a fresh calculation run. |
| [`validation/`](validation/) | Archived auxiliary-script logs and numerical diagnostic reports. |

The printed report uses forty lower-index-symmetric connection slots, twenty algebraically independent Riemann components and ten independent entries of each symmetric Ricci and Einstein tensor. The JSON includes all 64 coordinate connection entries, all 256 adapted-frame Riemann entries, and full Ricci/Einstein component tables, including zeros and symmetry-related entries. The raw coordinate curvature symmetries and algebraic Bianchi identities are checked before the full frame table is reconstructed. Other groups expose the planar, extrinsic, source, flow, conformal, stationary, chart, example and junction calculations.

Each JSON group has a stable identifier, addressed manuscript labels, stated assumptions, computed expressions, named residuals and an evaluated status. Expressions include a textual form and a SymPy structural representation; the display entries also include LaTeX. Residual records preserve the simplified expression and whether it vanishes exactly. A residual count counts evaluated components, not independent physical statements. The CSV is kept beside the report because it indexes verification rather than tabulating a physical simulation.

## Scope of verification

The coverage inventory includes 182 labels and 165 leaf labels. Parent subequation groups, metric definitions, model laws and analytical/domain statements are distinguished from exact component or differential identities. A zero residual certifies the stated identity under its calculation assumptions. It does not establish global Lorentzian existence or uniqueness, nonlinear convergence, global chart injectivity, entropy admissibility, boundary decay, or a horizon-flux prescription. The numerical qualifications in `validation/` remain separate from exact symbolic residuals.

The driver returns a nonzero exit status if a computed exact residual is nonzero or a displayed tensor calculation is not mapped. The inventory must be updated when manuscript labels change. Inspect `summary.json`, `coverage.csv` and the group assumptions when assessing a run; a stored PDF alone does not demonstrate that it was regenerated from later source changes.

To rebuild only the presentation from saved results:

```sh
python src/verify_all_tensors.py --render-only --pdf
```

This produces `report_render.log` and does not recompute or renew the verification evidence. The main calculation command writes its own log, so it should not be redirected to that same file.
