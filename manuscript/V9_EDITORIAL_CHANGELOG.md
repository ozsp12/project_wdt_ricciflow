# V9 editorial revision: change log

Baseline: V8 on `pedagogical-revision` at `6d7b09295ca73dd85b2702433668520c4f08c974`. The original V7 remains on `main` at `43a51b70495c4a30208187fba97e38623d471085`. V9 is an editorial pass, not an independent audit of the mathematical proofs or a new research result.

## Validation and scope

- The 337 originally labelled individual mathematical display bodies, including their labels, are identical in LaTeX source and sequence. SHA-256 of their JSON serialisation as (label, display body) pairs: `7dd4048d5d63d7b1cc7ac8c382d4efca02faa3a060c77e6a124c7173435697f6`. Group separators and parent labels are formatting, not mathematical changes.
- All 403 original source labels (374 equation labels) are retained; 68 new parent equation labels provide group locators. The primary equation counter changes from 282 to 193; the number of original individual displayed relations does not change.
- No new bibliography entries or citation keys; 48 references retained. The optional textbook additions were not made. Existing citations were retained or consolidated into nearby explanatory text.
- Page count: 38 → 33, with original page geometry and fonts. The explicit wave operator changes from Eq. (136) to Eq. (92) and remains a single-line display.
- Build: pdfLaTeX, BibTeX, pdfLaTeX twice; no undefined references or citations, multiply defined labels or overfull boxes in the final log.
- Computational check and manifest verdict: PASS — 312/312 distinct checks, 0 failures, 51.28 s of script execution; Python 3.12.16 with the pinned dependencies. The canonical manifest and archive sidecar verify all 34 files. Computational source commit: `40eef9215a84bc7f7a5f1b8d703cb0f7210b3b07`. Numerical tables, the solution archive, generated figures and manuscript figure copies are byte-identical to V8. Of the two changed verification tables, all values except the equation-locator column (119 rows) are identical. The refreshed equation index resolves the final auxiliary file exactly.

The tables below list every regrouped display, including formerly numbered subequations, by its stable component label and printed number. The subsequent deletion registers identify the redundant explanations removed from V8. The prose-operation register at the end records the additional moves and replacements.

## 1. Introduction

Removed the redundant Notation paragraph. Preserved the introductory argument and existing transition.

**Regrouped sequences:** 0. **Removed explanatory lines:** 0.

## 2. Geometry and flow

Restricted the notation inventory to geometric and flow quantities introduced in this section. Combined contractions and the short ADM, wall and initial-flow definitions; kept the curvature-convention and shift conventions explicit.

**Regrouped sequences:** 12. **Removed explanatory lines:** 28.

| Group locator | V8 component number(s) | V9 component number(s) | Stable component labels |
|---|---|---|---|
| `eq:einstein-convention` (4) | 5a, 5b | 4a, 4b | `eq:einstein-tensor-definition`, `eq:einstein-field-equation` |
| `eq:initial-class` (6) | 7a, 7b, 7c, 7d | 6a, 6b, 6c, 6d | `eq:initial-lapse`, `eq:initial-spatial-metric`, `eq:initial-normal-vector`, `eq:initial-normal-covector` |
| `eq:alcubierre-profile` (7) | 8a, 8b | 7a, 7b | `eq:bubble-speed`, `eq:bubble-radius` |
| `eq:energy-original` (17) | 23a, 23b | 17a, 17b | `eq:energy-contraction`, `eq:energy-radial` |
| `eq:group-curvature-contractions` (3) | 3, 4 | 3a, 3b | `eq:curvature-contractions`, `eq:curvature-contractions-scalar` |
| `eq:group-alcubierre-original-metric` (9) | 10, 11 | 9a, 9b | `eq:alcubierre-original-metric`, `eq:alcubierre-original-metric-shift` |
| `eq:group-thesis-shift-convention` (10) | 12, 13 | 10a, 10b | `eq:thesis-shift-convention`, `eq:thesis-shift-convention-vector` |
| `eq:group-extrinsic-geometric-definition` (12) | 15, 16 | 12a, 12b | `eq:extrinsic-geometric-definition`, `eq:extrinsic-geometric-definition-curvature` |
| `eq:group-extrinsic-strain-expansion` (15) | 19, 20 | 15a, 15b | `eq:extrinsic-strain-expansion`, `eq:extrinsic-strain-expansion-expansion` |
| `eq:group-energy-auxiliary-definitions` (16) | 21, 22 | 16a, 16b | `eq:energy-auxiliary-definitions`, `eq:energy-auxiliary-definitions-gradient` |
| `eq:group-ricci-flow` (18) | 24, 25 | 18a, 18b | `eq:ricci-flow`, `eq:ricci-flow-initial` |
| `eq:group-spatial-flow-zero` (25) | 32, 33 | 25a, 25b | `eq:spatial-flow-zero`, `eq:spatial-flow-zero-metric` |

- Relocated after group `eq:energy-original` (17): Differentiating the radial profile expresses this projection in terms of the regulating function.

<details>
<summary>Deleted repetitive explanations (V8 number → V9 number)</summary>

- (1) → (1), `eq:christoffel`: This standard expression builds the torsion-free, metric-compatible connection from the first derivatives of the metric.
- (2) → (2), `eq:curvature-convention`: The sign fixes the curvature convention used in every subsequent contraction and tidal equation.
- (3) → (3a), `eq:curvature-contractions`: The first contraction traces the Riemann tensor to obtain the Ricci tensor, which drives the flow.
- (4) → (3b), `eq:curvature-contractions-scalar`: Contracting once more with the inverse metric produces the scalar curvature used below.
- (5a) → (4a), `eq:einstein-tensor-definition`: Subtracting half the scalar trace defines the divergence-free Einstein tensor.
- (5b) → (4b), `eq:einstein-field-equation`: The field equation relates this geometric tensor to the stress-energy source.
- (7a) → (6a), `eq:initial-lapse`: Unit lapse makes the coordinate time proper time along the normal.
- (7b) → (6b), `eq:initial-spatial-metric`: The initial intrinsic geometry is Euclidean.
- (7c) → (6c), `eq:initial-normal-vector`: The normal follows the coordinate shift.
- (7d) → (6d), `eq:initial-normal-covector`: Its metric dual annihilates vectors tangent to the time slices.
- (8a) → (7a), `eq:bubble-speed`: The signed speed is the derivative of the prescribed centre.
- (8b) → (7b), `eq:bubble-radius`: The Euclidean distance from that centre supplies the profile argument.
- (10) → (9a), `eq:alcubierre-original-metric`: The line element fixes the original sign of the mixed time and space term.
- (11) → (9b), `eq:alcubierre-original-metric-shift`: The prescribed shift places the regulating profile on the chosen trajectory.
- (12) → (10a), `eq:thesis-shift-convention`: The sign reversal converts the original shift without changing the metric.
- (13) → (10b), `eq:thesis-shift-convention-vector`: Only the longitudinal component is retained in this ansatz.
- (15) → (12a), `eq:extrinsic-geometric-definition`: The projector removes the component normal to the spatial slice.
- (16) → (12b), `eq:extrinsic-geometric-definition-curvature`: The projected covariant derivative defines the extrinsic curvature with the sign used here.
- (19) → (15a), `eq:extrinsic-strain-expansion`: The strain is the negative extrinsic curvature in the initial Euclidean class.
- (20) → (15b), `eq:extrinsic-strain-expansion-expansion`: The trace gives the volume expansion of the normal congruence.
- (21) → (16a), `eq:energy-auxiliary-definitions`: The contraction is the energy density measured by the normal observer.
- (22) → (16b), `eq:energy-auxiliary-definitions-gradient`: The transverse gradient combination isolates the contribution relevant to this density.
- (23a) → (17a), `eq:energy-contraction`: The Einstein equation gives the normal projection in terms of the transverse gradient.
- (24) → (18a), `eq:ricci-flow`: The Ricci tensor specifies the instantaneous metric deformation.
- (25) → (18b), `eq:ricci-flow-initial`: The initial condition fixes the geometry from which that deformation begins.
- (29) → (22), `eq:comoving-coordinate`: The translation makes a constant-speed profile independent of physical time.
- (32) → (25a), `eq:spatial-flow-zero`: The intrinsic Ricci tensor is zero on the Euclidean slices.
- (33) → (25b), `eq:spatial-flow-zero-metric`: Consequently the stationary intrinsic flow retains the Cartesian metric.

</details>

## 3. The planar sector

Reduced the notation inventory and distinguished the Jacobi field from the frame metric. Grouped coframe identities, frame transport, translation, characteristics and inertial chart definitions. Consolidated the Jacobi citation into its lead-in and removed the duplicate planar-connection explanation. Clarified that vanishing of the characteristic Jacobian marks a caustic of the parametrisation, not by itself a curvature singularity.

**Regrouped sequences:** 30. **Removed explanatory lines:** 73.

| Group locator | V8 component number(s) | V9 component number(s) | Stable component labels |
|---|---|---|---|
| `eq:product` (27) | 35a, 35b | 27a, 27b | `eq:product-tensor`, `eq:product-longitudinal` |
| `eq:planar-ricci` (29) | 37a, 37b, 37c | 29a, 29b, 29c | `eq:planar-ricci-components`, `eq:planar-ricci-transverse`, `eq:planar-ricci-scalar` |
| `eq:two-dimensional-riemann` (30) | 38a, 38b | 30a, 30b | `eq:two-dimensional-riemann-tensor`, `eq:two-dimensional-riemann-scalar` |
| `eq:planar-einstein` (31) | 39a, 39b | 31a, 31b | `eq:planar-einstein-longitudinal`, `eq:planar-einstein-transverse` |
| `eq:jacobi-frame` (41) | 59a, 59b, 59c, 59d | 41a, 41b, 41c, 41d | `eq:jacobi-frame-normal`, `eq:jacobi-frame-space`, `eq:jacobi-frame-orthogonal`, `eq:jacobi-frame-transport` |
| `eq:tidal` (44) | 64a, 64b | 44a, 44b | `eq:tidal-curvature`, `eq:tidal-separation` |
| `eq:translation-definition` (46) | 66a, 66b, 66c, 66d | 46a, 46b, 46c, 46d | `eq:translation-ode`, `eq:translation-origin`, `eq:translation-velocity`, `eq:translation-integral` |
| `eq:translated-chart` (47) | 67a, 67b, 67c | 47a, 47b, 47c | `eq:translated-time`, `eq:translated-coordinates`, `eq:translated-shift` |
| `eq:translation-chain-rule` (48) | 68a, 68b | 48a, 48b | `eq:translation-chain-rule-time`, `eq:translation-chain-rule-space` |
| `eq:remove-forcing` (49) | 69a, 69b | 49a, 49b | `eq:remove-forcing-metric`, `eq:remove-forcing-equation` |
| `eq:chart-integrability-new` (51) | 72a, 72b | 51a, 51b | `eq:chart-integrability-space`, `eq:chart-integrability-time` |
| `eq:characteristic-odes` (56) | 82a, 82b | 56a, 56b | `eq:characteristic-odes-position`, `eq:characteristic-odes-shift` |
| `eq:characteristics-main` (57) | 83a, 83b, 83c | 57a, 57b, 57c | `eq:characteristic-position`, `eq:characteristic-shift`, `eq:characteristic-Jacobian` |
| `eq:rigid-chain-rule` (65) | 96a, 96b | 65a, 65b | `eq:rigid-chain-rule-time`, `eq:rigid-chain-rule-space` |
| `eq:group-cartan1` (33) | 41, 42, 43 | 33a, 33b, 33c | `eq:cartan1`, `eq:cartan-metric-compatibility`, `eq:cartan2` |
| `eq:group-planar-coframe-derivatives` (34) | 44, 45, 46, 47 | 34a, 34b, 34c, 34d | `eq:planar-coframe-derivatives`, `eq:planar-coframe-derivatives-space`, `eq:planar-coframe-derivatives-time-derivative`, `eq:planar-coframe-derivatives-space-derivative` |
| `eq:group-omega` (35) | 48, 49 | 35a, 35b | `eq:omega`, `eq:omega-expansion` |
| `eq:group-planar-raychaudhuri` (38) | 52, 53 | 38a, 38b | `eq:planar-raychaudhuri`, `eq:planar-raychaudhuri-expansion` |
| `eq:group-planar-rapidity-potential` (39) | 54, 55, 56 | 39a, 39b, 39c | `eq:planar-rapidity-potential`, `eq:planar-rapidity-potential-space`, `eq:planar-rapidity-potential-time` |
| `eq:group-jacobi-connecting-field` (40) | 57, 58 | 40a, 40b | `eq:jacobi-connecting-field`, `eq:jacobi-connecting-field-commutator` |
| `eq:group-jacobi-length` (42) | 60, 61 | 42a, 42b | `eq:jacobi-length`, `eq:jacobi-length-length` |
| `eq:group-jacobi-equation` (43) | 62, 63 | 43a, 43b | `eq:jacobi-equation`, `eq:jacobi-equation-covariant-derivative` |
| `eq:group-chart-T` (50) | 70, 71 | 50a, 50b | `eq:chart-T`, `eq:chart-X` |
| `eq:group-rapidity-offset` (52) | 73, 74 | 52a, 52b | `eq:rapidity-offset`, `eq:rapidity-offset-offset` |
| `eq:group-eulerian-inertial-components` (54) | 76, 77, 78 | 54a, 54b, 54c | `eq:eulerian-inertial-components`, `eq:eulerian-inertial-components-space`, `eq:eulerian-inertial-components-velocity` |
| `eq:group-initial-profile-definition` (55) | 79, 80, 81 | 55a, 55b, 55c | `eq:initial-profile-definition`, `eq:initial-profile-definition-value`, `eq:initial-profile-definition-regularity` |
| `eq:group-characteristic-chart-domain` (58) | 84, 85, 86 | 58a, 58b, 58c | `eq:characteristic-chart-domain`, `eq:characteristic-chart-domain-map`, `eq:characteristic-chart-domain-image` |
| `eq:group-inertial-T` (61) | 89, 90 | 61a, 61b | `eq:inertial-T`, `eq:inertial-X` |
| `eq:group-caustic-time` (62) | 91, 92 | 62a, 62b | `eq:caustic-time`, `eq:caustic-time-time` |
| `eq:group-rigid-even-profile` (64) | 94, 95 | 64a, 64b | `eq:rigid-even-profile`, `eq:rigid-even-profile-rigid` |

