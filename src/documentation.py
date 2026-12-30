"""Generate the two research guides from the article, run tables and source revision.

The runner calls render() after the tables have closed and before hashing the
asset directory. The row totals in the article guide are read back from disk.
"""
from __future__ import annotations

import platform
from datetime import date as calendar_date
import re
from pathlib import Path

import paths as p
from equations import NUMBERS

URL = "https://github.com/ozsp12/project_wdt_ricciflow"


def _metadata():
    source = (p.MANUSCRIPT / "ricci_flow_routeA.tex").read_text(encoding="utf-8")
    def grab(pattern):
        return re.search(pattern, source).group(1).strip()

    title = grab(r"pdftitle=\{([^}]+)\}")
    author = grab(r"\\newcommand\{\\AuthorName\}\{([^}]+)\}").replace(r"\ ", " ")
    email = grab(r"\\newcommand\{\\AuthorEmail\}\{([^}]+)\}")
    orcid = grab(r"\\newcommand\{\\AuthorORCID\}\{([^}]+)\}")
    date = grab(r"\\date\{([^}]+)\}")
    if date == r"\today":
        today = calendar_date.today()
        date = f"{today.day} {today:%B %Y}"
    figures = re.findall(r"\\includegraphics(?:\[[^]]*\])?\{figs/([^}]+)\}", source)
    coauthor = grab(r"\\newcommand\{\\CoauthorName\}\{([^}]+)\}").replace(r"\ ", " ")
    return title, author, coauthor, email, orcid, date, figures


def _rows(name):
    return p.read_csv(name) if (p.TABLES / name).is_file() else []


def _markdown(headers, entries):
    def row(items):
        return "| " + " | ".join(str(item).replace("|", r"\|") for item in items) + " |"
    return "\n".join([row(headers), row(["---"] * len(headers)), *map(row, entries)])


def _link(path):
    return f"[`{Path(path).name}`]({path})"


def _mapping(figures):
    """Derive equation locators and figure numbering from the current article."""
    rows = []

    def append(item, script, *outputs):
        rows.append([item, _link(f"src/{script}.py"), "<br>".join(
            _link("assets/" + out) for out in outputs)])

    def references(*labels):
        return ", ".join(f"({NUMBERS['eq:' + key]})" for key in labels)

    ledger = _rows("symbolic_checks.csv")
    for script in dict.fromkeys(r["script"] for r in ledger):
        items = [r["manuscript_equation"] for r in ledger if r["script"] == script]
        numbers = dict.fromkeys(n for item in items for n in re.findall(r"\((\d+[a-z]?)\)", item))
        if numbers:
            ordered = sorted(numbers, key=lambda n: (int(n.rstrip("abcdefghijklmnopqrstuvwxyz")), n))
            text = ", ".join(f"({n})" for n in ordered)
            append("Equations " + text, Path(script).stem, "tables/symbolic_checks.csv")

    for subject, labels, script, outputs in [
        ("Stationary geometry", ["Rslab", "chiXc", "kappa", "horizon-curvature"],
         "check_new", ["tables/stationary_identities.csv"]),
        ("Stationary solutions", ["logdiff"], "slab_flow", ["data/slab_flow.json.xz"]),
        ("Subluminal mass and deviation", ["mass", "linear-amplitude"], "slab_flow",
         ["tables/subluminal_flow.csv", "tables/subluminal_summary.csv"]),
        ("Central curvature", ["decay"], "asym", ["tables/curvature_decay.csv"]),
        ("Interior mass and lifetime", ["horizon-balance", "regular-lifetime"], "slab_flow",
         ["tables/superluminal_mass_law.csv", "tables/superluminal_summary.csv"]),
    ]:
        append(f"{subject} {references(*labels)}", script, *outputs)

    plotters = {"analytic_figures.csv": "create_figures", "geometry_maps.csv": "figs_explain",
                "profile_samples.csv": "fig_flow_profiles"}
    by_name = {r["figure"]: (name, script) for name, script in plotters.items() for r in _rows(name)}
    for index, filename in enumerate(figures, 1):
        stem = Path(filename).stem
        if stem in by_name:
            name, script = by_name[stem]
            append(f"Figure {index}", script, "figures/" + filename, "tables/" + name)
    return _markdown(["Manuscript item", "Script in `src/`", "Output in `assets/`"], rows)


