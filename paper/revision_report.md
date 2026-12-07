# Current source correction and historical integration record

The corrected manuscript incorporates the author's caption, Cartan, notation and Appendix B revisions at their source. The asymptotic comparison script now uses the manuscript coefficient and has been rerun on the wider domain. The manuscript uses the original vector PDFs in `paper/figs/`; the PNG copies remain in the root-level `figures/` directory.

The record below is preserved as a historical account of the preceding integration. Its statements about unchanged captions, outstanding convention issues, the old comparison coefficient and PNG manuscript inputs are superseded. It is excluded from the journal submission package, as are the optional diagnostic script and the historical verification report.

---

# Historical manuscript integration report

This record describes the earlier manuscript integration. The repository now uses PNG figures in `figures/`; the complete current tensor calculations, exact residuals and coverage are in `calculations/`. The prior notes about supplied PDF figures refer to that historical input format, rather than the current repository layout.

---

# Integration change log: revision of the 6 December 2026 edition

The filename records the UTC build date, 7 December 2026.

The locations below use the integrated manuscript's section labels and the first
words of the affected paragraph. The supplied displays, hypotheses, conclusions,
figure files and captions are preserved; printed cross-references are converted
to labels. Necessary qualifications are given in nearby prose and the verification
appendix. Build results and unresolved issues are recorded separately rather than
inferred from the preceding revision's page count.

## Task 1. Insert the supplied material

Section 5, “Planar curvature, Burgers dynamics, and local Minkowski charts”
(`sec:planar`), gains the subsection “Curvature from Cartan's structure equations”
(`sec:cartan`; “The coordinate calculation behind”). It follows the transverse
Einstein components and their explanatory sentence, before geodesic deviation.
The supplied coframe, connection and curvature calculations are retained. Nearby
definitions identify the exterior derivative, coframe indices and Eulerian
derivative. The paragraph beginning “In the coframe-component convention” states
the coframe-versus-dual-frame rapidity convention and distinguishes congruence
focusing from invariant tidal curvature.

Section 7 is renamed “The planar flow is conformal” (`sec:conformal`;
“Section~\ref{sec:scalar} showed”). Its opening now contains the supplied conformal
closure proposition (`prop:conformal`), proof and scope remarks. The existing
seed family, scalar flow, affine example and conformal illustration follow that
opening. The paragraph “In the following proposition” disambiguates the local
endpoint symbol `Lambda` and defines the invariant seed curvature for an arbitrary
longitudinal metric.

The new Section 8, “Stationary walls and logarithmic diffusion”
(`sec:stationary-walls`; “The affine seed of”), follows Section 7. It contains the
supplied static-coordinate construction, logarithmic-diffusion theorem, bounded
subluminal proposition, horizon obstruction, conditional interior extinction law
and two figures. Nearby prose defines the local coordinate domains and real
logarithm sectors, separates scalar diffusivity from the Eulerian derivative, and
qualifies the exact interior clock statement for the smooth regulating profile.

The preamble already defines proposition, theorem and remark environments with
a shared section-based counter, so no additional declarations were needed.
There is no section label for this preamble check. The final
main text has eleven sections: adding Section 8 and moving the former benchmark
to Appendix C have opposite effects on the main-section count. The general-shift
analysis, weak continuations and conclusions are Sections 9, 10 and 11.

## Task 2. Cross-references and labels

Sections 5, 7 and 8 (`sec:cartan`, `sec:conformal`, `sec:stationary-walls`;
“The coordinate calculation behind”, “Section~\ref{sec:scalar} showed”, and “The
affine seed of”) use the existing equation and figure labels in place of the
supplied blocks' printed equation numbers. Internal references use labels such as
`eq:cartan1`, `eq:cartan2`, `eq:chiexp`, `eq:logdiff`, `eq:chiXc`, `eq:decay`,
`eq:fluxes` and `eq:extinction`. References to the older seed equations and figures
point to their authoritative manuscript labels. A separate issues record lists
created labels and any source discrepancies.

