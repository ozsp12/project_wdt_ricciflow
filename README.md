# Lorentzian Ricci Flow of Warp-Drive Walls: Logarithmic Diffusion, Killing Horizons and the Dissolution of the Warp

Osvaldo L. Santos-Pereira and Marcelo B. Ribeiro · [Read the article](manuscript/ricci_flow_routeA.pdf) · [Browse the evidence](assets/README.md)

Lorentzian Ricci flow removes the curvature of a subluminal planar warp-drive wall. For a superluminal wall, Killing horizons obstruct a smooth flat endpoint. For a rigid wall the stationary reduction gives logarithmic diffusion of the Killing norm in a tortoise coordinate. A bounded positive subluminal solution converges uniformly to flat spacetime. In the superluminal case regularity at the two horizons fixes the fluxes and bounds the lifetime of regular flow. The selected interior solution loses its integrated Killing norm at a finite flow parameter. The article also characterises the Ricci-flat shifts that solve the vector Burgers equation.

**Article.** Osvaldo L. Santos-Pereira and Marcelo B. Ribeiro (2 January 2027). [*Lorentzian Ricci Flow of Warp-Drive Walls: Logarithmic Diffusion, Killing Horizons and the Dissolution of the Warp*](manuscript/ricci_flow_routeA.pdf). Research manuscript.