<details>
<summary>Deleted repetitive explanations (V8 number → V9 number)</summary>

- (35a) → (27a), `eq:product-tensor`: The metric is a direct sum with a fixed flat transverse plane.
- (35b) → (27b), `eq:product-longitudinal`: The two-dimensional factor retains unit lapse and the longitudinal shift.
- (37a) → (29a), `eq:planar-ricci-components`: The two-dimensional curvature determines the longitudinal Ricci block.
- (37b) → (29b), `eq:planar-ricci-transverse`: The transverse plane is independently flat.
- (37c) → (29c), `eq:planar-ricci-scalar`: Tracing the longitudinal block yields the scalar curvature.
- (38a) → (30a), `eq:two-dimensional-riemann-tensor`: In two dimensions the Riemann tensor is determined by its scalar trace.
- (38b) → (30b), `eq:two-dimensional-riemann-scalar`: For this shift the scalar is twice the coordinate-acceleration gradient.
- (39a) → (31a), `eq:planar-einstein-longitudinal`: The longitudinal block cancels by the two-dimensional Ricci identity.
- (39b) → (31b), `eq:planar-einstein-transverse`: The scalar-curvature term survives in the transverse block and determines the pressure.
- (41) → (33a), `eq:cartan1`: The first Cartan equation implements vanishing torsion.
- (42) → (33b), `eq:cartan-metric-compatibility`: Metric compatibility makes the lowered connection antisymmetric.
- (43) → (33c), `eq:cartan2`: The second Cartan equation constructs the curvature two-form from the connection.
- (44) → (34a), `eq:planar-coframe-derivatives`: The exact time form measures normal proper time.
- (45) → (34b), `eq:planar-coframe-derivatives-space`: The spatial form subtracts the shift from the coordinate displacement.
- (46) → (34c), `eq:planar-coframe-derivatives-time-derivative`: Exterior differentiation of the time form gives zero.
- (47) → (34d), `eq:planar-coframe-derivatives-space-derivative`: The exterior derivative of the spatial form is proportional to the shift gradient.
- (48) → (35a), `eq:omega`: The torsion-free connection is obtained by substituting the coframe derivatives into Cartan's first equation.
- (49) → (35b), `eq:omega-expansion`: The expansion equals the longitudinal shift gradient in this planar geometry.
- (50) → (36), `eq:planar-derivative`: Acting on a scalar with this operator differentiates it along the unit normal rather than at fixed spatial position.
- (52) → (38a), `eq:planar-raychaudhuri`: The coefficient of the curvature form is the indicated frame component.
- (54) → (39a), `eq:planar-rapidity-potential`: The closed connection is locally exact by the Poincar\'e lemma.
- (55) → (39b), `eq:planar-rapidity-potential-space`: Comparing the spatial coefficients determines the spatial rapidity gradient.
- (56) → (39c), `eq:planar-rapidity-potential-time`: Comparing the time coefficients determines the time derivative needed for integrability.
- (57) → (40a), `eq:jacobi-connecting-field`: The family derivative defines the connecting vector between nearby geodesics.
- (58) → (40b), `eq:jacobi-connecting-field-commutator`: Commuting the two family derivatives expresses transport along the congruence.
- (59a) → (41a), `eq:jacobi-frame-normal`: The normal is unit timelike.
- (59b) → (41b), `eq:jacobi-frame-space`: The longitudinal coordinate vector has unit spatial length.
- (59c) → (41c), `eq:jacobi-frame-orthogonal`: The two vectors are orthogonal in the shifted metric.
- (59d) → (41d), `eq:jacobi-frame-transport`: The planar connection makes the longitudinal frame vector parallel along the geodesic.
- (60) → (42a), `eq:jacobi-length`: The connecting vector has only a longitudinal component before focusing.
- (61) → (42b), `eq:jacobi-length-length`: Its positive norm defines the separation function.
- (64a) → (44a), `eq:tidal-curvature`: This contraction is the longitudinal tidal curvature in the adapted frame.
- (64b) → (44b), `eq:tidal-separation`: The Jacobi equation then determines the relative proper acceleration of nearby geodesics.
- (66a) → (46a), `eq:translation-ode`: The translation acceleration is chosen to cancel the Burgers forcing.
- (66b) → (46b), `eq:translation-origin`: The initial translation fixes the origin.
- (66c) → (46c), `eq:translation-velocity`: The initial translation velocity fixes the original inertial-frame velocity.
- (66d) → (46d), `eq:translation-integral`: Integrating the forcing twice with these initial data yields the translation.
- (67a) → (47a), `eq:translated-time`: Physical time is not changed by the coordinate transformation.
- (67b) → (47b), `eq:translated-coordinates`: The spatial coordinate follows the translating origin.
- (67c) → (47c), `eq:translated-shift`: The shift transforms by subtraction of the origin velocity.
- (68a) → (48a), `eq:translation-chain-rule-time`: The time derivative includes both the translation velocity and its acceleration.
- (68b) → (48b), `eq:translation-chain-rule-space`: At fixed time the translation has unit spatial derivative.
- (69a) → (49a), `eq:remove-forcing-metric`: The differential form is unchanged under the translation.
- (69b) → (49b), `eq:remove-forcing-equation`: The transformed shift satisfies homogeneous Burgers.
- (70) → (50a), `eq:chart-T`: The Lorentz boost combines the original time and space forms into the inertial time form.
- (71) → (50b), `eq:chart-X`: The companion boosted form defines the inertial longitudinal displacement when closed.
- (72a) → (51a), `eq:chart-integrability-space`: The closure conditions identify the spatial rapidity gradient with the shift gradient.
- (72b) → (51b), `eq:chart-integrability-time`: The same conditions enforce transport of rapidity along the normal.
- (73) → (52a), `eq:rapidity-offset`: Integrating the spatial integrability condition fixes the rapidity up to a time function.
- (74) → (52b), `eq:rapidity-offset-offset`: The remaining integrability condition fixes the derivative of that function.
- (76) → (54a), `eq:eulerian-inertial-components`: Evaluating the inertial time form on the normal gives its time component.
- (77) → (54b), `eq:eulerian-inertial-components-space`: The spatial form gives the longitudinal component of the same normal.
- (78) → (54c), `eq:eulerian-inertial-components-velocity`: Their ratio is the inertial coordinate velocity.
- (79) → (55a), `eq:initial-profile-definition`: The initial profile is a real function on the interval of labels.
- (80) → (55b), `eq:initial-profile-definition-value`: Each label records the shift on the initial slice.
- (81) → (55c), `eq:initial-profile-definition-regularity`: The stated regularity permits differentiation of the characteristic map.
- (82a) → (56a), `eq:characteristic-odes-position`: The normal coordinate velocity is the shift itself.
- (82b) → (56b), `eq:characteristic-odes-shift`: Homogeneous Burgers makes this velocity constant along each characteristic.
- (83a) → (57a), `eq:characteristic-position`: Integrating the constant characteristic velocity gives its position.
- (83b) → (57b), `eq:characteristic-shift`: The shift remains equal to its prescribed initial value there.
- (83c) → (57c), `eq:characteristic-Jacobian`: Differentiating the position with respect to its label yields the separation factor.
- (84) → (58a), `eq:characteristic-chart-domain`: The map is defined on the chosen pre-caustic product domain.
- (85) → (58b), `eq:characteristic-chart-domain-map`: Its first component is unchanged physical time and its second follows the characteristic.
- (86) → (58c), `eq:characteristic-chart-domain-image`: The image defines precisely the spacetime region covered.
- (87) → (59), `eq:characteristic-differential`: The total differential of the characteristic position separates the motion along the geodesic from the separation of neighbouring labels.
- (89) → (61a), `eq:inertial-T`: Integrating the boosted time form yields this inertial time coordinate.
- (90) → (61b), `eq:inertial-X`: Integrating the boosted spatial form yields the companion spatial coordinate.
- (91) → (62a), `eq:caustic-time`: The most negative initial derivative selects the earliest loss of monotonicity.
- (92) → (62b), `eq:caustic-time-time`: The zero of the characteristic Jacobian at that minimum gives the first caustic time.
- (94) → (64a), `eq:rigid-even-profile`: The even extension describes the two halves of the planar wall.
- (95) → (64b), `eq:rigid-even-profile-rigid`: The rigid shift transports the fixed shape with the prescribed speed.
- (96a) → (65a), `eq:rigid-chain-rule-time`: Time differentiation at fixed longitudinal position introduces the translation speed.
- (96b) → (65b), `eq:rigid-chain-rule-space`: Spatial differentiation at fixed time simply differentiates the comoving profile.

</details>

## 4. Leaving the Alcubierre ansatz

Restricted notation to new mixed auxiliary quantities, the transverse Laplacian and zero-flow evaluation. Restored Proposition 4.1 to its formal statement; grouped closure conditions and short projection identities.

**Regrouped sequences:** 7. **Removed explanatory lines:** 19.

| Group locator | V8 component number(s) | V9 component number(s) | Stable component labels |
|---|---|---|---|
| `eq:scalar-coframe` (67) | 98a, 98b, 98c, 98d | 67a, 67b, 67c, 67d | `eq:scalar-coframe-time`, `eq:scalar-coframe-longitudinal`, `eq:scalar-coframe-y`, `eq:scalar-coframe-z` |
| `eq:scalar-other-rates` (74) | 109a, 109b | 74a, 74b | `eq:scalar-other-rates-lapse`, `eq:scalar-other-rates-shift` |
| `eq:radial-rates` (75) | 110a, 110b | 75a, 75b | `eq:radial-rates-y`, `eq:radial-rates-z` |
| `eq:group-scalar-aux` (68) | 99, 100, 101 | 68a, 68b, 68c | `eq:scalar-aux`, `eq:scalar-aux-gradient`, `eq:scalar-aux-mixed` |
| `eq:group-scalar-hxx` (73) | 106, 107, 108 | 73a, 73b, 73c | `eq:scalar-hxx`, `eq:scalar-hxa`, `eq:scalar-hab` |
| `eq:group-scalar-closure-conditions` (76) | 111, 112 | 76a, 76b | `eq:scalar-closure-conditions`, `eq:scalar-closure-conditions-curvature` |
| `eq:group-scalar-closure-stationarity` (78) | 114, 115 | 78a, 78b | `eq:scalar-closure-stationarity`, `eq:scalar-closure-stationarity-shift` |

<details>
<summary>Deleted repetitive explanations (V8 number → V9 number)</summary>