def _numerics():
    runs = []
    for label, filename in [
        ("Subluminal profiles", "subluminal_summary.csv"),
        ("Central curvature", "curvature_decay.csv"),
        ("Superluminal interior", "superluminal_summary.csv"),
    ]:
        records = _rows(filename)
        if records:
            values = records[0]
            half = f"{float(values['half_width_Rb']):g}"
            runs.append([label, f"{float(values['v_s']):g}", f"−{half} to +{half}",
                         values["cells"], values.get("samples", len(records))])
    grids = _markdown(["Calculation", "Speed", "Tortoise coordinate in bubble radii",
                       "Cells", "Tabulated times"], runs)
    return rf"""The solver interpolates the seed onto a uniform grid in the tortoise coordinate $X_*$. The finite-volume method uses differences of $\log\mathcal N$ across cell faces. SciPy integrates the resulting stiff system for $\log\mathcal N$ with a backward differentiation formula, a relative tolerance of `{p.RTOL:g}` and an absolute tolerance of `{p.ATOL:g}`. The grid sizes and domains below come from the numerical tables.

{grids}

Both subluminal grids impose zero flux at each end. The larger interval separates the late-time curvature test from the edges of the box used for the profiles. The superluminal calculation imposes the signed logarithmic slopes $2\kappa_-$ and $-2\kappa_+$ at the left and right ends. Subtracting the right trace from the left gives the positive loss rate $2(\kappa_-+\kappa_+)$. The [mass table](assets/tables/superluminal_mass_law.csv) compares the integrated norm with two lines whose slope is the negative of this rate. One starts at the numerical initial integral and tests the time evolution. The other starts at the analytic horizon separation and includes the initial integration error.

The acceptance criteria are fixed in [paths.py](src/paths.py). In units of the bubble radius, the mass-drift limit is `{p.MASS_DRIFT_TOL:g}` and the two interior mass-error limits are `{p.MASS_LAW_TOL:g}` and `{p.CONTINUUM_TOL:g}`, respectively. The relative error limits are `{p.INITIAL_CURVATURE_TOL:g}` for the initial scalar curvature and `{p.DECAY_RATIO_TOL:g}` for the wide-domain comparison. The [evidence guide](assets/README.md) gives the remaining criteria and units."""


