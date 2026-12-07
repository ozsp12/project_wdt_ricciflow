# Ricci Flow and Burgers Dynamics in Alcubierre Warp Geometry

Research repository for the study of Ricci flow, the Alcubierre metric, and scalar and vector Burgers equations. The project combines a pedagogical manuscript, symbolic curvature calculations, stationary planar-flow simulations, and reproducible research assets.

The physical coordinate time `t` and the auxiliary Ricci-flow parameter `lambda` are treated as independent variables. The current manuscript discusses the planar vacuum sector, conformal closure, stationary subluminal and superluminal walls, and the full three-component shift sector.

## Current manuscript

**Osvaldo L. Santos-Pereira — Ricci Flow and Burgers Dynamics in Alcubierre Warp Geometry: A Pedagogical Study.**

[Read the current PDF](paper/ricci_flow_alcubierre.pdf) · [LaTeX source](paper/ricci_flow_alcubierre.tex) · [Bibliography](paper/references.bib)

The current draft has 41 pages. Its mathematical scope, verification results, numerical qualifications, and outstanding caption and convention issues are recorded in the [revision report](paper/revision_report.md). Numerical evidence is distinguished from a nonlinear convergence proof; the superluminal interior evolution depends on the stated horizon-flux prescription.

## Repository structure

| Location | Contents |
| --- | --- |
| [`src/`](src/) | Python calculations, symbolic checks, numerical solvers, and figure-generation scripts. |
| [`assets/figures/`](assets/figures/) | The six figures used by the current manuscript. Regenerated figures are written to `assets/figures/generated/`. |
| [`assets/test_results/`](assets/test_results/) | Executed verification logs, numerical diagnostics, and validation reports. |
| [`assets/data/`](assets/data/) | Generated simulation data. Large intermediate files are regenerated locally. |
| [`assets/tables/`](assets/tables/) | Tables and tabulated results for future analyses. |
| [`paper/`](paper/) | The current manuscript PDF, complete LaTeX source, bibliography, and revision report. |

All project documentation and source-code comments are maintained in English.

## Running the calculations

Install the Python dependencies from the repository root:

```sh
python -m pip install -r requirements.txt
```

Run the principal exact checks:

```sh
python src/symbolic_verification.py
python src/verify_zhao_benchmark.py
python src/check_new.py
python src/check_manuscript.py
```

See [the source guide](src/README.md) for the numerical workflow, output paths, and the known comparison-prefactor issue in the supplied `asym.py` script. Archived results are included in [`assets/test_results/`](assets/test_results/).

## Building the paper

A standard LaTeX installation with pdfLaTeX, BibTeX, and the packages declared in the source is required. Run these commands from the repository root:

```sh
cd paper
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
bibtex ricci_flow_alcubierre
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
```

The source reads its figures from `../assets/figures/`.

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