- (98a) → (67a), `eq:scalar-coframe-time`: The time form fixes unit lapse.
- (98b) → (67b), `eq:scalar-coframe-longitudinal`: The longitudinal form contains the entire initial shift.
- (98c) → (67c), `eq:scalar-coframe-y`: The first transverse form is Cartesian.
- (98d) → (67d), `eq:scalar-coframe-z`: The second transverse form completes the orthonormal coframe.
- (99) → (68a), `eq:scalar-aux`: The normal derivative follows the Eulerian congruence.
- (100) → (68b), `eq:scalar-aux-gradient`: The squared transverse gradient collects the transverse contributions to curvature.
- (101) → (68c), `eq:scalar-aux-mixed`: The mixed auxiliary components combine normal derivatives and longitudinal strain.
- (102) → (69), `eq:scalar-transverse-laplacian`: The operator collects the second derivatives on the flat transverse plane.
- (106) → (73a), `eq:scalar-hxx`: The longitudinal spatial rate is minus twice the corresponding initial Ricci coefficient.
- (107) → (73b), `eq:scalar-hxa`: The mixed spatial rate is set by the auxiliary component.
- (108) → (73c), `eq:scalar-hab`: The transverse rate is the negative outer product of transverse shift gradients.
- (109a) → (74a), `eq:scalar-other-rates-lapse`: The normal Ricci projection determines the initial lapse rate.
- (109b) → (74b), `eq:scalar-other-rates-shift`: The mixed Ricci projections determine the shift rate after the spatial variation is accounted for.
- (110a) → (75a), `eq:radial-rates-y`: The transverse radial derivative along $y$ determines this spatial rate.
- (110b) → (75b), `eq:radial-rates-z`: The corresponding $z$ derivative determines the other transverse diagonal rate.
- (111) → (76a), `eq:scalar-closure-conditions`: The shift must be independent of both transverse coordinates.
- (112) → (76b), `eq:scalar-closure-conditions-curvature`: The remaining planar curvature must also vanish.
- (114) → (78a), `eq:scalar-closure-stationarity`: The Ricci tensor vanishes, so the metric does not change in the flow parameter.
- (115) → (78b), `eq:scalar-closure-stationarity-shift`: Because the shift is an algebraic component of the metric, it is stationary too.

</details>

## 5. The planar flow is conformal

Maintained ring notation throughout, preserving the explanation of its relation to the unit-lapse shift seed. Restored Proposition 5.1 as formal text; grouped seed definitions, inverse components, determinant and affine identities. The explicit wave operator remains a full-size single-line display.

**Regrouped sequences:** 9. **Removed explanatory lines:** 21.

| Group locator | V8 component number(s) | V9 component number(s) | Stable component labels |
|---|---|---|---|
| `eq:conformal-lapse-spatial` (90) | 131a, 131b | 90a, 90b | `eq:conformal-lapse-spatial-lapse`, `eq:conformal-lapse-spatial-spatial` |
| `eq:group-conformal-shift-seed` (80) | 117, 118 | 80a, 80b | `eq:conformal-shift-seed`, `eq:conformal-seed-acceleration` |
| `eq:group-conformal-family` (82) | 120, 121 | 82a, 82b | `eq:conformal-family`, `eq:conformal-family-normalisation` |
| `eq:group-chiexp` (88) | 127, 128 | 88a, 88b | `eq:chiexp`, `eq:chiexp-multiplier` |
| `eq:group-conformal-product-ricci` (89) | 129, 130 | 89a, 89b | `eq:conformal-product-ricci`, `eq:conformal-product-flow` |
| `eq:group-conformal-inverse-seed` (91) | 132, 133, 134, 135 | 91a, 91b, 91c, 91d | `eq:conformal-inverse-seed`, `eq:conformal-inverse-seed-tx`, `eq:conformal-inverse-seed-xx`, `eq:conformal-inverse-seed-determinant` |
| `eq:group-affine-seed-identities` (93) | 137, 138, 139 | 93a, 93b, 93c | `eq:affine-seed-identities`, `eq:affine-seed-identities-curvature`, `eq:affine-seed-identities-wave` |
| `eq:group-exact-shrinking` (94) | 140, 141 | 94a, 94b | `eq:exact-shrinking`, `eq:exact-shrinking-metric` |
| `eq:group-affine-remaining-components` (97) | 144, 145 | 97a, 97b | `eq:affine-remaining-components`, `eq:affine-remaining-components-shift` |

<details>
<summary>Deleted repetitive explanations (V8 number → V9 number)</summary>

- (120) → (82a), `eq:conformal-family`: The product metric is rescaled only in the longitudinal directions; positivity preserves its signature.
- (121) → (82b), `eq:conformal-family-normalisation`: The initial multiplier is unity so the initial metric is the seed.
- (123) → (84), `eq:conformal-flow`: The flow equation is now scalar, with the fixed seed wave operator acting on the logarithm of the multiplier.
- (127) → (88a), `eq:chiexp`: The relation states that the evolving metric remains in the seed conformal class.
- (128) → (88b), `eq:chiexp-multiplier`: Integrating the common scalar rate of all longitudinal components gives the positive multiplier.
- (129) → (89a), `eq:conformal-product-ricci`: The Ricci tensor splits into the longitudinal tensor and a vanishing flat block.
- (130) → (89b), `eq:conformal-product-flow`: The two-dimensional Ricci identity reduces the metric evolution to scalar multiplication.
- (131a) → (90a), `eq:conformal-lapse-spatial-lapse`: The time coefficient in the lapse decomposition scales the lapse by the square root of the conformal multiplier.
- (131b) → (90b), `eq:conformal-lapse-spatial-spatial`: The spatial coefficient is multiplied directly by the same conformal factor.
- (132) → (91a), `eq:conformal-inverse-seed`: Inverting the longitudinal metric gives the inverse temporal coefficient.
- (133) → (91b), `eq:conformal-inverse-seed-tx`: The mixed inverse coefficient retains the sign-reversed shift.
- (134) → (91c), `eq:conformal-inverse-seed-xx`: The longitudinal inverse coefficient contains the shift square.
- (135) → (91d), `eq:conformal-inverse-seed-determinant`: The determinant is constant, which removes the determinant derivative from the scalar wave operator.
- (137) → (93a), `eq:affine-seed-identities`: The affine profile fixes the longitudinal gradient to a constant.
- (138) → (93b), `eq:affine-seed-identities-curvature`: Substituting it in the curvature definition gives the constant seed curvature.
- (139) → (93c), `eq:affine-seed-identities-wave`: The multiplier depends only on the flow parameter, so its seed wave operator vanishes.
- (140) → (94a), `eq:exact-shrinking`: The conformal equation has a constant right-hand side in this example.
- (141) → (94b), `eq:exact-shrinking-metric`: Inserting the multiplier into the product family gives the full metric.
- (142) → (95), `eq:affine-forward-interval`: The range is exactly the positive-multiplier portion of the forward affine solution.
- (144) → (97a), `eq:affine-remaining-components`: The two flat transverse directions are unchanged.
- (145) → (97b), `eq:affine-remaining-components-shift`: The original affine shift remains as the longitudinal shift.

</details>

## 6. Stationary walls and logarithmic diffusion

Restored Theorem 6.1 and Propositions 6.2–6.3 as formal statements. Moved local proof notation (C, c, K, psi_K, ell, hatted coordinates, w and the fundamental solution) to first use in the proof, preserving the original estimates. Incorporated the chart, linearised heat-kernel and Gauss–Bonnet explanations into their lead-ins, grouped related displays, and described the variable-coefficient fundamental-solution representation as an integral, not a convolution. Retained mathematical justifications that add to the argument.

**Regrouped sequences:** 25. **Removed explanatory lines:** 57.

| Group locator | V8 component number(s) | V9 component number(s) | Stable component labels |
|---|---|---|---|
| `eq:convergence` (119) | 180a, 180b | 119a, 119b | `eq:convergence-deviation`, `eq:convergence-curvature` |
| `eq:rescaled-derivatives` (130) | 198a, 198b | 130a, 130b | `eq:rescaled-derivatives-first`, `eq:rescaled-derivatives-second` |
| `eq:norm-derivatives` (131) | 199a, 199b | 131a, 131b | `eq:norm-derivatives-first`, `eq:norm-derivatives-second` |
| `eq:kappa` (137) | 207a, 207b, 207c | 137a, 137b, 137c | `eq:kappa-gravity`, `eq:kappa-left`, `eq:kappa-right` |
| `eq:group-betac` (98) | 146, 147, 148 | 98a, 98b, 98c | `eq:betac`, `eq:betac-shift`, `eq:betac-one-form` |
| `eq:group-g2comoving` (99) | 149, 150 | 99a, 99b | `eq:g2comoving`, `eq:g2comoving-norm` |
| `eq:group-tortoise` (102) | 153, 154, 155 | 102a, 102b, 102c | `eq:tortoise`, `eq:tortoise-space`, `eq:tortoise-metric` |
| `eq:group-Rslab` (103) | 156, 157 | 103a, 103b | `eq:Rslab`, `eq:Rslab-Q` |
| `eq:group-Ndef` (105) | 159, 160 | 105a, 105b | `eq:Ndef`, `eq:Ndef-metric` |
| `eq:group-logdiff` (106) | 161, 162 | 106a, 106b | `eq:logdiff`, `eq:logdiff-initial` |
| `eq:group-norm-curvature` (108) | 164, 165 | 108a, 108b | `eq:norm-curvature`, `eq:norm-curvature-rate` |
| `eq:group-stationary-chain` (109) | 166, 167 | 109a, 109b | `eq:stationary-chain`, `eq:stationary-chain-log` |
| `eq:group-riemannian-log` (110) | 168, 169 | 110a, 110b | `eq:riemannian-log`, `eq:riemannian-log-flow` |
| `eq:group-norm-minimum` (112) | 171, 172 | 112a, 112b | `eq:norm-minimum`, `eq:norm-minimum-bounds` |
| `eq:group-flat-endpoint` (116) | 176, 177 | 116a, 116b | `eq:flat-endpoint`, `eq:flat-endpoint-metric` |
| `eq:group-norm-diffusivity` (120) | 181, 182 | 120a, 120b | `eq:norm-diffusivity`, `eq:norm-diffusivity-bounds` |
| `eq:group-linear-profile` (121) | 183, 184 | 121a, 121b | `eq:linear-profile`, `eq:linear-profile-curvature` |
| `eq:group-log-control` (126) | 189, 190 | 126a, 126b | `eq:log-control`, `eq:log-control-log` |
| `eq:group-parabolic-rescaling` (128) | 192, 193, 194 | 128a, 128b, 128c | `eq:parabolic-rescaling`, `eq:parabolic-rescaling-deviation`, `eq:parabolic-rescaling-equation` |
| `eq:group-rescaled-log` (129) | 195, 196, 197 | 129a, 129b, 129c | `eq:rescaled-log`, `eq:rescaled-log-equation`, `eq:rescaled-log-bound` |
| `eq:group-endpoint-lapse` (134) | 202, 203, 204 | 134a, 134b, 134c | `eq:endpoint-lapse`, `eq:endpoint-lapse-lapse`, `eq:endpoint-lapse-centre` |
| `eq:group-horizon-invariance` (143) | 213, 214 | 143a, 143b | `eq:horizon-invariance`, `eq:horizon-invariance-gravity` |
| `eq:group-horizon-measure` (145) | 216, 217 | 145a, 145b | `eq:horizon-measure`, `eq:horizon-measure-measure` |
| `eq:group-horizon-asymptotics` (146) | 218, 219, 220 | 146a, 146b, 146c | `eq:horizon-asymptotics`, `eq:horizon-asymptotics-left`, `eq:horizon-asymptotics-right` |
| `eq:group-euclidean-integral` (148) | 222, 223 | 148a, 148b | `eq:euclidean-integral`, `eq:euclidean-integral-characteristic` |

- Relocated after group `eq:kappa` (137): At a simple Killing horizon the usual surface-gravity formula reduces to the magnitude of the shift derivative \cite{Wald1984,Poisson2004}.

<details>
<summary>Deleted repetitive explanations (V8 number → V9 number)</summary>