The final introduction paragraph (Section 1, `sec:introduction`; “We give a
self-contained derivation”) now describes the stationary-wall reduction and
points to Appendix C for the nonradial benchmark. Section 7 (`sec:conformal`;
“Two remarks fix the scope”), Section 8 (`sec:stationary-walls`; “The contrast
between Propositions”), Section 9 (`sec:vector`; “The independent vector Burgers
benchmark”), Section 11 (`sec:discussion`; “The nonradial exterior-domain
benchmark”), and Appendix B (`app:verification`; “The separate executable”) use
label-based section or appendix references after the rearrangement.

## Task 3. Notation table

The unnumbered “Notation and conventions at a glance” table in
`sections/00_notation.tex` (no section label; “We use geometrised units”) adds the
stationary Killing field, fixed profile, comoving shift, evolving, initial and
far-field Killing norms, tortoise coordinate, static Killing time, horizon surface
gravities, conserved excess norm, horizon separation, conditional extinction
parameter and planar connection form. The table distinguishes `kappa_-` and
`kappa_+` from the
strain eigenvalues `kappa_i` in `prop:vector-burgers-flat` and explicitly records
the local reuse of `omega` and `Lambda` rather than silently renaming them.

Section 3 (`sec:flow`; “Even stationarity requires care”) retains the already correct `mathcal T` for the
stationary field in `eq:comoving-killing-norm`. Section 5 (`sec:cartan`; “Here d
is the exterior derivative”) defines the connection form before its displayed
expression. Section 8 (`sec:stationary-walls`; “In the proof above”) distinguishes
the scalar diffusivity `D` from the Eulerian differential operator used elsewhere.

## Task 4. Bibliography

The bibliography in `references.bib` merges the supplied new records and reuses
the existing `Poisson2004` and `Wald1984` entries; no duplicate book entries or
invented digital object identifiers are introduced. Bibliography records have no
paragraph location or section label; their citation locations are the Cartan
subsection (`sec:cartan`; “The coordinate calculation behind”) and the
stationary-wall discussion (`sec:stationary-walls`; “The affine seed of”).

Section 3 (`sec:flow`; “Symmetry restrictions can change”) adds the requested
sentence citing `HeadrickWiseman2006`, `List2008` and `AkbarWoolgar2009` for
Euclidean sections, List's flow and its interpretation modulo diffeomorphism.

## Task 5. Review corrections

Section 9 (`sec:vector`; “To establish local flatness”) credits Santiago, Schuster
and Visser for the Riemann projections in `eq:vector-riemann-projections`.
The paragraph “Localisation also clarifies” attributes the integrated
`eq:vector-localisation-identity` to their divergence-and-curl energy-density
decomposition and identifies its present use in proving stationarity of a flow
that preserves the restricted ansatz.

Section 1 (`sec:introduction`; “More recent work considered”) distinguishes the
earlier joining-hypersurface interpretation from local Minkowskian geometry on an
open smooth planar vacuum domain. It retains the statement that a hypersurface
condition is weaker than a curvature identity on an open domain. Section 5
(`sec:planar`; “The product has no mixed”) credits the acceleration-derivative
structure familiar from analogue-gravity river metrics and identifies its present
use as a Ricci-flow fixed-point criterion.

Appendix B (`app:verification`; “The most independent check starts”) adds the
unrestricted four-coordinate symbolic verification from `code/check_manuscript.py`.
The paragraphs “The stationary-wall checks” and “The supplied asym.py” report the
new exact and finite-volume checks, the measured conservation tolerance and
curvature discrepancy, the corrected asymptotic comparison and finite-domain
limitations. They preserve the distinction between numerical evidence and a
nonlinear convergence proof. The supplied scripts remain unchanged, with
supplementary diagnostics and executed logs documented in
`code/verification/VERIFICATION_REPORT_2026-12-07.md`.