def _table_guide():
    def fields(filename):
        rows = _rows(filename)
        return ", ".join(f"`{key}`" for key in rows[0]) if rows else "No rows were recorded."

    notes = {
        "symbolic_checks.csv": (
            "The identifier and source script locate the test. The equation field gives the source label and printed number. "
            "The description and method distinguish exact rational evaluation at specified derivatives from symbolic simplification of a general identity. "
            f"A scalar or tensor equality passes when its residual vanishes exactly, with tolerance `{p.EXACT_TOL}`. "
            "A matrix equality counts once, with its nonzero entries reported on failure."),
        "stationary_identities.csv": (
            "This selection uses the same identifiers, fields and exact criterion as the symbolic ledger. "
            "It covers the stationary reduction, its endpoint and the horizon boundary contribution. "
            "Each identity counts once in the distinct total."),
        "subluminal_flow.csv": (
            r"Each sample gives the excess integral and its signed change from the initial value, "
            r"the interior curvature maximum and the extrema and far-field value of the Killing norm. "
            r"The scaled maximum is $\sqrt{\lambda}\,\sup(\mathcal N-\mathcal N_\infty)/\mathcal M$. "
            r"The ratio divides this value by $\sqrt{\mathcal N_\infty/(4\pi)}$. "
            f"Acceptance requires finite diagnostics, absolute drift at most `{p.MASS_DRIFT_TOL:g}` "
            rf"and the invariant range $[\mathcal N_\infty,1]$ within `{p.BOUND_TOL:g}`. "
            "The amplitude ratio is descriptive because the linear prediction concerns late times."),
        "subluminal_summary.csv": (
            "The initial excess, maximum absolute drift and initial curvature error summarise the profile run. "
            r"The relative maximum error compares the initial curvature with $2Q$ from the finer comoving grid. "
            "The curvature comparison excludes the five outer cells at each edge. "
            f"All sample criteria must hold and the fractional curvature error must be at most `{p.INITIAL_CURVATURE_TOL:g}`. "
            "The percentage column reports the same error in per cent."),
        "curvature_decay.csv": (
            "Each wide-domain sample compares the central scalar curvature with the linear prediction at that time. "
            "The measured value divided by the prediction gives the ratio. Finite diagnostics and an absolute "
            f"departure of this ratio from unity of at most `{p.DECAY_RATIO_TOL:g}` are required. "
            "The maximum curvature and scaled deviation are supplementary diagnostics."),
        "superluminal_mass_law.csv": (
            r"Times are given both in units of $R_b^2$ and as fractions of $\lambda_\star$. "
            "The first line uses the numerical initial mass and the second uses the horizon separation. "
            "Each signed residual subtracts the corresponding line from the integrated norm. "
            "The integral must be positive and finite. The residual magnitudes must lie within "
            f"`{p.MASS_LAW_TOL:g}` and `{p.CONTINUUM_TOL:g}`, respectively."),
        "superluminal_summary.csv": (
            r"The horizon positions and separation have units of $R_b$, the two gravities of $R_b^{-1}$ "
            r"and the extinction parameter of $R_b^2$. The initial intercept offset is the computed "
            "integral minus the horizon separation. The largest absolute residual and analytic discrepancy "
            "are maxima over the stored samples. The row requires both mass tests throughout the run "
            rf"and a root error $|\mathcal N_0(X_+)|$ of at most `{p.ROOT_TOL:g}` for the even profile."),
        "analytic_figures.csv": (
            "The analytic figures test the pulse, characteristic caustic and rigid-wall profile."),
        "geometry_maps.csv": (
            "The light cones and flow maps test the wall parameters, horizon locations and endpoints."),
        "profile_samples.csv": (
            "The comparison panels test the plotted samples, curvature maximum, linear reference and interior time interval."),
        "summary.csv": (
            "Each row names a table and gives its check count, pass count, failure count and collective status. "
            "The summary tolerance is the maximum allowed count of failures per table. A collective pass requires no failures. "
            "The stationary subset shares identifiers with the full ledger."),
    }
    blocks = []
    for name, explanation in notes.items():
        if not (p.TABLES / name).is_file():
            continue
        blocks.append(f"### [{name}](tables/{name})\n\n{explanation}\n\n**Columns**  \n{fields(name)}")
    return "\n\n".join(blocks)