- (146) → (98a), `eq:betac`: In the comoving coordinate the profile is stationary.
- (147) → (98b), `eq:betac-shift`: The relative shift subtracts the translation speed.
- (148) → (98c), `eq:betac-one-form`: The coordinate differential verifies that the shifted one-form is unchanged by the transformation.
- (149) → (99a), `eq:g2comoving`: Expanding the shifted line element gives the stationary seed metric.
- (150) → (99b), `eq:g2comoving-norm`: The negative norm of the Killing field is its negative time-time coefficient.
- (152) → (101), `eq:square`: The completed square separates the Killing-time direction from the spatial direction wherever the norm is nonzero.
- (154) → (102b), `eq:tortoise-space`: The second differential rescales the longitudinal coordinate so the two diagonal coefficients have equal magnitude.
- (155) → (102c), `eq:tortoise-metric`: Substitution gives the conformally flat longitudinal seed.
- (156) → (103a), `eq:Rslab`: The two-dimensional conformal curvature formula gives the scalar curvature in the static chart.
- (157) → (103b), `eq:Rslab-Q`: The initial curvature quantity agrees with the rigid-profile derivative.
- (159) → (105a), `eq:Ndef`: The conformal multiplier scales the Killing norm because the Killing field is fixed.
- (160) → (105b), `eq:Ndef-metric`: Substituting this evolving norm into the static seed expresses the longitudinal metric in the same chart.
- (161) → (106a), `eq:logdiff`: The logarithmic diffusion equation follows from the conformal Ricci identity.
- (162) → (106b), `eq:logdiff-initial`: The initial value fixes the solution to the prescribed wall.
- (163) → (107), `eq:chiXc`: The chain rule converts the tortoise equation to a divergence in the comoving coordinate, which is regular at simple zeros of the initial norm.
- (164) → (108a), `eq:norm-curvature`: The curvature is obtained by differentiating the logarithmic norm in the flat static coordinates.
- (165) → (108b), `eq:norm-curvature-rate`: The longitudinal Ricci flow gives the norm rate by multiplication by negative scalar curvature.
- (166) → (109a), `eq:stationary-chain`: The tortoise differential gives the derivative conversion.
- (167) → (109b), `eq:stationary-chain-log`: The product rule applied to the norm then gives its logarithmic derivative in the original coordinate.
- (168) → (110a), `eq:riemannian-log`: The positive norm defines a Riemannian conformal metric in the analytically continued coordinates.
- (171) → (112a), `eq:norm-minimum`: The strict lower bound follows from the subluminal shift restriction.
- (172) → (112b), `eq:norm-minimum-bounds`: The initial norm lies between that bound and unity.
- (173) → (113), `eq:subluminal-range`: The constant solutions act as lower and upper barriers for the initial-value problem.
- (175) → (115), `eq:mass-initial-integral`: The expression is entirely in terms of the prescribed initial wall.
- (176) → (116a), `eq:flat-endpoint`: Dividing the far-field norm by the initial norm gives the endpoint multiplier.
- (177) → (116b), `eq:flat-endpoint-metric`: The static-chart metric then has constant coefficients and is flat.
- (179) → (118), `eq:decay`: This leading linearised coefficient follows from the second derivative at the centre of the heat kernel, not from an assumed nonlinear expansion.
- (180a) → (119a), `eq:convergence-deviation`: The first bound controls the nonlinear deviation uniformly in space.
- (180b) → (119b), `eq:convergence-curvature`: The second controls the scalar curvature, including the quadratic gradient contribution.
- (181) → (120a), `eq:norm-diffusivity`: Writing the logarithmic derivative in divergence form identifies the variable coefficient.
- (182) → (120b), `eq:norm-diffusivity-bounds`: The comparison bounds make this coefficient uniformly positive and bounded.
- (184) → (121b), `eq:linear-profile-curvature`: Linearising the curvature formula relates curvature to the second spatial derivative of that profile.
- (186) → (123), `eq:kernel-bound`: The upper bound controls the spreading of initially localised deviation by Gaussian decay in the spatial coordinate.
- (189) → (126a), `eq:log-control`: The spatial integral of the Gaussian estimate bounds the total deviation.
- (192) → (128a), `eq:parabolic-rescaling`: The rescaling changes the time and spatial coordinates with the parabolic ratio.
- (193) → (128b), `eq:parabolic-rescaling-deviation`: The rescaled deviation subtracts the same far-field constant.
- (194) → (128c), `eq:parabolic-rescaling-equation`: The rescaled evolution retains the original logarithmic diffusion form.
- (195) → (129a), `eq:rescaled-log`: The logarithmic variable is defined relative to the constant far-field norm.
- (198a) → (130a), `eq:rescaled-derivatives-first`: Differentiating the exponential once gives the first derivative.
- (198b) → (130b), `eq:rescaled-derivatives-second`: A second differentiation separates the second logarithmic derivative from the squared first derivative.
- (199a) → (131a), `eq:norm-derivatives-first`: Undoing the spatial rescaling gives the first uniform derivative bound.
- (199b) → (131b), `eq:norm-derivatives-second`: The second derivative acquires an additional inverse length factor.
- (202) → (134a), `eq:endpoint-lapse`: The limiting spatial coefficient equals the endpoint conformal multiplier.
- (203) → (134b), `eq:endpoint-lapse-lapse`: The limiting lapse is its square root by the metric decomposition.
- (204) → (134c), `eq:endpoint-lapse-centre`: At a point where the profile equals the bubble speed, the relative shift vanishes and the stated interior value follows.
- (207b) → (137b), `eq:kappa-left`: At the left horizon the norm increases into the timelike region.
- (207c) → (137c), `eq:kappa-right`: At the right horizon it decreases into the exterior.
- (208) → (138), `eq:horizon-balance`: The two integrals are the same quantity in different coordinates, and their common rate is the difference of the limiting logarithmic fluxes.
- (209) → (139), `eq:regular-lifetime`: Positivity of the common integral requires that a regular interior cannot outlast the zero of its linear balance.
- (213) → (143a), `eq:horizon-invariance`: The new spatial differential brings the longitudinal metric into static radial form.
- (214) → (143b), `eq:horizon-invariance-gravity`: The horizon limit of the radial norm derivative gives the unchanged surface gravity.
- (216) → (145a), `eq:horizon-measure`: The difference of the signed initial derivatives is the net boundary contribution.
- (217) → (145b), `eq:horizon-measure-measure`: The tortoise differential converts the evolving norm integral to the conformal-multiplier integral.
- (219) → (146b), `eq:horizon-asymptotics-left`: Inverting the left asymptotic formula produces exponential decay of the norm there.
- (220) → (146c), `eq:horizon-asymptotics-right`: The right simple zero gives the corresponding decay at positive infinity.
- (221) → (147), `eq:fluxes`: The initial norm times the tortoise differential equals the original spatial differential, so the integral equals the horizon separation.
- (223) → (148b), `eq:euclidean-integral-characteristic`: The corresponding Euler characteristic is that of a two-sphere.

</details>

## 7. The general shift

Repaired the Eulerian expansion lead-in (V8 Eq. 228 → V9 Eq. 151); the normal and material derivative now follow the correct introduction (229–230 → 152a–b). Restricted notation to new/redefined symbols; retained componentwise interpretation of D and the separate frame-rotation term. Grouped related tensor, counterexample and ansatz-preservation equations; removed duplicate vorticity wording.

**Regrouped sequences:** 16. **Removed explanatory lines:** 36.

| Group locator | V8 component number(s) | V9 component number(s) | Stable component labels |
|---|---|---|---|
| `eq:vector-ricci` (154) | 232a, 232b, 232c | 154a, 154b, 154c | `eq:vector-ricci-normal`, `eq:vector-ricci-mixed`, `eq:vector-ricci-spatial` |
| `eq:vector-adapted-connection` (156) | 234a, 234b, 234c | 156a, 156b, 156c | `eq:vector-adapted-connection-normal`, `eq:vector-adapted-connection-spatial`, `eq:vector-adapted-connection-transport` |
| `eq:vector-initial-flow` (161) | 240a, 240b, 240c | 161a, 161b, 161c | `eq:vector-initial-flow-lapse`, `eq:vector-initial-flow-spatial`, `eq:vector-initial-flow-shift` |
| `eq:vector-fixed-system` (162) | 241a, 241b, 241c | 162a, 162b, 162c | `eq:vector-fixed-system-normal`, `eq:vector-fixed-system-mixed`, `eq:vector-fixed-system-spatial` |
| `eq:vector-acceleration-ricci` (165) | 245a, 245b | 165a, 165b | `eq:vector-acceleration-ricci-normal`, `eq:vector-acceleration-ricci-spatial` |
| `eq:vector-riemann-projections` (171) | 251a, 251b, 251c | 171a, 171b, 171c | `eq:vector-riemann-projections-spatial`, `eq:vector-riemann-projections-mixed`, `eq:vector-riemann-projections-normal` |
| `eq:vector-counterexample-curvature` (174) | 256a, 256b, 256c | 174a, 174b, 174c | `eq:vector-counterexample-curvature-normal-mixed`, `eq:vector-counterexample-curvature-spatial`, `eq:vector-counterexample-curvature-scalar` |
| `eq:group-vector-gradient` (150) | 225, 226, 227 | 150a, 150b, 150c | `eq:vector-gradient`, `eq:vector-gradient-strain`, `eq:vector-gradient-curl` |
| `eq:group-vector-material-normal` (152) | 229, 230 | 152a, 152b | `eq:vector-material-normal`, `eq:vector-material-derivative` |
| `eq:group-vector-ricci-traces` (157) | 235, 236 | 157a, 157b | `eq:vector-ricci-traces`, `eq:vector-ricci-traces-scalar` |
| `eq:group-vector-gradient-acceleration` (164) | 243, 244 | 164a, 164b | `eq:vector-gradient-acceleration`, `eq:vector-gradient-acceleration-strain` |
| `eq:group-vector-counterexample-strain` (173) | 253, 254, 255 | 173a, 173b, 173c | `eq:vector-counterexample-strain`, `eq:vector-counterexample-strain-strain`, `eq:vector-counterexample-strain-curl` |
| `eq:group-vector-kasner-shift` (176) | 258, 259 | 176a, 176b | `eq:vector-kasner-shift`, `eq:vector-kasner-shift-constraints` |
| `eq:group-vector-kasner-invariant` (180) | 263, 264 | 180a, 180b | `eq:vector-kasner-invariant`, `eq:vector-kasner-invariant-invariant` |
| `eq:group-vector-schwarzschild-pg` (181) | 265, 266 | 181a, 181b | `eq:vector-schwarzschild-pg`, `eq:vector-schwarzschild-pg-metric` |
| `eq:group-vector-preserved-ansatz` (183) | 268, 269, 270 | 183a, 183b, 183c | `eq:vector-preserved-ansatz`, `eq:vector-preserved-ansatz-spatial`, `eq:vector-preserved-ansatz-ricci` |

- Relocated after group `eq:vector-acceleration-ricci` (165): The trace of the gradient evolution gives the normal Ricci projection in terms of coordinate acceleration and curl. Substitution of the strain rate gives the spatial projection.

<details>
<summary>Deleted repetitive explanations (V8 number → V9 number)</summary>

- (225) → (150a), `eq:vector-gradient`: The Cartesian velocity-gradient matrix records the first spatial derivatives of the shift.
- (226) → (150b), `eq:vector-gradient-strain`: Its symmetric part is the strain controlling extrinsic curvature.
- (228) → (151), `eq:vector-material`: The trace of the strain is the divergence of the shift.
- (229) → (152a), `eq:vector-material-normal`: The normal follows the shifted coordinate velocities.
- (232a) → (154a), `eq:vector-ricci-normal`: The normal projection measures expansion focusing and strain.
- (232b) → (154b), `eq:vector-ricci-mixed`: The mixed projection depends on the spatial curl through the curl-curl identity.
- (232c) → (154c), `eq:vector-ricci-spatial`: The spatial projection couples strain evolution, expansion and adapted-frame rotation.
- (234a) → (156a), `eq:vector-adapted-connection-normal`: The spatial derivative of the normal is determined by strain.
- (234b) → (156b), `eq:vector-adapted-connection-spatial`: Metric compatibility fixes the normal component of the spatial frame derivative.
- (234c) → (156c), `eq:vector-adapted-connection-transport`: Transport along the normal rotates the spatial frame according to the antisymmetric gradient.
- (235) → (157a), `eq:vector-ricci-traces`: Tracing the spatial projection eliminates the commutator.
- (236) → (157b), `eq:vector-ricci-traces-scalar`: Combining the spatial trace with the negative normal projection gives the spacetime scalar curvature.
- (237) → (158), `eq:vector-tracefree-strain`: Subtracting one third of the trace from the diagonal isolates the shear contribution.
- (240a) → (161a), `eq:vector-initial-flow-lapse`: The initial lapse rate equals the normal Ricci projection.
- (240b) → (161b), `eq:vector-initial-flow-spatial`: The spatial metric changes according to minus twice the spatial Ricci projection.
- (240c) → (161c), `eq:vector-initial-flow-shift`: The shift rate is twice the mixed projection, equivalently minus the spatial curl-curl operator.
- (241a) → (162a), `eq:vector-fixed-system-normal`: Vanishing normal Ricci curvature gives the expansion equation.
- (241b) → (162b), `eq:vector-fixed-system-mixed`: Vanishing mixed curvature imposes a curl-curl condition.
- (241c) → (162c), `eq:vector-fixed-system-spatial`: Vanishing spatial curvature gives the tensor equation for strain.
- (251a) → (171a), `eq:vector-riemann-projections-spatial`: The spatial projection is quadratic in strain, as in the Gauss relation.
- (251b) → (171b), `eq:vector-riemann-projections-mixed`: The mixed projection differentiates the antisymmetric gradient.
- (251c) → (171c), `eq:vector-riemann-projections-normal`: The normal projection contains both the strain rate and its quadratic contribution.
- (253) → (173a), `eq:vector-counterexample-strain`: Direct evaluation shows that the coordinate acceleration vanishes.
- (254) → (173b), `eq:vector-counterexample-strain-strain`: The spatial gradient is isotropic with the indicated strain eigenvalue.
- (255) → (173c), `eq:vector-counterexample-strain-curl`: The antisymmetric gradient is zero.
- (256a) → (174a), `eq:vector-counterexample-curvature-normal-mixed`: Substitution into the Ricci projections gives zero normal and mixed components.
- (256b) → (174b), `eq:vector-counterexample-curvature-spatial`: The spatial Ricci projection remains nonzero.
- (256c) → (174c), `eq:vector-counterexample-curvature-scalar`: Tracing the Ricci tensor gives the nonzero scalar curvature.
- (258) → (176a), `eq:vector-kasner-shift`: The shift is diagonal in the Cartesian coordinates.
- (259) → (176b), `eq:vector-kasner-shift-constraints`: The two Kasner constraints fix the vacuum exponents.
- (263) → (180a), `eq:vector-kasner-invariant`: These exponents supply a nonflat member of the Kasner family.
- (264) → (180b), `eq:vector-kasner-invariant-invariant`: The quadratic Riemann invariant computed for this choice demonstrates nonzero curvature.
- (265) → (181a), `eq:vector-schwarzschild-pg`: The radial shift is directed inward in the sign convention of this article.
- (268) → (183a), `eq:vector-preserved-ansatz`: Preservation of unit lapse requires its rate to vanish.
- (269) → (183b), `eq:vector-preserved-ansatz-spatial`: Preservation of the flat spatial metric requires its rate to vanish as well.
- (270) → (183c), `eq:vector-preserved-ansatz-ricci`: The initial-rate relations imply the corresponding normal and spatial Ricci projections vanish.

