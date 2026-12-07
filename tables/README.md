# Tables

This directory contains the readable summaries of the calculation audit and recorded numerical diagnostics, following the Krasnikov project organisation. Detailed component derivations remain in [`../calculations/`](../calculations/); machine-readable component and residual records are in [`../data/`](../data/).

| CSV | Contents |
| --- | --- |
| [`verification_summary.csv`](verification_summary.csv) | The 28 calculation groups, stable identifiers, scalar residual counts, failed residuals, and evaluated status. |
| [`equation_coverage.csv`](equation_coverage.csv) | The 182 inventoried manuscript labels, printed equation numbers, sections, verification scope, and mapped checks. |
| [`coverage_summary.csv`](coverage_summary.csv) | Counts by coverage status, distinguishing exact identities, definitions, model laws, domain/analysis, and parent groups. |
| [`numerical_diagnostics.csv`](numerical_diagnostics.csv) | Scalar metrics exported from the archived numerical diagnostics, with provenance and qualifications. |
| [`asymptotic_comparison.csv`](asymptotic_comparison.csv) | Recorded finite-domain and corrected wider-domain decay comparisons, explicitly separated by case and flow parameter. |

The typeset collection is [`results_tables.pdf`](results_tables.pdf), with standalone source [`results_tables.tex`](results_tables.tex). It includes four input-ready LaTeX tables: [`verification_summary.tex`](verification_summary.tex), [`coverage_summary.tex`](coverage_summary.tex), [`numerical_diagnostics.tex`](numerical_diagnostics.tex), and [`asymptotic_comparison.tex`](asymptotic_comparison.tex). The full equation-label index also appears in the detailed tensor report.

Run from the repository root:

```sh
python src/verify_all_tensors.py --pdf
```

This recomputes the tensor checks, exports the tables and component data, and compiles both the detailed calculation report and table collection. To export existing results without recomputation or PDF compilation, run:

```sh
python src/export_research_tables.py
```

The numerical tables read the recorded JSON diagnostics in `calculations/validation/`; neither command above reruns those simulations. The wider-domain comparison has been rerun with the corrected `asym.py`; the finite-domain metrics retain their recorded slab run. In the asymptotic comparison, `lambda` is the auxiliary Ricci-flow parameter, not physical time. The original finite-domain late-flow ratio is boundary-affected and must be distinguished from the wider-domain result. Relative errors are fractions unless explicitly stated otherwise. Prescribed superluminal horizon fluxes and finite computational domains retain the qualifications stated in the [current manuscript](../paper/ricci_flow_alcubierre.tex).

A passing residual verifies an identity under its group assumptions. Counts of checks or equation labels do not count independent theorems and do not establish global existence, uniqueness, nonlinear convergence, chart injectivity, or boundary prescriptions.