The benchmark moves intact to Appendix C (`app:zhao-benchmark`, with the retained
alias `sec:zhao-benchmark`; “A flat-space vector equation”). Section 9
(`sec:vector`; “The independent vector Burgers benchmark”) now contains the brief
main-text summary and appendix reference. Section 1 (`sec:introduction`; “We
give a self-contained derivation”) and Section 11 (`sec:discussion`; “The
nonradial exterior-domain benchmark”) point to the appendix. It is a differential
operator control, not a relativistic stability theorem.

In `references.bib`, comments immediately before `LocalCharts2026` and
`ChatterjeeHarris2024` retain the requested future arXiv-identifier and
DOI-and-volume verification notes. These are bibliography-source comments and
have no section label or paragraph opening.

## Task 6. Abstract and conclusions

The single-paragraph abstract (no section label; “The inviscid Burgers equation
appears”) contains the requested stationary-wall sentence verbatim after the
nonstationary-example sentence. The following sentence explicitly qualifies
flattening as supported by bounded endpoint classification, linear analysis and
numerical evidence, and finite collapse as conditional on prescribed horizon
fluxes.

Section 11 (`sec:discussion`; “By Proposition”) states that conformal closure
contains every flow preserving the planar product with its fixed transverse
plane. The new paragraph “The stationary-wall reduction makes” contrasts the
subluminal bounded problem with the superluminal horizon obstruction and
conditional interior law. It preserves the symmetry reduction, bounded class,
flux prescription, independence of physical time and absence of an automatic
extension to spherical walls.

## Task 7. Figures

Section 8 (`sec:stationary-walls`; “In the proof above”) includes
`fig_subluminal_flow.pdf` at full text width with label `fig:sub`. The same section
(“The obstruction concerns a limiting metric”) leads to
`fig_superluminal_interior.pdf` at 0.75 text width with label `fig:sup`. The supplied
PDF files and captions are retained, with caption cross-references converted to
labels. Float placement supports their surrounding discussion without changing
the protected illustrations.

Appendix B (`app:verification`; “The supplied asym.py”) points to the separate
verification report for the finite-domain and caption discrepancies. That report
identifies five plotted curvature profiles where the supplied caption says three,
and different numerical speeds in the two referenced wall figures. These issues
are reported without silently editing the protected captions. The manuscript now
contains six figures in total.

## Completed build and preservation checks

The integrated modular source and expanded standalone source both compile to 41 pages with pdfLaTeX and BibTeX. Their extracted text agrees after whitespace normalisation. The final logs contain no undefined references, missing citations, duplicate-label warnings, overfull boxes or underfull boxes. The six illustrations and all rendered pages were inspected, with detailed checks of the page-two glossary and new stationary-wall figures. Seventeen supplied display environments (eighteen display labels) retain identical mathematical content. Both supplied figure files are byte-for-byte unchanged, and their captions differ only by authorised reference conversion. The two legacy exact-check scripts were rerun successfully. New symbolic and numerical results and their limitations are recorded in the separate verification report.


---

# Integration issues and qualifications — revision of the 6 December edition

The supplied display mathematics, theorem and proposition statements, and figure files were retained. Cross-references were converted to labels. The supplied captions were retained apart from that conversion. Adjacent prose clarifies conventions and scope; the following discrepancies were not silently corrected in the protected material.

## Numerical claims replaced by measured results in Appendix B