</details>

## 8. Data availability

Removed the Notation paragraph that repeated folder names; retained repository, reproduction and appendix links.

**Regrouped sequences:** 0. **Removed explanatory lines:** 0.

## 9. Discussion

Removed the redundant Notation paragraph. Retained the discussion, acknowledgements and declarations.

**Regrouped sequences:** 0. **Removed explanatory lines:** 0.

## A. Tensor components

Reduced notation to the frame transformation and flow-derivative convention. Regrouped tensor-component definitions, projections and invariants without changing their expressions.

**Regrouped sequences:** 5. **Removed explanatory lines:** 12.

| Group locator | V8 component number(s) | V9 component number(s) | Stable component labels |
|---|---|---|---|
| `eq:source-projections-app` (188) | 277a, 277b | 188a, 188b | `eq:source-projections-app-normal`, `eq:source-projections-app-longitudinal` |
| `eq:adm-component-identities` (189) | 278a, 278b, 278c | 189a, 189b, 189c | `eq:adm-component-identities-space`, `eq:adm-component-identities-mixed`, `eq:adm-component-identities-time` |
| `eq:planar-invariants-app` (193) | 282a, 282b, 282c | 193a, 193b, 193c | `eq:planar-invariants-app-scalar`, `eq:planar-invariants-app-ricci-square`, `eq:planar-invariants-app-riemann-square` |
| `eq:group-inverse-metric-app` (185) | 272, 273 | 185a, 185b | `eq:inverse-metric-app`, `eq:inverse-metric-app-inverse` |
| `eq:group-frame-transform-app` (186) | 274, 275 | 186a, 186b | `eq:frame-transform-app`, `eq:frame-transform-app-projection` |

<details>
<summary>Deleted repetitive explanations (V8 number → V9 number)</summary>

- (272) → (185a), `eq:inverse-metric-app`: Expanding the shifted line element gives the covariant matrix.
- (274) → (186a), `eq:frame-transform-app`: The columns of this matrix are the adapted frame vectors in coordinate components.
- (275) → (186b), `eq:frame-transform-app-projection`: Contracting the coordinate Ricci tensor with two frame vectors gives its adapted-frame components.
- (277a) → (188a), `eq:source-projections-app-normal`: The normal projection is proportional to the squared transverse shift gradient.
- (277b) → (188b), `eq:source-projections-app-longitudinal`: The longitudinal projection has a different coefficient, distinguishing the two source equations.
- (278a) → (189a), `eq:adm-component-identities-space`: The spatial block is the induced spatial metric.
- (278b) → (189b), `eq:adm-component-identities-mixed`: The mixed components contain the shift with the chosen negative sign.
- (278c) → (189c), `eq:adm-component-identities-time`: The temporal coefficient contains both the lapse and the squared spatial shift.
- (279) → (190), `eq:spatial-rate-app`: The spatial block of the Ricci-flow equation directly gives the rate of the induced metric.
- (282a) → (193a), `eq:planar-invariants-app-scalar`: The scalar curvature is twice the planar curvature quantity.
- (282b) → (193b), `eq:planar-invariants-app-ricci-square`: Contracting two Ricci tensors gives the second invariant.
- (282c) → (193c), `eq:planar-invariants-app-riemann-square`: The two-dimensional Riemann identity fixes the quadratic Riemann invariant.

</details>

## B. Symbolic and numerical verification

Reduced notation to the reference length, rather than repeating symbols already defined. Preserved numerical reporting; refreshed external equation lookup in src/equations.py.

**Regrouped sequences:** 0. **Removed explanatory lines:** 0.

## C. Notation

Removed the redundant Notation paragraph, including the nonexistent “section notes below” reference. Retained the glossary and its cross-references.

**Regrouped sequences:** 0. **Removed explanatory lines:** 0.

## Additional prose-operation register

The following records the explicit prose changes and relocations outside the automatic deletion register. This includes notation inventories; citations moved into an adjacent lead-in; correction of reference locators; and removal of literal repetitions. No displayed relation was edited.

