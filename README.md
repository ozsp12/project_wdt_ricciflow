# Ricci Flow and Burgers Dynamics in Alcubierre Warp Geometry

Research repository for the study of Ricci flow, the Alcubierre metric, and scalar and vector Burgers equations. The project combines a pedagogical manuscript, exact tensor calculations, stationary planar-flow simulations, and reproducible research outputs. Physical coordinate time `t` and the auxiliary Ricci-flow parameter `lambda` are independent variables throughout the calculations.

## Current manuscript

**Osvaldo L. Santos-Pereira — Ricci Flow and Burgers Dynamics in Alcubierre Warp Geometry: A Pedagogical Study.**

[Manuscript PDF](paper/ricci_flow_alcubierre.pdf) · [LaTeX source](paper/ricci_flow_alcubierre.tex) · [Bibliography](paper/references.bib) · [Revision report](paper/revision_report.md)

The manuscript treats the smooth planar vacuum sector, conformal closure, stationary subluminal and superluminal walls, and the full three-component shift sector. Numerical qualifications and outstanding caption and convention issues remain explicit in the revision report. In particular, numerical evidence is distinguished from a nonlinear convergence proof, and the superluminal interior calculation uses a prescribed horizon-flux condition.

## Repository structure

The output directories are directly at the repository root. Calculation reports have their own directory, even when their pages contain rendered mathematical displays.

| Location | Contents |
| --- | --- |
| [`src/`](src/) | Tensor-calculus engine, exact verification modules, numerical solvers, and figure-generation scripts. |
| [`figures/`](figures/) | The six canonical manuscript illustrations as 300 dpi PNG files; regenerated PNGs go to `figures/generated/`. |
| [`data/`](data/) | Machine-readable tensor components and exact residuals as CSV, plus generated simulation datasets. |
| [`tables/`](tables/) | Verification and coverage summaries, numerical diagnostic tables, CSV/LaTeX exports, and a compiled table collection. |
| [`calculations/`](calculations/) | Detailed LaTeX/PDF calculation reports, complete JSON audit records, source hashes, and execution logs. |
| [`calculations/validation/`](calculations/validation/) | Archived verification logs, numerical diagnostics, and earlier validation reports. |
| [`paper/`](paper/) | Current manuscript PDF, complete LaTeX source, bibliography, and revision notes. |

All project documentation and source-code comments are maintained in English. This follows the Krasnikov project convention: detailed reports in `calculations/`, machine-readable components in `data/`, readable summaries in `tables/`, and PNG illustrations in `figures/`.

## Reproduce the tensor calculations

Install the Python dependencies and run the report generator from the repository root:

```sh
python -m pip install -r requirements.txt
python src/verify_all_tensors.py --pdf
```

The command recomputes the tensor checks and exports the component data and summary tables automatically. The `--pdf` option compiles both the detailed calculation report and the table collection; it requires a standard LaTeX installation with `pdflatex` and the declared packages. Without that option, Python writes the LaTeX, JSON, CSV, summary, and execution log without compiling PDFs. No Jupyter installation is required. A notebook can later import the same calculation functions for interactive exploration.

[Calculation PDF](calculations/tensor_calculations.pdf) · [Generated LaTeX](calculations/tensor_calculations.tex) · [Full tensor results](calculations/tensor_results.json) · [Equation coverage](tables/equation_coverage.csv) · [Run summary](calculations/summary.json) · [Execution log](calculations/verification_run.log)

[Verification table](tables/verification_summary.csv) · [Coverage summary](tables/coverage_summary.csv) · [Numerical diagnostics](tables/numerical_diagnostics.csv) · [Asymptotic comparison](tables/asymptotic_comparison.csv) · [Tables PDF](tables/results_tables.pdf) · [Tensor components CSV](data/tensor_components.csv) · [Residuals CSV](data/tensor_residuals.csv)

The numerical tables export archived diagnostics from `calculations/validation/`; exporting them does not rerun the simulations. The asymptotic comparison labels the original finite domain and wider-domain calculation separately, including the boundary-affected late-flow ratio. The parameter `lambda` is the Ricci-flow parameter, not physical time.

The report exposes the component expressions as well as their residuals: forty lower-index-symmetric Christoffel slots, twenty algebraically independent Riemann components, and ten independent components of each symmetric Ricci and Einstein tensor, followed by the supplementary geometric, source, flow, chart and junction calculations. The JSON additionally contains complete component tables, including symmetry-related entries. Each calculation group records its assumptions and the manuscript labels it addresses. The driver returns a nonzero exit code if an exact residual is nonzero or a displayed tensor calculation lacks a mapped certificate.

The coverage inventory contains 182 equation labels, including 165 leaf labels. These counts are not counts of independent theorems. Definitions, physical model laws, domain assumptions and analytical statements are identified separately: symbolic residuals do not prove global flow existence, uniqueness, nonlinear convergence, chart injectivity, entropy admissibility or a boundary prescription. The generated summary and coverage files record the evaluated status of a particular run.

