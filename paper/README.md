# Manuscript and submission package

[Current PDF](ricci_flow_alcubierre.pdf) · [LaTeX source](ricci_flow_alcubierre.tex) · [Bibliography](references.bib) · [Submission ZIP](submission.zip)

The corrected manuscript uses the six original vector PDF illustrations in [`figs/`](figs/). PNG copies remain in the repository's root-level `figures/` directory. The captions, Cartan discussion, notation and numerical wording are corrected in the manuscript itself. The abstract retains its qualification of the bounded stationary reduction and the prescribed horizon fluxes.

Build the paper from this directory with pdfLaTeX, BibTeX, and two further pdfLaTeX passes:

```sh
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
bibtex ricci_flow_alcubierre
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
pdflatex -interaction=nonstopmode -halt-on-error ricci_flow_alcubierre.tex
```

After building the current paper, run this command from the repository root:

```sh
python src/build_submission.py
```

The generated `submission.zip` contains the current manuscript source and PDF, bibliography and compiled bibliography, vector figures in `figs/`, the Appendix B scripts in `code/`, Python requirements, a file manifest and build instructions. The manuscript's `code/` paths describe this submission layout; the research repository keeps its Python sources in `src/`.

The package excludes `diagnose_verification.py`, `VERIFICATION_REPORT_2026-12-07.md`, revision history and old logs. Those research records remain outside the package. The corrected wide-domain asymptotic comparison has been rerun; the separate finite-domain slab metrics retain their recorded run. The [historical integration record](revision_report.md) is retained only for repository provenance.