- **Section 7 expansion lead-in.** Replaced: The trace of $S$ is the Eulerian expansion. The derivative along the future-pointing normal field is → The trace of $S$ is the Eulerian expansion,
- **Section 7 normal/material lead-in.** Replaced: \label{eq:vector-material} \ee \be → \label{eq:vector-material} \ee The future-pointing normal field and the material derivative along it are \be
- **Remove duplicated derivative explanation.** Removed: Acting on Cartesian components along this normal defines the material derivative.
- **Restore formal conservation statement.** Replaced: This integral is independent of $\lambda$. Evaluating it on the initial slice and using the tortoise differential gives → This integral is independent of $\lambda$ and is given by
- **Distinguish a zero of the Jacobian from loss of monotonicity.** Replaced: Attainment locates a focal point inside the domain. → The first vanishing of the characteristic Jacobian determines the onset of a focal point; attainment locates that point inside the domain.
- **Variable-coefficient kernel is not a convolution.** Replaced: The fundamental solution represents the deviation as a convolution with its initial data. The Gaussian bound then gives → The Gaussian bound for this integral representation then gives
- **Kernel terminology.** Replaced: The Gaussian convolution tends to zero at spatial infinity → The integral against the Gaussian-bounded kernel tends to zero at spatial infinity
- **Reference both rigid-profile definitions.** Replaced: with $B=v_s f_{\rm ev}$ in Eq.~\eqref{eq:rigid-even-profile}. → with $B=v_s f_{\rm ev}$ in Eqs.~\eqref{eq:rigid-even-profile} and~\eqref{eq:rigid-even-profile-rigid}.
- **Cite both bounds in cutoff argument.** Replaced: and using Eq.~\eqref{eq:log-control} gives → and using Eqs.~\eqref{eq:log-control} and~\eqref{eq:log-control-log} gives
- **Reference strain evolution in flatness proof.** Replaced: vanishes by Eq.\,\eqref{eq:vector-gradient-acceleration} with zero acceleration → vanishes by Eq.\,\eqref{eq:vector-gradient-acceleration-strain} with zero acceleration
- **Clarify caustic versus curvature singularity.** Replaced: At $J=0$ the synchronous chart fails, while inertial coordinates remain regular \cite{SmarrYork1978}. → At $J=0$ the synchronous parametrisation fails; this need not be a singularity of the underlying Minkowski geometry \cite{SmarrYork1978}.
- **Remove repeated rigid-profile explanation.** Removed: This recovers the rigid-profile calculation in Eq.~\eqref{eq:rigid-planar} for any smooth $B$.
- **Notation: Notation.** Removed: \noindent\textbf{Notation.} This global table collects symbols across sections; meanings that depend on context are identified in the relevant section and in the section notes below. A ring denotes seed quantities, whereas the subscript zero on $\beta_0$ denotes a characteristic initial profile.
- **Notation: Symbolic and numerical verification.** Replaced: \noindent\textbf{Notation.} $\mathcal M$ is the subluminal excess Killing norm, $R_{\rm b}$ the reference wall radius, $\lambda$ the flow parameter and $\lambda_\star$ the interior extinction parameter; $Q$ is the initial planar curvature quantity. The file names identify the stored tables rather than new mathematical quantities. → \noindent\textbf{Notation.} $R_{\rm b}$ is used as the reference length for the numerical experiment; all other symbols retain their definitions in the main text.
- **Notation: Tensor components.** Replaced: \noindent\textbf{Notation.} $g_{\mu\nu},g^{\mu\nu}$ denote the coordinate metric and inverse, $E^\mu{}_{\hat A}$ the adapted-frame transformation, $R,G$ the curvature scalar and Einstein tensor (with indices for tensor components), $Q,q,C_a,\Delta_\perp$ the scalar-shift quantities of Section~\ref{sec:scalar}. The lapse, shift and induced metric are $\alpha,\beta^i,h_{ij}$; a comma followed by $\lambda$ denotes a flow derivative at the initial metric in the rate calculation. → \noindent\textbf{Notation.} $E^\mu{}_{\hat A}$ denotes the adapted-frame transformation. A comma followed by $\lambda$ denotes a flow derivative evaluated at the initial metric in the rate calculation.
- **Notation: Discussion.** Removed: \noindent\textbf{Notation.} $Q$ is the planar curvature quantity, $\lambda$ the flow parameter, $\mathcal N$ the negative Killing norm, $\lambda_\star$ the superluminal interior extinction parameter and $S,W$ the symmetric and antisymmetric spatial shift gradients. The lapse and spatial metric refer to the same decomposition as in Section~\ref{sec:geometry}.
- **Notation: Data availability.** Removed: \noindent\textbf{Notation.} The names \texttt{src} and \texttt{assets} refer to the calculation scripts and generated evidence, respectively; the verification record uses the equation labels of this manuscript.
- **Notation: The general shift.** Replaced: \noindent\textbf{Notation.} $\boldsymbol\beta$ is the sign-reversed vector shift; $\mathsf L$ is its Cartesian gradient, $S,W$ the symmetric and antisymmetric parts, $\Sigma$ the trace-free strain and $\theta=\tr S$ the expansion. $D$ is the material derivative, $n$ the normal and $\mathbf a$ the coordinate acceleration. The brackets $[S,W]$ denote a matrix commutator, $I$ is the identity matrix (not a time interval), $e_i$ an adapted spatial frame vector and $s_i$ strain eigenvalues. $p_i$ are Kasner exponents, $q_i$ transformed spatial coordinates (not the squared transverse gradient), $t_0$ a constant time scale, $M$ Schwarzschild mass (not $\mathcal M$), $r$ the radial coordinate and $\dd\Omega^2$ the unit-sphere line element. The flow parameter is $\lambda$ and $\alpha,h_{ij}$ the lapse and spatial metric. → \noindent\textbf{Notation.} $\mathsf L$ denotes the Cartesian shift-gradient matrix, $W$ its antisymmetric part and $\Sigma$ the trace-free strain. Here $D$ acts on Cartesian components of the general vector shift, extending its longitudinal use in Section~\ref{sec:planar}. $\mathbf a$ is coordinate acceleration, $[S,W]$ a matrix commutator, $I$ the identity matrix (unlike the time interval in Section~\ref{sec:planar}), $e_i$ an adapted spatial vector and $s_i$ strain eigenvalues. $p_i,q_i$ denote Kasner exponents and transformed coordinates; the latter are distinct from $q$, the squared transverse gradient. $M$ denotes Schwarzschild mass, distinct from $\mathcal M$ in Section~\ref{sec:stationary-walls}.
- **Notation: Stationary walls and logarithmic diffusion.** Replaced: \noindent\textbf{Notation.} $\mathring{g}_2$ is the fixed longitudinal seed and $g_2(\lambda)$ its evolving counterpart; $\chi$ is the multiplier, $\mathring{Q}$ half the seed curvature, $B$ the stationary shift profile and $\beta_c=B-v_s$ the comoving seed shift. The Killing field is $\mathcal T$, the negative norms are $\mathcal N_0$ initially, $\mathcal N$ during the flow, $\mathcal N_\infty$ at infinity and $\mathcal N_{\min}$ the positive lower bound where applicable. $X_c,X_*,\tau_*$ are the comoving coordinate, tortoise coordinate and Killing time; $\tau_{\rm obs}$ is observer proper time and $\tau_E$ the Euclidean time. $\delta$ is the excess over the far-field norm, $\mathcal M$ its conserved integral in the subluminal case and $\mathcal G$ the fundamental solution. $C,c,C_1,C_2$ denote estimate constants (here $c$ is not the speed of light), $K$ the cutoff radius (not extrinsic curvature), $\psi_K$ the cutoff, $\ell$ the rescaling length, $\hat X,\hat\lambda$ the rescaled coordinates and $w$ the rescaled logarithmic deviation. $X_\pm,\kappa_\pm,L_h$ are the horizons, gravities and separation; $\varrho$ is the static radial coordinate, $A_\pm$ asymptotic coefficients, $\lambda_\star$ the extinction parameter, $\Lambda_{\rm reg}$ the regular-flow upper endpoint and $\chi_{\rm E}$ the Euler characteristic. → \noindent\textbf{Notation.} $B$ denotes the stationary shift profile and $\beta_c=B-v_s$ its comoving shift. $\mathcal N_0,\mathcal N,\mathcal N_\infty,\mathcal N_{\min}$ denote the initial, evolving, far-field and lower-bound values of the negative squared Killing norm. $X_*,\tau_*$ are the tortoise coordinate and Killing time. $\delta,\mathcal M$ denote the subluminal excess and its conserved integral. The horizon locations, surface gravities and separation are $X_\pm,\kappa_\pm,L_h$; $\lambda_\star$ is the interior extinction parameter and $\Lambda_{\rm reg}$ the upper endpoint of regular flow.
- **Notation: The planar flow is conformal.** Replaced: \noindent\textbf{Notation.} The flow multiplies the initial longitudinal metric $\mathring{g}_2$ by the positive conformal factor $\chi(\lambda,t,x)$, with $\chi(0)=1$; $g_2(\lambda)$ denotes the evolving metric, $u=\tfrac12\log\chi$, $\mathring{\beta}$ the seed shift, $\mathring{Q}$ half the seed scalar curvature and $\mathring{\Box}$ the seed wave operator. The ring distinguishes a fixed spacetime metric and its associated fields from the characteristic initial profile $\beta_0(\xi)$ of Section~\ref{sec:planar}, which is specified on a single time slice. The scalar test function is $\psi$, the affine gradient $\gamma$, and $\lambda_{\max}$ the upper limit of the flow interval. → \noindent\textbf{Notation.} The fixed longitudinal seed is $\mathring{g}_2$, with shift $\mathring{\beta}$, half scalar curvature $\mathring{Q}$ and wave operator $\mathring{\Box}$. The evolving factor is $g_2(\lambda)$; $\chi$ is its positive conformal multiplier and $u$ its half logarithm. A ring labels a fixed spacetime seed, unlike $\beta_0(\xi)$, the characteristic initial profile of Section~\ref{sec:planar}. The scalar test function is $\psi$, the affine gradient $\gamma$ and the upper flow-interval limit $\lambda_{\max}$.
- **Notation: Leaving the Alcubierre ansatz.** Replaced: \noindent\textbf{Notation.} $\beta$ is the scalar longitudinal shift, $\vartheta^{\hat A}$ its initial orthonormal coframe, $D$ the normal derivative, $Q$ the longitudinal curvature function, $q$ the squared transverse shift gradient, $C_a$ the mixed auxiliary components and $\Delta_\perp$ the transverse Laplacian. The indices $a,b$ run over $y,z$. The lapse $\alpha$, spatial metric $h_{ij}$ and shift $\boldsymbol\beta$ are differentiated in the flow parameter $\lambda$; the vertical bar with subscript zero denotes evaluation on the initial metric. → \noindent\textbf{Notation.} $C_a$ denotes the mixed auxiliary components and $\Delta_\perp$ the transverse Laplacian. A vertical bar with subscript zero denotes evaluation at the initial metric. Here $Q$ retains the definition in Section~\ref{sec:planar} without imposing planarity.
- **Notation: The planar sector.** Replaced: \noindent\textbf{Notation.} $g_2$ denotes the planar longitudinal metric, $Q$ its half scalar curvature, $P_\perp$ the transverse pressure, $A,B$ longitudinal coordinate indices and hatted indices orthonormal-frame indices. The coframe, connection and curvature forms are $\vartheta,\omega,\Omega$, $\theta=\beta_x$ the expansion and $D=\partial_t+\beta\partial_x$ the normal derivative. The rapidity is $\phi$; $\eta$ is the Jacobi connecting field (not the frame metric $\eta_{\hat A\hat B}$), $e$ the longitudinal frame vector and $L$ the separation. The physical-time interval is $I$, the domain $U$, $F$ the Burgers forcing, $b$ the translation and $H$ the rapidity offset. Tildes indicate translated coordinates; $T,X$ are inertial coordinates. $\xi$ and $\zeta$ label initial positions, $I_0$ is their interval, $\beta_0$ the initial characteristic profile, $J$ the characteristic Jacobian, $\Phi_{t_{\rm f}}$ the pre-caustic map, $m$ the minimum initial derivative, $t_c$ the caustic time and $t_{\rm f}$ a pre-caustic time bound. $X_c$ is the comoving coordinate, $f_{\rm ev}$ the even profile and $\beta_{\rm rigid}$ the rigid shift. → \noindent\textbf{Notation.} $g_2,Q,P_\perp$ denote the longitudinal metric, half its scalar curvature and transverse pressure. Longitudinal coordinate indices are $A,B$ and hatted indices are frame indices. The coframe, connection and curvature forms are $\vartheta,\omega,\Omega$; $D$ is the derivative along $n$, here with one longitudinal shift. $\phi$ is rapidity, $\eta$ the Jacobi connecting field (unlike the frame metric $\eta_{\hat A\hat B}$), $e$ a spatial frame vector and $L$ the Jacobi separation. The time interval $I$ and domain $U$ delimit the planar solution; $F,b,H$ denote the Burgers forcing, translation and rapidity offset. The characteristic label and initial profile are $\xi,\beta_0$; $J$ denotes the characteristic Jacobian. $T,X$ are inertial coordinates; tildes denote translated coordinates.
- **Notation: Geometry and flow.** Replaced: \noindent\textbf{Notation.} $x^\mu=(t,x,y,z)$ are spacetime coordinates; Greek indices are spacetime indices, Latin indices spatial indices and $a,b$ transverse indices. The metric and inverse are $g_{\mu\nu}$ and $g^{\mu\nu}$, $\Gamma^\rho{}_{\mu\nu}$ denotes the Levi--Civita connection, $R^\rho{}_{\sigma\mu\nu}$ the Riemann tensor, $R_{\mu\nu}$ its Ricci contraction and $R$ its trace. The Einstein and stress-energy tensors are $G_{\mu\nu}$ and $T_{\mu\nu}$, and $\Lambda$ is the cosmological constant. The lapse, spatial metric, sign-reversed shift and conventional shift are $\alpha,h_{ij},\beta^i,\bar\beta^i$; $n,n^\flat$ are the unit normal and its dual, $K_{ij}$ the extrinsic curvature, $\mathcal D$ the spatial covariant derivative, $S_{ij}$ the strain and $\theta$ the expansion. The wall quantities are $x_s,v_s,r_s,f,R_{\rm b},\sigma$ (centre, speed, radial distance, profile, radius and inverse thickness), $\mathcal E$ the normal energy density and $q$ the squared transverse shift gradient. The flow parameter is $\lambda$; $k_{\mu\nu},\varpi,\mathbf p$ are the linear metric perturbation, frequency and spatial wave vector. The comoving coordinate is $X_c$, its Killing field $\mathcal T$, and $\tau$ the continued time coordinate. → \noindent\textbf{Notation.} $g_{\mu\nu}$, $g^{\mu\nu}$, $\Gamma^\rho{}_{\mu\nu}$, $R^\rho{}_{\sigma\mu\nu}$ and $R_{\mu\nu}$ denote the metric, inverse, connection and curvature tensors. $G_{\mu\nu},T_{\mu\nu},\Lambda$ denote the Einstein tensor, stress-energy tensor and cosmological constant. The lapse, induced metric and sign-reversed and conventional shifts are $\alpha,h_{ij},\beta^i,\bar\beta^i$; $n,n^\flat,K_{ij},\mathcal D,S_{ij},\theta$ are the normal, its dual, extrinsic curvature, spatial derivative, strain and expansion. Wall parameters $x_s,v_s,r_s,f,R_{\rm b},\sigma$ describe the centre, speed, radius argument, profile, radius and inverse thickness. $\mathcal E$ denotes Eulerian energy density; $q$ denotes the squared transverse shift gradient. The auxiliary flow parameter is $\lambda$; $k_{\mu\nu},\varpi,\mathbf p$ denote a linear perturbation, physical-time frequency and spatial wave vector; $X_c,\mathcal T$ are the comoving coordinate and Killing field.
- **Notation: Introduction.** Removed: \noindent\textbf{Notation.} $t$ is physical time, $\lambda$ the auxiliary flow parameter, $g$ the spacetime metric and $R$ its scalar curvature. The shift is $\beta$ in the longitudinal direction and $\boldsymbol\beta$ in three spatial dimensions; $v_s$ is the signed wall speed. The negative Killing norm is $\mathcal N$, with far-field value $\mathcal N_\infty$; $\kappa_\pm$ are the horizon surface gravities and $L_h$ their separation. The units are geometrised, with $G$ Newton's constant and $c$ the speed of light.
- **Define kernel and estimate constants at first use.** Replaced: Aronson's estimate for the fundamental solution $\mathcal G$ of the resulting linear equation, building on Nash's regularity theory → Let $\mathcal G$ be the fundamental solution of this linear equation and let $C,c>0$ denote estimate constants depending only on $\mathcal N_\infty$ (here $c$ is not the speed of light). Aronson's estimate, building on Nash's regularity theory
- **Avoid repeated constants definition.** Replaced: Bounded measurable coefficients suffice. Here and below $C,c>0$ depend only on $\mathcal N_\infty$. Representing the solution by this kernel gives → Bounded measurable coefficients suffice. Representing the solution by this kernel gives
- **Define cutoff radius in proof.** Replaced: For $K>0$ choose a smooth function → For a cutoff radius $K>0$ choose a smooth function
- **Define rescaled coordinates and scale.** Replaced: We set $\ell=\sqrt\lambda$ and define → We set $\ell=\sqrt\lambda$ as the parabolic length scale and define the rescaled coordinates $\hat\lambda,\hat X$ through
- **Define log deviation in proof.** Replaced: The logarithm puts the equation in a form suitable for the linear Schauder estimate. We have → The rescaled logarithmic deviation $w$ puts the equation in a form suitable for the linear Schauder estimate:
- **Section 5 lead-in.** Replaced: The unit-lapse shift seed and its curvature quantity are → In the form of Eq.~\eqref{eq:product-longitudinal}, the unit-lapse shift seed and its curvature quantity are
- **Remove redundant seed explanation while retaining reference.** Removed: This is the two-dimensional longitudinal metric with unit lapse and shift $\mathring{\beta}(t,x)$, in the same form as Eq.~\eqref{eq:product-longitudinal}.
- **Remove repeated seed curvature explanation.** Removed: The seed curvature quantity is the longitudinal derivative of its coordinate acceleration.
- **Join Jacobi lead-in and cited explanation.** Replaced: The curvature convention of Eq.\,\eqref{eq:curvature-convention} gives the Jacobi equation → With the curvature convention of Eq.\,\eqref{eq:curvature-convention}, the standard Jacobi equation and its covariant derivative are \cite{Wald1984,Poisson2004}
- **Move Jacobi citations into lead-in.** Removed: The standard geodesic-deviation equation relates relative acceleration to curvature \cite{Wald1984,Poisson2004}.
- **Remove tautological derivative explanation.** Removed: The derivative along the normal is covariant, so it acts on tangent vectors rather than just their coordinate components.
- **Move completed-square interpretation before differential definitions.** Replaced: the Killing time $\tau_*$ and the tortoise coordinate $X_*$ by → the Killing time $\tau_*$ and the tortoise coordinate $X_*$, with the first differential absorbing the mixed term \cite{Wald1984,Poisson2004}:
- **Regroup transformed chart equations.** Removed: The first differential absorbs the mixed term in the completed square \cite{Wald1984,Poisson2004}.
- **Integrate heat-kernel explanation into lead-in.** Replaced: profile, and linearising Eq.~\eqref{eq:norm-curvature} gives its curvature, → profile from the heat kernel \cite{Evans2010}; linearising Eq.~\eqref{eq:norm-curvature} gives its curvature:
- **Regroup linearised profile and curvature.** Removed: The heat kernel of the linearised equation determines the leading Gaussian profile \cite{Evans2010}.
- **Remove repeated rescaled coefficient explanation.** Removed: The chain rule yields a linear equation with the rescaled reciprocal norm as coefficient.
- **Keep one mathematical justification after rescaled relations.** Replaced: Concavity of the logarithm again controls its size. → The last bound follows from concavity of the logarithm.
- **Complete gradient lead-in.** Replaced: the velocity gradient satisfies → the velocity gradient and its symmetric part satisfy
- **Regroup gradient and strain rates.** Removed: Differentiating coordinate acceleration requires commuting the material and spatial derivatives.
- **Retain one derivational explanation.** Replaced: Taking the symmetric part gives the strain rate; the mixed symmetric and antisymmetric products cancel. → Commuting the material and spatial derivatives gives the first identity; the mixed symmetric and antisymmetric products cancel in the second.
- **Remove duplicate horizon asymptotic explanation.** Removed: Integrating the reciprocal of the simple-zero expansion gives logarithmic divergence of the tortoise coordinate.
- **Integrate Gauss--Bonnet citation into lead-in.** Replaced: The scalar curvature integral over the resulting closed surface is → Gauss--Bonnet for the resulting closed surface gives the scalar curvature integral and Euler characteristic \cite{Wald1984}:
- **Regroup topological integral.** Removed: Integrating the scalar curvature over the regular Euclidean period gives the Gauss--Bonnet value \cite{Wald1984}.
- **Remove repeated vorticity distinction (retained below).** Removed: Its antisymmetric part describes spatial curl and is distinct from congruence vorticity.