1. The subluminal excess-norm drift is 1.204687×10⁻⁸ in the supplied radius units (relative 2.235760×10⁻⁸). This is conservation at the numerical integration tolerance, rather than machine round-off.
2. The maximum-relative initial-curvature discrepancy is 0.342459 percent. Appendix B says less than 0.343 percent; the requested literal bound of 0.3 percent was not asserted.
3. The superluminal interior integral agrees with its prescribed linear mass law to an absolute residual of 2.066105×10⁻⁸ before 0.97 of the conditional extinction parameter. The solver does not evolve through extinction or determine the horizon fluxes from an exterior solution. The finite-grid initial integral differs from the geometric horizon separation by approximately 2.02×10⁻⁵ relatively.
4. The original `code/asym.py` compares against a prefactor smaller than the manuscript's decay formula by N∞=0.75. The original script was preserved. The separate `code/diagnose_verification.py` evaluates the manuscript coefficient: its wide-domain curvature/prediction ratios are 0.969681, 0.996873, 0.999683 and 0.999895 at the dimensionless parameters 10, 100, 1000 and 3000. The manuscript equation is supported by this check.
5. A finite closed computational interval cannot verify an infinite-line asymptotic law at arbitrarily late flow parameter. In particular the original short interval fails that test near parameter 1000. The supplied figure only plots the asymptotic comparison through parameter 100. The supplied prose claiming agreement from approximately parameter 1 is retained, but the measured ratio there is about 0.7401, becoming 0.9697 at 10.

The full metric values, numerical setup, exact test counts and reproduction commands are in `code/verification/VERIFICATION_REPORT_2026-12-07.md`.

## Supplied wording and captions retained for review

1. The Cartan passage says that a coframe rotation by −φ removes the connection. The manuscript's explicit coframe matrix uses +φ; −φ instead describes the dual-frame convention. An adjacent convention paragraph states this explicitly without changing the protected passage or its equations.
2. The phrase identifying focusing and curvature as “literally the same two-form” is too strong. The adjacent paragraph records the actual identity Dθ+θ²=Q and notes that a congruence can focus with Q=0.
3. The subluminal figure caption says panel (b) contains the first three parameter values, whereas the supplied generating script plots five. The caption remains unchanged as instructed.
4. That caption compares its initial curve with the existing rigid-wall figure. The same curvature formula is used, but the speeds differ: 1/2 in the new figure and 1 in the old figure. The literal numerical profiles therefore differ even after changing the spatial coordinate. The protected caption remains unchanged.
5. The original obstruction statement must be read as excluding a limit that remains smooth and positive across both horizons. A singular limit at the horizons or convergence only on compact interior sets is not excluded; adjacent prose specifies this.
6. The arbitrary smooth profile B→0 assumed at the start of Section 8 does not alone guarantee all derivative-decay, integrability and boundary-term properties used later. The subluminal proposition explicitly assumes integrability, and the displayed regulating profile has the needed decay. No stronger general theorem was added.

## Reported notation collisions; no silent renaming

- Λ denotes the cosmological constant and, locally in the conformal-closure proposition, a flow-interval endpoint. Both meanings are stated in the glossary and nearby prose.
- ω denotes the Fourier frequency in Section 3 and the connection one-form in Section 5. The glossary states both meanings.
- D denotes the Eulerian differential operator and, locally in the subluminal linearisation proof, a scalar diffusivity. The nearby text distinguishes them.
- t is physical spacetime time throughout the calculations. The supplied sentence quoting the conventional surface-flow equation uses t for its flow time; an adjacent sentence identifies that local convention and prevents identification with physical time.
- m is used for manifold dimension in the normalised-flow discussion, for an initial-slope minimum in the characteristic calculation, and for a positive norm bound in Section 8. Each is locally defined; the supplied names were retained.
- κ± are horizon surface gravities at the rear and front horizons X− and X+, respectively. They are explicitly distinguished from the strain eigenvalues κ_i in Proposition 9.1.
- B is a new fixed comoving profile, with β(t,x)=B(x−v_s t); it is not a replacement for the article's sign-reversed shift vector β.

The real logarithm in the supplied stationary curvature display is explicitly restricted to N₀>0; the signed-sector theorem retains log|N|. The general conformal proposition is read with Q*=R[g₂,₀]/2; the acceleration expression and lapse formulas are its unit-lapse shift-seed specialisation. Exact plateau clock rates apply where B=v_s; for the smooth tanh profile this is exact at the centre and approximate on the wider plateau. These clarifications leave the protected equations unchanged.