**Repository.** Osvaldo L. Santos-Pereira. [*Lorentzian Ricci Flow of Warp-Drive Walls: Logarithmic Diffusion, Killing Horizons and the Dissolution of the Warp*](https://github.com/ozsp12/project_wdt_ricciflow). Verification code, numerical solutions and figures. The calculation recorded here uses revision [`40eef9215a84`](https://github.com/ozsp12/project_wdt_ricciflow/commit/40eef9215a84bc7f7a5f1b8d703cb0f7210b3b07).

## 2026 research baseline

This repository contains the version 7 research manuscript and its computational evidence. Development conventions are recorded in [AGENTS.md](AGENTS.md). The [2027 research backlog](BACKLOG_2027.md) separates open mathematical problems from the remaining publication steps. The manuscript is a pre-submission draft, and the computational release does not imply journal acceptance.

## Scope

The scripts check tensor identities for the sign-reversed Alcubierre and Natário shifts by symbolic simplification and independent evaluations at exact rational data. They also check the stationary reduction to logarithmic diffusion, compare subluminal decay with its linear prediction and test the superluminal integrated Killing-norm loss law. The finite grids measure selected solutions, while the uniform convergence proof in the article applies to the stated bounded positive class.

Existence for unrestricted Lorentzian data, continuation through the superluminal exterior and evolution of spherical walls remain outside these computations. The article treats chart injectivity and entropy admissibility analytically. Checking a local Jacobian does not establish a global chart.

## Conventions

We set $G=c=1$ and use signature $(-+++)$. Our shift $\beta^i=-\bar\beta^i$ reverses the conventional sign, so the spatial one-forms are $\mathrm dx^i-\beta^i\,\mathrm dt$. The curvature convention in equation (2) is

$$
R^\rho_{\ \sigma\mu\nu}=
\partial_\mu\Gamma^\rho_{\nu\sigma}-
\partial_\nu\Gamma^\rho_{\mu\sigma}+
\Gamma^\rho_{\mu\eta}\Gamma^\eta_{\nu\sigma}-
\Gamma^\rho_{\nu\eta}\Gamma^\eta_{\mu\sigma}.
$$

The auxiliary flow parameter $\lambda$ has dimensions of length squared. The scalar $\mathcal N=-g(\mathcal T,\mathcal T)$ is positive where the comoving Killing field $\mathcal T$ is timelike.

## Repository layout

```text
.
├── README.md
├── AGENTS.md
├── BACKLOG_2027.md
├── LICENSE
├── CITATION.cff
├── run_all.py
├── environment.yml
├── requirements.txt
├── src/
├── assets/
│   ├── tables/
│   ├── figures/
│   ├── data/
│   └── logs/
└── manuscript/
    └── figs/
```

[`src/`](src/) contains the calculations, figure generation and reporting code. [`assets/`](assets/) records the generated tables, plots, compressed solutions, execution logs and checksums. [`manuscript/`](manuscript/) contains the LaTeX source, bibliography, figure copies and article in Portable Document Format (PDF).

## From the article to the calculations

The following links use the equation numbering of this manuscript and the figures in source order. Each comma-separated values (CSV) table reports the relevant comparison or exact identity.

| Manuscript item | Script in `src/` | Output in `assets/` |
| --- | --- | --- |
| Equations (53), (56), (57c), (60), (70), (75), (83), (94a), (96), (154), (161), (165), (173a), (174), (176a), (178), (180a), (181a), (182) | [`symbolic_verification.py`](src/symbolic_verification.py) | [`symbolic_checks.csv`](assets/tables/symbolic_checks.csv) |
| Equations (70), (71), (83), (92), (94a), (96), (154), (157a), (187), (193) | [`check_manuscript.py`](src/check_manuscript.py) | [`symbolic_checks.csv`](assets/tables/symbolic_checks.csv) |
| Equations (74), (89b), (102a), (103a), (107), (108a), (109a), (116a), (128a), (129a), (130), (132), (136), (137), (138), (140), (141), (142), (143a), (144), (145a), (148a) | [`check_new.py`](src/check_new.py) | [`symbolic_checks.csv`](assets/tables/symbolic_checks.csv) |
| Stationary geometry (103a), (107), (137), (142) | [`check_new.py`](src/check_new.py) | [`stationary_identities.csv`](assets/tables/stationary_identities.csv) |
| Stationary solutions (106a) | [`slab_flow.py`](src/slab_flow.py) | [`slab_flow.json.xz`](assets/data/slab_flow.json.xz) |
| Subluminal mass and deviation (114), (133) | [`slab_flow.py`](src/slab_flow.py) | [`subluminal_flow.csv`](assets/tables/subluminal_flow.csv)<br>[`subluminal_summary.csv`](assets/tables/subluminal_summary.csv) |
| Central curvature (118) | [`asym.py`](src/asym.py) | [`curvature_decay.csv`](assets/tables/curvature_decay.csv) |
| Interior mass and lifetime (138), (139) | [`slab_flow.py`](src/slab_flow.py) | [`superluminal_mass_law.csv`](assets/tables/superluminal_mass_law.csv)<br>[`superluminal_summary.csv`](assets/tables/superluminal_summary.csv) |
| Figure 1 | [`create_figures.py`](src/create_figures.py) | [`characteristics.pdf`](assets/figures/characteristics.pdf)<br>[`analytic_figures.csv`](assets/tables/analytic_figures.csv) |
| Figure 2 | [`create_figures.py`](src/create_figures.py) | [`rigid_wall.pdf`](assets/figures/rigid_wall.pdf)<br>[`analytic_figures.csv`](assets/tables/analytic_figures.csv) |
| Figure 3 | [`figs_explain.py`](src/figs_explain.py) | [`fig_cones_killing_norm.pdf`](assets/figures/fig_cones_killing_norm.pdf)<br>[`geometry_maps.csv`](assets/tables/geometry_maps.csv) |
| Figure 4 | [`figs_explain.py`](src/figs_explain.py) | [`fig_flow_maps.pdf`](assets/figures/fig_flow_maps.pdf)<br>[`geometry_maps.csv`](assets/tables/geometry_maps.csv) |
| Figure 5 | [`fig_flow_profiles.py`](src/fig_flow_profiles.py) | [`fig_flow_profiles.pdf`](assets/figures/fig_flow_profiles.pdf)<br>[`profile_samples.csv`](assets/tables/profile_samples.csv) |

## Reproduction

Start at the root of a clean Git clone. The [environment specification](environment.yml) requires Python 3.12.x and pins all four packages. The runner warns about differences from the reference patch release (3.12.16) or package versions and continues with the same acceptance criteria. It records the actual versions in the [run log](assets/logs/run_all.log) and [manifest](assets/manifest.csv). On Windows, run the following commands in Anaconda Prompt.

```shell
conda env create -f environment.yml
conda activate warp-flow
```

On Linux the same Anaconda commands work. Alternatively, with Git and Python 3.12.x installed, create an isolated environment using the matching interpreter.

```shell
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run the following command in the activated environment on either platform.

```shell
python run_all.py
```

The symbolic and figure-check tables are expected to reproduce byte for byte in any conforming environment. For byte-for-byte comparisons of `subluminal_flow.csv`, `subluminal_summary.csv`, `curvature_decay.csv`, `superluminal_mass_law.csv`, `superluminal_summary.csv` and `slab_flow.json.xz`, use the recorded interpreter and library builds. Other Python 3.12 builds may produce small floating-point differences. In a comparison of Python 3.12.10 and 3.12.16 on the same host with the pinned libraries, the tables and compressed solution were byte-identical. Both runs met every acceptance criterion and reproduced the article’s numerical results at the quoted precision.

The scripts ran in approximately **51.3 seconds** on Python 3.12.16. Runtime varies with the computer and the numerical libraries. The runner regenerates the evidence in [`assets/`](assets/), updates the guides and prints the overall verdict. A failed check produces a nonzero exit status and is recorded in the [run log](assets/logs/run_all.log). To inspect a distributed run before regenerating it, use `python run_all.py --verify`.

## Manuscript build

From the repository root, change to `manuscript/` and run the following with a TeX distribution containing the packages in the preamble and the `unsrtnat` bibliography style.

```shell
cd manuscript
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_routeA.tex
bibtex ricci_flow_routeA
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_routeA.tex
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_routeA.tex
```

The manuscript figures are generated by the runner and copied into `manuscript/figs/` for standalone typesetting. After an equation renumbering, run `python src/equations.py` from the repository root after compiling and rerun the checks.

## Numerical methods

The solver interpolates the seed onto a uniform grid in the tortoise coordinate $X_*$. The finite-volume method uses differences of $\log\mathcal N$ across cell faces. SciPy integrates the resulting stiff system for $\log\mathcal N$ with a backward differentiation formula, a relative tolerance of `1e-09` and an absolute tolerance of `1e-10`. The grid sizes and domains below come from the numerical tables.

| Calculation | Speed | Tortoise coordinate in bubble radii | Cells | Tabulated times |
| --- | --- | --- | --- | --- |
| Subluminal profiles | 0.5 | −45 to +45 | 9001 | 121 |
| Central curvature | 0.5 | −380 to +380 | 38001 | 4 |
| Superluminal interior | 2 | −3 to +3 | 2401 | 60 |

Both subluminal grids impose zero flux at each end. The larger interval separates the late-time curvature test from the edges of the box used for the profiles. The superluminal calculation imposes the signed logarithmic slopes $2\kappa_-$ and $-2\kappa_+$ at the left and right ends. Subtracting the right trace from the left gives the positive loss rate $2(\kappa_-+\kappa_+)$. The [mass table](assets/tables/superluminal_mass_law.csv) compares the integrated norm with two lines whose slope is the negative of this rate. One starts at the numerical initial integral and tests the time evolution. The other starts at the analytic horizon separation and includes the initial integration error.

The acceptance criteria are fixed in [paths.py](src/paths.py). In units of the bubble radius, the mass-drift limit is `1e-07` and the two interior mass-error limits are `1e-07` and `0.0001`, respectively. The relative error limits are `0.005` for the initial scalar curvature and `0.05` for the wide-domain comparison. The [evidence guide](assets/README.md) gives the remaining criteria and units.

## Results summary

**PASS** · 312 of 312 distinct checks passed. Every recorded check passed. The stationary identities also appear in the full symbolic ledger. The distinct count includes each shared identifier once.

The following table reproduces [summary.csv](assets/tables/summary.csv).

| table | checks | passed | failed | status | tolerance |
| --- | --- | --- | --- | --- | --- |
| symbolic_checks.csv | 93 | 93 | 0 | PASS | 0 |
| stationary_identities.csv | 26 | 26 | 0 | PASS | 0 |
| subluminal_flow.csv | 121 | 121 | 0 | PASS | 0 |
| subluminal_summary.csv | 1 | 1 | 0 | PASS | 0 |
| superluminal_mass_law.csv | 60 | 60 | 0 | PASS | 0 |
| superluminal_summary.csv | 1 | 1 | 0 | PASS | 0 |
| curvature_decay.csv | 4 | 4 | 0 | PASS | 0 |
| analytic_figures.csv | 7 | 7 | 0 | PASS | 0 |
| geometry_maps.csv | 13 | 13 | 0 | PASS | 0 |
| profile_samples.csv | 12 | 12 | 0 | PASS | 0 |

## Use of artificial intelligence

O. L. Santos-Pereira used the large language models ChatGPT (OpenAI) and Claude (Anthropic) to write and debug the symbolic and numerical verification code, to check mathematical derivations and carry out calculations, to organise the code repository and write its documentation, to check spelling and grammar, and to compose the LaTeX source and render the PDF. O. L. Santos-Pereira reviewed and verified the output. The authors take full responsibility for all content, including every derivation, result and statement, as stated in the manuscript. The models are not authors of this article.

## Licence, citation and contact

The code is distributed under the [Massachusetts Institute of Technology (MIT) licence](LICENSE). The generated data and figures are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

Please cite the article and the repository snapshot used in your work. [CITATION.cff](CITATION.cff) provides the citation metadata in Citation File Format. Contact Osvaldo L. Santos-Pereira at [olsp@if.ufrj.br](mailto:olsp@if.ufrj.br). The corresponding author’s Open Researcher and Contributor Identifier (ORCID) is [0000-0003-2231-517X](https://orcid.org/0000-0003-2231-517X).