## Full label map (V8 → V9)

The stable labels allow source and verification locators to be reconciled even when an equation was not itself regrouped. The original 374 equation labels are listed below.

| Stable label | V8 | V9 |
|---|---:|---:|
| `eq:christoffel` | 1 | 1 |
| `eq:curvature-convention` | 2 | 2 |
| `eq:curvature-contractions` | 3 | 3a |
| `eq:curvature-contractions-scalar` | 4 | 3b |
| `eq:einstein-convention` | 5 | 4 |
| `eq:einstein-tensor-definition` | 5a | 4a |
| `eq:einstein-field-equation` | 5b | 4b |
| `eq:adm-metric` | 6 | 5 |
| `eq:initial-class` | 7 | 6 |
| `eq:initial-lapse` | 7a | 6a |
| `eq:initial-spatial-metric` | 7b | 6b |
| `eq:initial-normal-vector` | 7c | 6c |
| `eq:initial-normal-covector` | 7d | 6d |
| `eq:alcubierre-profile` | 8 | 7 |
| `eq:bubble-speed` | 8a | 7a |
| `eq:bubble-radius` | 8b | 7b |
| `eq:shape` | 9 | 8 |
| `eq:alcubierre-original-metric` | 10 | 9a |
| `eq:alcubierre-original-metric-shift` | 11 | 9b |
| `eq:thesis-shift-convention` | 12 | 10a |
| `eq:thesis-shift-convention-vector` | 13 | 10b |
| `eq:one-shift` | 14 | 11 |
| `eq:extrinsic-geometric-definition` | 15 | 12a |
| `eq:extrinsic-geometric-definition-curvature` | 16 | 12b |
| `eq:extrinsic-coordinate-definition` | 17 | 13 |
| `eq:extrinsic-flat-slices` | 18 | 14 |
| `eq:extrinsic-strain-expansion` | 19 | 15a |
| `eq:extrinsic-strain-expansion-expansion` | 20 | 15b |
| `eq:energy-auxiliary-definitions` | 21 | 16a |
| `eq:energy-auxiliary-definitions-gradient` | 22 | 16b |
| `eq:energy-original` | 23 | 17 |
| `eq:energy-contraction` | 23a | 17a |
| `eq:energy-radial` | 23b | 17b |
| `eq:ricci-flow` | 24 | 18a |
| `eq:ricci-flow-initial` | 25 | 18b |
| `eq:lorentzian-principal-operator` | 26 | 19 |
| `eq:lorentzian-linear-flow` | 27 | 20 |
| `eq:lorentzian-fourier-growth` | 28 | 21 |
| `eq:comoving-coordinate` | 29 | 22 |
| `eq:comoving-killing-norm` | 30 | 23 |
| `eq:naive-euclidean-continuation` | 31 | 24 |
| `eq:spatial-flow-zero` | 32 | 25a |
| `eq:spatial-flow-zero-metric` | 33 | 25b |
| `eq:planar-transverse-source` | 34 | 26 |
| `eq:product` | 35 | 27 |
| `eq:product-tensor` | 35a | 27a |
| `eq:product-longitudinal` | 35b | 27b |
| `eq:Q-definition` | 36 | 28 |
| `eq:planar-ricci` | 37 | 29 |
| `eq:planar-ricci-components` | 37a | 29a |
| `eq:planar-ricci-transverse` | 37b | 29b |
| `eq:planar-ricci-scalar` | 37c | 29c |
| `eq:two-dimensional-riemann` | 38 | 30 |
| `eq:two-dimensional-riemann-tensor` | 38a | 30a |
| `eq:two-dimensional-riemann-scalar` | 38b | 30b |
| `eq:planar-einstein` | 39 | 31 |
| `eq:planar-einstein-longitudinal` | 39a | 31a |
| `eq:planar-einstein-transverse` | 39b | 31b |
| `eq:planar-coframe-metric` | 40 | 32 |
| `eq:cartan1` | 41 | 33a |
| `eq:cartan-metric-compatibility` | 42 | 33b |
| `eq:cartan2` | 43 | 33c |
| `eq:planar-coframe-derivatives` | 44 | 34a |
| `eq:planar-coframe-derivatives-space` | 45 | 34b |
| `eq:planar-coframe-derivatives-time-derivative` | 46 | 34c |
| `eq:planar-coframe-derivatives-space-derivative` | 47 | 34d |
| `eq:omega` | 48 | 35a |
| `eq:omega-expansion` | 49 | 35b |
| `eq:planar-derivative` | 50 | 36 |
| `eq:Omega` | 51 | 37 |
| `eq:planar-raychaudhuri` | 52 | 38a |
| `eq:planar-raychaudhuri-expansion` | 53 | 38b |
| `eq:planar-rapidity-potential` | 54 | 39a |
| `eq:planar-rapidity-potential-space` | 55 | 39b |
| `eq:planar-rapidity-potential-time` | 56 | 39c |
| `eq:jacobi-connecting-field` | 57 | 40a |
| `eq:jacobi-connecting-field-commutator` | 58 | 40b |
| `eq:jacobi-frame` | 59 | 41 |
| `eq:jacobi-frame-normal` | 59a | 41a |
| `eq:jacobi-frame-space` | 59b | 41b |
| `eq:jacobi-frame-orthogonal` | 59c | 41c |
| `eq:jacobi-frame-transport` | 59d | 41d |
| `eq:jacobi-length` | 60 | 42a |
| `eq:jacobi-length-length` | 61 | 42b |
| `eq:jacobi-equation` | 62 | 43a |
| `eq:jacobi-equation-covariant-derivative` | 63 | 43b |
| `eq:tidal` | 64 | 44 |
| `eq:tidal-curvature` | 64a | 44a |
| `eq:tidal-separation` | 64b | 44b |
| `eq:forced-burgers` | 65 | 45 |
| `eq:translation-definition` | 66 | 46 |
| `eq:translation-ode` | 66a | 46a |
| `eq:translation-origin` | 66b | 46b |
| `eq:translation-velocity` | 66c | 46c |
| `eq:translation-integral` | 66d | 46d |
| `eq:translated-chart` | 67 | 47 |
| `eq:translated-time` | 67a | 47a |
| `eq:translated-coordinates` | 67b | 47b |
| `eq:translated-shift` | 67c | 47c |
| `eq:translation-chain-rule` | 68 | 48 |
| `eq:translation-chain-rule-time` | 68a | 48a |
| `eq:translation-chain-rule-space` | 68b | 48b |
| `eq:remove-forcing` | 69 | 49 |
| `eq:remove-forcing-metric` | 69a | 49a |
| `eq:remove-forcing-equation` | 69b | 49b |
| `eq:chart-T` | 70 | 50a |
| `eq:chart-X` | 71 | 50b |
| `eq:chart-integrability-new` | 72 | 51 |
| `eq:chart-integrability-space` | 72a | 51a |
| `eq:chart-integrability-time` | 72b | 51b |
| `eq:rapidity-offset` | 73 | 52a |
| `eq:rapidity-offset-offset` | 74 | 52b |
| `eq:chart-unit-det` | 75 | 53 |
| `eq:eulerian-inertial-components` | 76 | 54a |
| `eq:eulerian-inertial-components-space` | 77 | 54b |
| `eq:eulerian-inertial-components-velocity` | 78 | 54c |
| `eq:initial-profile-definition` | 79 | 55a |
| `eq:initial-profile-definition-value` | 80 | 55b |
| `eq:initial-profile-definition-regularity` | 81 | 55c |
| `eq:characteristic-odes` | 82 | 56 |
| `eq:characteristic-odes-position` | 82a | 56a |
| `eq:characteristic-odes-shift` | 82b | 56b |
| `eq:characteristics-main` | 83 | 57 |
| `eq:characteristic-position` | 83a | 57a |
| `eq:characteristic-shift` | 83b | 57b |
| `eq:characteristic-Jacobian` | 83c | 57c |
| `eq:characteristic-chart-domain` | 84 | 58a |
| `eq:characteristic-chart-domain-map` | 85 | 58b |
| `eq:characteristic-chart-domain-image` | 86 | 58c |
| `eq:characteristic-differential` | 87 | 59 |
| `eq:synchronous-main` | 88 | 60 |
| `eq:inertial-T` | 89 | 61a |
| `eq:inertial-X` | 90 | 61b |
| `eq:caustic-time` | 91 | 62a |
| `eq:caustic-time-time` | 92 | 62b |
| `eq:characteristic-expansion` | 93 | 63 |
| `eq:rigid-even-profile` | 94 | 64a |
| `eq:rigid-even-profile-rigid` | 95 | 64b |
| `eq:rigid-chain-rule` | 96 | 65 |
| `eq:rigid-chain-rule-time` | 96a | 65a |
| `eq:rigid-chain-rule-space` | 96b | 65b |
| `eq:rigid-planar` | 97 | 66 |
| `eq:scalar-coframe` | 98 | 67 |
| `eq:scalar-coframe-time` | 98a | 67a |
| `eq:scalar-coframe-longitudinal` | 98b | 67b |
| `eq:scalar-coframe-y` | 98c | 67c |
| `eq:scalar-coframe-z` | 98d | 67d |
| `eq:scalar-aux` | 99 | 68a |
| `eq:scalar-aux-gradient` | 100 | 68b |
| `eq:scalar-aux-mixed` | 101 | 68c |
| `eq:scalar-transverse-laplacian` | 102 | 69 |
| `eq:scalar-Ricci` | 103 | 70 |
| `eq:scalar-R` | 104 | 71 |
| `eq:initial-Taylor` | 105 | 72 |
| `eq:scalar-hxx` | 106 | 73a |
| `eq:scalar-hxa` | 107 | 73b |
| `eq:scalar-hab` | 108 | 73c |
| `eq:scalar-other-rates` | 109 | 74 |
| `eq:scalar-other-rates-lapse` | 109a | 74a |
| `eq:scalar-other-rates-shift` | 109b | 74b |
| `eq:radial-rates` | 110 | 75 |
| `eq:radial-rates-y` | 110a | 75a |
| `eq:radial-rates-z` | 110b | 75b |
| `eq:scalar-closure-conditions` | 111 | 76a |
| `eq:scalar-closure-conditions-curvature` | 112 | 76b |
| `eq:scalar-closure-transverse` | 113 | 77 |
| `eq:scalar-closure-stationarity` | 114 | 78a |
| `eq:scalar-closure-stationarity-shift` | 115 | 78b |
| `eq:two-dimensional-ricci-identity` | 116 | 79 |
| `eq:conformal-shift-seed` | 117 | 80a |
| `eq:conformal-seed-acceleration` | 118 | 80b |
| `eq:conformal-seed-curvature` | 119 | 81 |
| `eq:conformal-family` | 120 | 82a |
| `eq:conformal-family-normalisation` | 121 | 82b |
| `eq:conformal-Ricci` | 122 | 83 |
| `eq:conformal-flow` | 123 | 84 |
| `eq:conformal-flow-u` | 124 | 85 |
| `eq:conformal-initial-product` | 125 | 86 |
| `eq:conformal-product-family` | 126 | 87 |
| `eq:chiexp` | 127 | 88a |
| `eq:chiexp-multiplier` | 128 | 88b |
| `eq:conformal-product-ricci` | 129 | 89a |
| `eq:conformal-product-flow` | 130 | 89b |
| `eq:conformal-lapse-spatial` | 131 | 90 |
| `eq:conformal-lapse-spatial-lapse` | 131a | 90a |
| `eq:conformal-lapse-spatial-spatial` | 131b | 90b |
| `eq:conformal-inverse-seed` | 132 | 91a |
| `eq:conformal-inverse-seed-tx` | 133 | 91b |
| `eq:conformal-inverse-seed-xx` | 134 | 91c |
| `eq:conformal-inverse-seed-determinant` | 135 | 91d |
| `eq:explicit-box` | 136 | 92 |
| `eq:affine-seed-identities` | 137 | 93a |
| `eq:affine-seed-identities-curvature` | 138 | 93b |
| `eq:affine-seed-identities-wave` | 139 | 93c |
| `eq:exact-shrinking` | 140 | 94a |
| `eq:exact-shrinking-metric` | 141 | 94b |
| `eq:affine-forward-interval` | 142 | 95 |
| `eq:exact-shrinking-R` | 143 | 96 |
| `eq:affine-remaining-components` | 144 | 97a |
| `eq:affine-remaining-components-shift` | 145 | 97b |
| `eq:betac` | 146 | 98a |
| `eq:betac-shift` | 147 | 98b |
| `eq:betac-one-form` | 148 | 98c |
| `eq:g2comoving` | 149 | 99a |
| `eq:g2comoving-norm` | 150 | 99b |
| `eq:comoving-clock` | 151 | 100 |
| `eq:square` | 152 | 101 |
| `eq:tortoise` | 153 | 102a |
| `eq:tortoise-space` | 154 | 102b |
| `eq:tortoise-metric` | 155 | 102c |
| `eq:Rslab` | 156 | 103a |
| `eq:Rslab-Q` | 157 | 103b |
| `eq:seed-boundary` | 158 | 104 |
| `eq:Ndef` | 159 | 105a |
| `eq:Ndef-metric` | 160 | 105b |
| `eq:logdiff` | 161 | 106a |
| `eq:logdiff-initial` | 162 | 106b |
| `eq:chiXc` | 163 | 107 |
| `eq:norm-curvature` | 164 | 108a |
| `eq:norm-curvature-rate` | 165 | 108b |
| `eq:stationary-chain` | 166 | 109a |
| `eq:stationary-chain-log` | 167 | 109b |
| `eq:riemannian-log` | 168 | 110a |
| `eq:riemannian-log-flow` | 169 | 110b |
| `eq:backward-log` | 170 | 111 |
| `eq:norm-minimum` | 171 | 112a |
| `eq:norm-minimum-bounds` | 172 | 112b |
| `eq:subluminal-range` | 173 | 113 |
| `eq:mass` | 174 | 114 |
| `eq:mass-initial-integral` | 175 | 115 |
| `eq:flat-endpoint` | 176 | 116a |
| `eq:flat-endpoint-metric` | 177 | 116b |
| `eq:norm-heat` | 178 | 117 |
| `eq:decay` | 179 | 118 |
| `eq:convergence` | 180 | 119 |
| `eq:convergence-deviation` | 180a | 119a |
| `eq:convergence-curvature` | 180b | 119b |
| `eq:norm-diffusivity` | 181 | 120a |
| `eq:norm-diffusivity-bounds` | 182 | 120b |
| `eq:linear-profile` | 183 | 121a |
| `eq:linear-profile-curvature` | 184 | 121b |
| `eq:linearised-form` | 185 | 122 |
| `eq:kernel-bound` | 186 | 123 |
| `eq:aronson` | 187 | 124 |
| `eq:aronson-bound` | 188 | 125 |
| `eq:log-control` | 189 | 126a |
| `eq:log-control-log` | 190 | 126b |
| `eq:mass-cutoff` | 191 | 127 |
| `eq:parabolic-rescaling` | 192 | 128a |
| `eq:parabolic-rescaling-deviation` | 193 | 128b |
| `eq:parabolic-rescaling-equation` | 194 | 128c |
| `eq:rescaled-log` | 195 | 129a |
| `eq:rescaled-log-equation` | 196 | 129b |
| `eq:rescaled-log-bound` | 197 | 129c |
| `eq:rescaled-derivatives` | 198 | 130 |
| `eq:rescaled-derivatives-first` | 198a | 130a |
| `eq:rescaled-derivatives-second` | 198b | 130b |
| `eq:norm-derivatives` | 199 | 131 |
| `eq:norm-derivatives-first` | 199a | 131a |
| `eq:norm-derivatives-second` | 199b | 131b |
| `eq:expanded-curvature` | 200 | 132 |
| `eq:linear-amplitude` | 201 | 133 |
| `eq:endpoint-lapse` | 202 | 134a |
| `eq:endpoint-lapse-lapse` | 203 | 134b |
| `eq:endpoint-lapse-centre` | 204 | 134c |
| `eq:endpoint-clock` | 205 | 135 |
| `eq:surface-gravity` | 206 | 136 |
| `eq:kappa` | 207 | 137 |
| `eq:kappa-gravity` | 207a | 137a |
| `eq:kappa-left` | 207b | 137b |
| `eq:kappa-right` | 207c | 137c |
| `eq:horizon-balance` | 208 | 138 |
| `eq:regular-lifetime` | 209 | 139 |
| `eq:flat-flux` | 210 | 140 |
| `eq:horizon-curvature-density` | 211 | 141 |
| `eq:horizon-curvature` | 212 | 142 |
| `eq:horizon-invariance` | 213 | 143a |
| `eq:horizon-invariance-gravity` | 214 | 143b |
| `eq:horizon-traces` | 215 | 144 |
| `eq:horizon-measure` | 216 | 145a |
| `eq:horizon-measure-measure` | 217 | 145b |
| `eq:horizon-asymptotics` | 218 | 146a |
| `eq:horizon-asymptotics-left` | 219 | 146b |
| `eq:horizon-asymptotics-right` | 220 | 146c |
| `eq:fluxes` | 221 | 147 |
| `eq:euclidean-integral` | 222 | 148a |
| `eq:euclidean-integral-characteristic` | 223 | 148b |
| `eq:vector-metric` | 224 | 149 |
| `eq:vector-gradient` | 225 | 150a |
| `eq:vector-gradient-strain` | 226 | 150b |
| `eq:vector-gradient-curl` | 227 | 150c |
| `eq:vector-material` | 228 | 151 |
| `eq:vector-material-normal` | 229 | 152a |
| `eq:vector-material-derivative` | 230 | 152b |
| `eq:vector-coordinate-acceleration` | 231 | 153 |
| `eq:vector-ricci` | 232 | 154 |
| `eq:vector-ricci-normal` | 232a | 154a |
| `eq:vector-ricci-mixed` | 232b | 154b |
| `eq:vector-ricci-spatial` | 232c | 154c |
| `eq:vector-ricci-commutator` | 233 | 155 |
| `eq:vector-adapted-connection` | 234 | 156 |
| `eq:vector-adapted-connection-normal` | 234a | 156a |
| `eq:vector-adapted-connection-spatial` | 234b | 156b |
| `eq:vector-adapted-connection-transport` | 234c | 156c |
| `eq:vector-ricci-traces` | 235 | 157a |
| `eq:vector-ricci-traces-scalar` | 236 | 157b |
| `eq:vector-tracefree-strain` | 237 | 158 |
| `eq:vector-raychaudhuri` | 238 | 159 |
| `eq:vector-evolved-adm` | 239 | 160 |
| `eq:vector-initial-flow` | 240 | 161 |
| `eq:vector-initial-flow-lapse` | 240a | 161a |
| `eq:vector-initial-flow-spatial` | 240b | 161b |
| `eq:vector-initial-flow-shift` | 240c | 161c |
| `eq:vector-fixed-system` | 241 | 162 |
| `eq:vector-fixed-system-normal` | 241a | 162a |
| `eq:vector-fixed-system-mixed` | 241b | 162b |
| `eq:vector-fixed-system-spatial` | 241c | 162c |
| `eq:vector-hamiltonian` | 242 | 163 |
| `eq:vector-gradient-acceleration` | 243 | 164a |
| `eq:vector-gradient-acceleration-strain` | 244 | 164b |
| `eq:vector-acceleration-ricci` | 245 | 165 |
| `eq:vector-acceleration-ricci-normal` | 245a | 165a |
| `eq:vector-acceleration-ricci-spatial` | 245b | 165b |
| `eq:vector-curl-sign` | 246 | 166 |
| `eq:vector-burgers-normal` | 247 | 167 |
| `eq:vector-curlfree-laplacian` | 248 | 168 |
| `eq:vector-burgers-rank-condition` | 249 | 169 |
| `eq:vector-burgers-eigenvalues` | 250 | 170 |
| `eq:vector-riemann-projections` | 251 | 171 |
| `eq:vector-riemann-projections-spatial` | 251a | 171a |
| `eq:vector-riemann-projections-mixed` | 251b | 171b |
| `eq:vector-riemann-projections-normal` | 251c | 171c |
| `eq:vector-burgers-counterexample` | 252 | 172 |
| `eq:vector-counterexample-strain` | 253 | 173a |
| `eq:vector-counterexample-strain-strain` | 254 | 173b |
| `eq:vector-counterexample-strain-curl` | 255 | 173c |
| `eq:vector-counterexample-curvature` | 256 | 174 |
| `eq:vector-counterexample-curvature-normal-mixed` | 256a | 174a |
| `eq:vector-counterexample-curvature-spatial` | 256b | 174b |
| `eq:vector-counterexample-curvature-scalar` | 256c | 174c |
| `eq:vector-friedmann-map` | 257 | 175 |
| `eq:vector-kasner-shift` | 258 | 176a |
| `eq:vector-kasner-shift-constraints` | 259 | 176b |
| `eq:vector-kasner-map` | 260 | 177 |
| `eq:vector-kasner` | 261 | 178 |
| `eq:vector-kasner-acceleration` | 262 | 179 |
| `eq:vector-kasner-invariant` | 263 | 180a |
| `eq:vector-kasner-invariant-invariant` | 264 | 180b |
| `eq:vector-schwarzschild-pg` | 265 | 181a |
| `eq:vector-schwarzschild-pg-metric` | 266 | 181b |
| `eq:vector-schwarzschild-acceleration` | 267 | 182 |
| `eq:vector-preserved-ansatz` | 268 | 183a |
| `eq:vector-preserved-ansatz-spatial` | 269 | 183b |
| `eq:vector-preserved-ansatz-ricci` | 270 | 183c |
| `eq:vector-localisation-identity` | 271 | 184 |
| `eq:inverse-metric-app` | 272 | 185a |
| `eq:inverse-metric-app-inverse` | 273 | 185b |
| `eq:frame-transform-app` | 274 | 186a |
| `eq:frame-transform-app-projection` | 275 | 186b |
| `eq:full-Einstein-app` | 276 | 187 |
| `eq:source-projections-app` | 277 | 188 |
| `eq:source-projections-app-normal` | 277a | 188a |
| `eq:source-projections-app-longitudinal` | 277b | 188b |
| `eq:adm-component-identities` | 278 | 189 |
| `eq:adm-component-identities-space` | 278a | 189a |
| `eq:adm-component-identities-mixed` | 278b | 189b |
| `eq:adm-component-identities-time` | 278c | 189c |
| `eq:spatial-rate-app` | 279 | 190 |
| `eq:shift-rate-proof` | 280 | 191 |
| `eq:lapse-rate-proof` | 281 | 192 |
| `eq:planar-invariants-app` | 282 | 193 |
| `eq:planar-invariants-app-scalar` | 282a | 193a |
| `eq:planar-invariants-app-ricci-square` | 282b | 193b |
| `eq:planar-invariants-app-riemann-square` | 282c | 193c |