The implementation is split between the [coordinate tensor engine](src/tensor_core.py), [geometric checks](src/tensor_geometry_checks.py), [foliation, matter and junction checks](src/tensor_additional_checks.py), and [flow and benchmark checks](src/tensor_flow_checks.py). See [the source guide](src/README.md) and [the calculation guide](calculations/README.md) for reproduction details and output conventions.

## Numerical evolution and figures

The numerical workflow and the original auxiliary checks are documented in [`src/README.md`](src/README.md). Simulation data go to `data/`, numerical diagnostic records go to `calculations/validation/`, and both figure generators write PNG files at 300 dpi to `figures/generated/`. The six canonical figures used by the paper remain in `figures/`.

The supplied `asym.py` retains its documented comparison-prefactor issue. The supplementary diagnostic evaluates the manuscript coefficient separately. The finite computational intervals, conditional superluminal fluxes, and caption qualifications are described in the [numerical verification report](calculations/validation/VERIFICATION_REPORT_2026-12-07.md).

## Building the paper

A standard LaTeX installation with pdfLaTeX, BibTeX, and the packages declared in the source is required. Run these commands from the repository root:

```sh
cd paper
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
bibtex ricci_flow_alcubierre
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
```

The manuscript reads its PNG illustrations from `../figures/`.

## About the author

**Dr. Osvaldo L. Santos-Pereira**

Physics Institute, Universidade Federal do Rio de Janeiro (UFRJ), Rio de Janeiro, Brazil.

<a href="mailto:olsp@if.ufrj.br">✉</a> **E-mail:** [olsp@if.ufrj.br](mailto:olsp@if.ufrj.br)  
<a href="https://ozsp12.github.io/">🌐</a> **Academic website:** [https://ozsp12.github.io/](https://ozsp12.github.io/)  
<a href="http://lattes.cnpq.br/6730251976463283">🎓</a> **Lattes CV:** [http://lattes.cnpq.br/6730251976463283](http://lattes.cnpq.br/6730251976463283)  
<a href="https://orcid.org/0000-0003-2231-517X"><img src="https://cdn.simpleicons.org/orcid/A6CE39" height="22" alt="ORCID" align="absmiddle"></a> **ORCID:** [https://orcid.org/0000-0003-2231-517X](https://orcid.org/0000-0003-2231-517X)  
<a href="https://scholar.google.com/citations?user=HIZp0X8AAAAJ&amp;hl=en"><img src="https://cdn.simpleicons.org/googlescholar/4285F4" height="22" alt="Google Scholar" align="absmiddle"></a> **Google Scholar:** [https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en](https://scholar.google.com/citations?user=HIZp0X8AAAAJ&hl=en)  
<a href="https://www.researchgate.net/profile/Osvaldo-Santos-Pereira"><img src="https://cdn.simpleicons.org/researchgate/00CCBB" height="22" alt="ResearchGate" align="absmiddle"></a> **ResearchGate:** [https://www.researchgate.net/profile/Osvaldo-Santos-Pereira](https://www.researchgate.net/profile/Osvaldo-Santos-Pereira)  
<a href="https://github.com/ozsp12"><img src="https://cdn.simpleicons.org/github/888888" height="22" alt="GitHub" align="absmiddle"></a> **GitHub:** [https://github.com/ozsp12](https://github.com/ozsp12)  
<a href="https://br.linkedin.com/in/ozsp12">in</a> **LinkedIn:** [https://br.linkedin.com/in/ozsp12](https://br.linkedin.com/in/ozsp12)  
<a href="https://substack.com/@olsp1982"><img src="https://cdn.simpleicons.org/substack/FF6719" height="22" alt="Substack" align="absmiddle"></a> **Substack:** [https://substack.com/@olsp1982](https://substack.com/@olsp1982)  
<a href="https://medium.com/@ozsp12"><img src="https://cdn.simpleicons.org/medium/888888" height="22" alt="Medium" align="absmiddle"></a> **Medium:** [https://medium.com/@ozsp12](https://medium.com/@ozsp12)  
<a href="https://www.youtube.com/@ozlsp12"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Education):** [https://www.youtube.com/@ozlsp12](https://www.youtube.com/@ozlsp12)  
<a href="https://www.youtube.com/@olsp1982"><img src="https://cdn.simpleicons.org/youtube/FF0000" height="22" alt="YouTube" align="absmiddle"></a> **YouTube (Research):** [https://www.youtube.com/@olsp1982](https://www.youtube.com/@olsp1982)  
<a href="https://x.com/ozsp12"><img src="https://cdn.simpleicons.org/x/888888" height="22" alt="X" align="absmiddle"></a> **X:** [https://x.com/ozsp12](https://x.com/ozsp12)