def render(runtime_seconds, commit, overall, total, passed):
    """Write both guides using the completed run, including unsuccessful runs."""
    title, author, coauthor, email, orcid, date, figures = _metadata()
    summary = _rows("summary.csv")
    complete = bool(summary) and all(
        row["status"] == "PASS" and int(row["failed"]) == 0
        and int(row["checks"]) == int(row["passed"]) for row in summary
    )
    verdict = f"**{overall}** · {passed} of {total} distinct checks passed."
    if complete and total > 0 and total == passed and overall == "PASS":
        verdict += " Every recorded check passed."
    statement = (verdict + " The stationary identities also appear in the full symbolic ledger. "
                 "The distinct count includes each shared identifier once.")
    table = _markdown(list(summary[0]), [list(row.values()) for row in summary]) if summary else ""
    revision = (f"[`{commit[:12]}`]({URL}/commit/{commit})" if re.fullmatch("[0-9a-f]{40}", commit)
                else f"`{commit}`")
    python_series = re.search(r"python=([0-9.]+)", (p.ROOT / "environment.yml").read_text(encoding="utf-8"))[1]
    guide = rf"""# {title}

{author} and {coauthor} · [Read the article](manuscript/ricci_flow_routeA.pdf) · [Browse the evidence](assets/README.md)

Lorentzian Ricci flow removes the curvature of a subluminal planar warp-drive wall. For a superluminal wall, Killing horizons obstruct a smooth flat endpoint. For a rigid wall the stationary reduction gives logarithmic diffusion of the Killing norm in a tortoise coordinate. A bounded positive subluminal solution converges uniformly to flat spacetime. In the superluminal case regularity at the two horizons fixes the fluxes and bounds the lifetime of regular flow. The selected interior solution loses its integrated Killing norm at a finite flow parameter. The article also characterises the Ricci-flat shifts that solve the vector Burgers equation.

**Article.** {author} and {coauthor} ({date}). [*{title}*](manuscript/ricci_flow_routeA.pdf). Research manuscript.

**Repository.** {author}. [*{title}*]({URL}). Verification code, numerical solutions and figures. The calculation recorded here uses revision {revision}.

## 2026 research baseline

This repository contains the version 7 research manuscript and its computational evidence. Development conventions are recorded in [AGENTS.md](AGENTS.md). The [2027 research backlog](BACKLOG_2027.md) separates open mathematical problems from the remaining publication steps. The manuscript is a pre-submission draft, and the computational release does not imply journal acceptance.

## Scope

The scripts check tensor identities for the sign-reversed Alcubierre and Natário shifts by symbolic simplification and independent evaluations at exact rational data. They also check the stationary reduction to logarithmic diffusion, compare subluminal decay with its linear prediction and test the superluminal integrated Killing-norm loss law. The finite grids measure selected solutions, while the uniform convergence proof in the article applies to the stated bounded positive class.

Existence for unrestricted Lorentzian data, continuation through the superluminal exterior and evolution of spherical walls remain outside these computations. The article treats chart injectivity and entropy admissibility analytically. Checking a local Jacobian does not establish a global chart.

## Conventions

We set $G=c=1$ and use signature $(-+++)$. Our shift $\beta^i=-\bar\beta^i$ reverses the conventional sign, so the spatial one-forms are $\mathrm dx^i-\beta^i\,\mathrm dt$. The curvature convention in equation ({NUMBERS['eq:curvature-convention']}) is

$$
R^\rho_{{\ \sigma\mu\nu}}=
\partial_\mu\Gamma^\rho_{{\nu\sigma}}-
\partial_\nu\Gamma^\rho_{{\mu\sigma}}+
\Gamma^\rho_{{\mu\eta}}\Gamma^\eta_{{\nu\sigma}}-
\Gamma^\rho_{{\nu\eta}}\Gamma^\eta_{{\mu\sigma}}.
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

{_mapping(figures)}

## Reproduction

Start at the root of a clean Git clone. The [environment specification](environment.yml) requires Python {python_series}.x and pins all four packages. The runner warns about differences from the reference patch release (3.12.16) or package versions and continues with the same acceptance criteria. It records the actual versions in the [run log](assets/logs/run_all.log) and [manifest](assets/manifest.csv). On Windows, run the following commands in Anaconda Prompt.

```shell
conda env create -f environment.yml
conda activate warp-flow
```

On Linux the same Anaconda commands work. Alternatively, with Git and Python {python_series}.x installed, create an isolated environment using the matching interpreter.

```shell
python{python_series} -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run the following command in the activated environment on either platform.

```shell
python run_all.py
```

The symbolic and figure-check tables are expected to reproduce byte for byte in any conforming environment. For byte-for-byte comparisons of `subluminal_flow.csv`, `subluminal_summary.csv`, `curvature_decay.csv`, `superluminal_mass_law.csv`, `superluminal_summary.csv` and `slab_flow.json.xz`, use the recorded interpreter and library builds. Other Python {python_series} builds may produce small floating-point differences. In a comparison of Python 3.12.10 and 3.12.16 on the same host with the pinned libraries, the tables and compressed solution were byte-identical. Both runs met every acceptance criterion and reproduced the article’s numerical results at the quoted precision.

The scripts ran in approximately **{runtime_seconds:.1f} seconds** on Python {platform.python_version()}. Runtime varies with the computer and the numerical libraries. The runner regenerates the evidence in [`assets/`](assets/), updates the guides and prints the overall verdict. A failed check produces a nonzero exit status and is recorded in the [run log](assets/logs/run_all.log). To inspect a distributed run before regenerating it, use `python run_all.py --verify`.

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

{_numerics()}

## Results summary

{statement}

The following table reproduces [summary.csv](assets/tables/summary.csv).

{table}

## Use of artificial intelligence

O. L. Santos-Pereira used the large language models ChatGPT (OpenAI) and Claude (Anthropic) to write and debug the symbolic and numerical verification code, to check mathematical derivations and carry out calculations, to organise the code repository and write its documentation, to check spelling and grammar, and to compose the LaTeX source and render the PDF. O. L. Santos-Pereira reviewed and verified the output. The authors take full responsibility for all content, including every derivation, result and statement, as stated in the manuscript. The models are not authors of this article.

## Licence, citation and contact

The code is distributed under the [Massachusetts Institute of Technology (MIT) licence](LICENSE). The generated data and figures are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

Please cite the article and the repository snapshot used in your work. [CITATION.cff](CITATION.cff) provides the citation metadata in Citation File Format. Contact {author} at [{email}](mailto:{email}). The corresponding author’s Open Researcher and Contributor Identifier (ORCID) is [{orcid}](https://orcid.org/{orcid}).
"""

    evidence = rf"""# Computational evidence and artefact record

This directory contains only the outputs generated by [run_all.py](../run_all.py) and the [source scripts](../src/) for [*{title}*](../manuscript/ricci_flow_routeA.pdf). The code revision is {revision}, as recorded in [manifest.csv](manifest.csv). No file in this directory is edited by hand.

## Recorded outcome

{statement} See [the table summaries](tables/summary.csv) and [the execution log](logs/run_all.log) for the underlying counts and process outcomes.

## Files and units

[`tables/`](tables/) contains the comma-separated values (CSV) files. [`figures/`](figures/) contains each plot in Portable Document Format (PDF) and Portable Network Graphics (PNG). [`data/`](data/) contains the numerical solutions in JavaScript Object Notation (JSON) with XZ compression and a separate checksum of the compressed file. [`logs/`](logs/) contains the console output for each computation and the complete run log.

The numerical tables use the bubble radius $R_b$ as length unit, $R_b^2$ for $\lambda$, $R_b^{{-2}}$ for scalar curvature and $R_b^{{-1}}$ for surface gravity. The integrated norm and excess mass have dimensions of length. The speed is a fraction of the speed of light. The norm, scaled amplitudes and ratios are dimensionless. The wall parameter `sigma_Rb` is the inverse thickness multiplied by the radius. The mesh fields give the number of cells, the positive half-width in bubble radii and, where applicable, the number of saved samples. The solver tolerances control integration separately from the acceptance criteria.

## Reading the tables

A row marked `PASS` satisfies every criterion for that comparison. A `FAIL` row violates at least one criterion. The thresholds in [paths.py](../src/paths.py) are set before integration. A passing numerical row establishes agreement at the specified sample and resolution.

The plotting tables identify the figure, panel and quantity tested. The absolute difference between the plotted or derived value and its reference must be finite and at most `{p.FIGURE_TOL:g}`. The units field distinguishes dimensionless values (`1`), counts, reference lengths and powers of the bubble radius. These comparisons test the consistency of the plots and their inputs.

{_table_guide()}

## Integrity and regeneration

The manifest gives each path, producing script, byte count, generation time in Coordinated Universal Time (UTC), code revision, the versions of Python, NumPy, SciPy, SymPy and Matplotlib used for the run, and the 256-bit Secure Hash Algorithm (SHA-256) digest. From the repository root, check the distributed record with

```shell
python run_all.py --verify
```

For a manual check, hash each file as raw bytes and compare the digest with [manifest.csv](manifest.csv). The manifest has a self-entry. For that entry alone, substitute 64 copies of the character `0` for its own digest before hashing, leaving the other bytes and line endings unchanged. The independent [archive checksum](data/slab_flow.json.xz.sha256) applies to [the compressed solution file](data/slab_flow.json.xz).

To regenerate the record, follow the [environment instructions](../README.md#reproduction) and run `python run_all.py` at the repository root. The new manifest identifies the revision used for that run. Execution times and timestamps can change on each regeneration.
"""
    for folder, contents in [(p.ROOT, guide), (p.ASSETS, evidence)]:
        (folder / "README.md").write_text(contents, encoding="utf-8", newline="\n")