## Bibliographic points

All thirteen supplied bibliography records were merged without inventing DOI fields. Existing Poisson and Wald entries were reused. The requested TODO comments remain. Chatterjee–Harris's existing publication data were confirmed, but its requested verification comment was retained. Headrick–Wiseman has a one-page discrepancy between institutional metadata (6683–6707) and arXiv/INSPIRE metadata (6683–6708); the supplied range remains unchanged.

## Limits of completion

The integration, reference conversion, glossary, appendicial move, bibliography merge, exact abstract insertion, requested attributions, code documentation and figure placement are complete. The protected caption and prose discrepancies above remain explicit review items. The required abstract sentence was inserted verbatim and followed by a qualification: flattening is supported by the bounded stationary endpoint analysis and linear/numerical results; collapse is conditional on the prescribed horizon fluxes. No nonlinear convergence theorem, forward evolution of the superluminal exterior, or result for spherical walls is claimed.

## Labels created in this revision

- `app:zhao-benchmark`
- `eq:Ndef`
- `eq:Omega`
- `eq:Rslab`
- `eq:betac`
- `eq:cartan1`
- `eq:cartan2`
- `eq:chiXc`
- `eq:chiexp`
- `eq:decay`
- `eq:extinction`
- `eq:fluxes`
- `eq:g2comoving`
- `eq:kappa`
- `eq:logdiff`
- `eq:mass`
- `eq:omega`
- `eq:square`
- `eq:tortoise`
- `fig:sub`
- `fig:sup`
- `prop:conformal`
- `prop:obstruction`
- `prop:sub`
- `prop:vector-burgers-flat`
- `sec:cartan`
- `sec:geodesic-separation`
- `sec:planar-charts`
- `sec:rigid-profiles`
- `sec:stationary-walls`
- `thm:logdiff`

All pre-existing labels were retained. The old `sec:zhao-benchmark` label remains an alias for Appendix C.


---

# Cross-reference map from the 6 December source

| Former number | Label | Integrated number | Page |
| --- | --- | --- | --- |
| (15) | `eq:ricci-flow` | (15) | 7 |
| (21) | `eq:lorentzian-linear-flow` | (21) | 8 |
| (22) | `eq:lorentzian-fourier-growth` | (22) | 9 |
| (23) | `eq:comoving-killing-norm` | (23) | 9 |
| (40b) | `eq:product-longitudinal` | (40b) | 13 |
| (41) | `eq:Q-definition` | (41) | 13 |
| (42a) | `eq:planar-ricci-components` | (42a) | 13 |
| (42b) | `eq:planar-ricci-scalar` | (42b) | 13 |
| (44) | `eq:planar-einstein` | (44) | 13 |
| (48) | `eq:forced-burgers` | (52) | 15 |
| (53) | `eq:chart-T` | (57) | 16 |
| (54) | `eq:chart-X` | (58) | 16 |
| (55a) | `eq:chart-integrability-space` | (59a) | 16 |
| (55b) | `eq:chart-integrability-time` | (59b) | 16 |
| (63) | `eq:caustic-time` | (67) | 17 |
| (64) | `eq:rigid-profile-definition` | (68) | 17 |
| (65) | `eq:rigid-planar` | (69) | 18 |
| (74) | `eq:scalar-other-rates` | (78) | 19 |
| (76) | `eq:conformal-family` | (81) | 21 |
| (77) | `eq:conformal-Ricci` | (82) | 21 |
| (78) | `eq:conformal-flow` | (83) | 21 |
| (81) | `eq:exact-shrinking-R` | (86) | 21 |
| (86) | `eq:vector-ricci` | (104) | 28 |
| (96) | `eq:vector-riemann-projections` | (114) | 30 |
| (101) | `eq:vector-localisation-identity` | (119) | 31 |
