# Pedagogical revision: change log

Baseline: `main` at `43a51b7` (Route A V7). Scope: explanatory prose, equation numbering, notation and references to existing bibliography entries only. Independent relations receive separate equation numbers; related tensor components retain subequation groups. Existing labels are retained as group locators or on the first independent relation; new labels identify the separated relations. Equalities expressing equivalent forms of the same quantity and domain restrictions are kept together.

Equation labels: 225 → 374. Original labels absent: none.

The ring notation `\mathring{g}_2`, `\mathring{\beta}`, `\mathring{Q}`, `\mathring{\Box}` distinguishes the fixed spacetime seed from the one-slice characteristic profile. The evolving longitudinal metric remains `g_2(\lambda)`; the comoving seed shift is `\beta_c`. Equation (99) is now `eq:explicit-box` (136) and fits the line without a smaller font.

No bibliographic entries added; the existing bibliography is unchanged. Additional citations use Wald (1984), Poisson (2004), Raychaudhuri (1955), Hamilton (1988), Wu (1993), Evans (2010) and Hamilton & Lisle (2008). No new chapter, section or page locators are asserted.

## 1. Introduction

**Notation.** $t$ is physical time, $\lambda$ the auxiliary flow parameter, $g$ the spacetime metric and $R$ its scalar curvature. The shift is $\beta$ in the longitudinal direction and $\boldsymbol\beta$ in three spatial dimensions; $v_s$ is the signed wall speed. The negative Killing norm is $\mathcal N$, with far-field value $\mathcal N_\infty$; $\kappa_\pm$ are the horizon surface gravities and $L_h$ their separation. The units are geometrised, with $G$ Newton’s constant and $c$ the speed of light.

## 2. Geometry and flow

**Notation.** $x^\mu=(t,x,y,z)$ are spacetime coordinates; Greek indices are spacetime indices, Latin indices spatial indices and $a,b$ transverse indices. The metric and inverse are $g_{\mu\nu}$ and $g^{\mu\nu}$, $\Gamma^\rho{}_{\mu\nu}$ denotes the Levi--Civita connection, $R^\rho{}_{\sigma\mu\nu}$ the Riemann tensor, $R_{\mu\nu}$ its Ricci contraction and $R$ its trace. The Einstein and stress-energy tensors are $G_{\mu\nu}$ and $T_{\mu\nu}$, and $\Lambda$ is the cosmological constant. The lapse, spatial metric, sign-reversed shift and conventional shift are $\alpha,h_{ij},\beta^i,\bar\beta^i$; $n,n^\flat$ are the unit normal and its dual, $K_{ij}$ the extrinsic curvature, $\mathcal D$ the spatial covariant derivative, $S_{ij}$ the strain and $\theta$ the expansion. The wall quantities are $x_s,v_s,r_s,f,R_{\rm b},\sigma$ (centre, speed, radial distance, profile, radius and inverse thickness), $\mathcal E$ the normal energy density and $q$ the squared transverse shift gradient. The flow parameter is $\lambda$; $k_{\mu\nu},\varpi,\mathbf p$ are the linear metric perturbation, frequency and spatial wave vector. The comoving coordinate is $X_c$, its Killing field $\mathcal T$, and $\tau$ the continued time coordinate.

### Split displays

| Old number and label | Revised labels and numbers | Added explanations (opening words) |
|---|---|---|
| 3 `eq:curvature-contractions` | `eq:curvature-contractions` (3), `eq:curvature-contractions-scalar` (4) | The first contraction traces the Riemann tensor to obtain the…; Contracting once more with the inverse metric produces the scalar… |
| 9 `eq:alcubierre-original-metric` | `eq:alcubierre-original-metric` (10), `eq:alcubierre-original-metric-shift` (11) | The line element fixes the original sign of the mixed…; The prescribed shift places the regulating profile on the chosen… |
| 10 `eq:thesis-shift-convention` | `eq:thesis-shift-convention` (12), `eq:thesis-shift-convention-vector` (13) | The sign reversal converts the original shift without changing the…; Only the longitudinal component is retained in this ansatz.… |
| 12 `eq:extrinsic-geometric-definition` | `eq:extrinsic-geometric-definition` (15), `eq:extrinsic-geometric-definition-curvature` (16) | The projector removes the component normal to the spatial slice.…; The projected covariant derivative defines the extrinsic curvature with the… |
| 15 `eq:extrinsic-strain-expansion` | `eq:extrinsic-strain-expansion` (19), `eq:extrinsic-strain-expansion-expansion` (20) | The strain is the negative extrinsic curvature in the initial…; The trace gives the volume expansion of the normal congruence.… |
| 16 `eq:energy-auxiliary-definitions` | `eq:energy-auxiliary-definitions` (21), `eq:energy-auxiliary-definitions-gradient` (22) | The contraction is the energy density measured by the normal…; The transverse gradient combination isolates the contribution relevant to this… |
| 18 `eq:ricci-flow` | `eq:ricci-flow` (24), `eq:ricci-flow-initial` (25) | The Ricci tensor specifies the instantaneous metric deformation.…; The initial condition fixes the geometry from which that deformation… |
| 25 `eq:spatial-flow-zero` | `eq:spatial-flow-zero` (32), `eq:spatial-flow-zero-metric` (33) | The intrinsic Ricci tensor is zero on the Euclidean slices.…; Consequently the stationary intrinsic flow retains the Cartesian metric.… |

### Explanations added to already numbered displays

- `eq:einstein-tensor-definition` (5a): Subtracting half the scalar trace defines the divergence-free Einstein tensor.
- `eq:einstein-field-equation` (5b): The field equation relates this geometric tensor to the stress-energy source.
- `eq:initial-lapse` (7a): Unit lapse makes the coordinate time proper time along the normal.
- `eq:initial-spatial-metric` (7b): The initial intrinsic geometry is Euclidean.
- `eq:initial-normal-vector` (7c): The normal follows the coordinate shift.
- `eq:initial-normal-covector` (7d): Its metric dual annihilates vectors tangent to the time slices.
- `eq:bubble-speed` (8a): The signed speed is the derivative of the prescribed centre.
- `eq:bubble-radius` (8b): The Euclidean distance from that centre supplies the profile argument.
- `eq:energy-contraction` (23a): The Einstein equation gives the normal projection in terms of the transverse gradient.
- `eq:energy-radial` (23b): Differentiating the radial profile expresses this projection in terms of the regulating function.
- `eq:christoffel` (1): This standard expression builds the torsion-free, metric-compatible connection from the first derivatives of the metric.
- `eq:curvature-convention` (2): The sign fixes the curvature convention used in every subsequent contraction and tidal equation.
- `eq:adm-metric` (6): The lapse measures normal proper time while the shift describes the displacement of the spatial coordinates relative to the normal.
- `eq:shape` (9): The regulating profile is normalised at the centre and determines the transition to the exterior.
- `eq:extrinsic-coordinate-definition` (17): The Lie derivative measures the change of the induced metric along the normal; the coordinate expression accounts for the chosen shift sign.
- `eq:lorentzian-linear-flow` (27): The principal part at the Minkowski metric is the wave operator acting on each perturbation component, rather than the spatial Laplacian alone.
- `eq:comoving-coordinate` (29): The translation makes a constant-speed profile independent of physical time.

## 3. The planar sector

**Notation.** $g_2$ denotes the planar longitudinal metric, $Q$ its half scalar curvature, $P_\perp$ the transverse pressure, $A,B$ longitudinal coordinate indices and hatted indices orthonormal-frame indices. The coframe, connection and curvature forms are $\vartheta,\omega,\Omega$, $\theta=\beta_x$ the expansion and $D=\partial_t+\beta\partial_x$ the normal derivative. The rapidity is $\phi$; $\eta$ is the Jacobi connecting field (not the frame metric $\eta_{\hat A\hat B}$), $e$ the longitudinal frame vector and $L$ the separation. The physical-time interval is $I$, the domain $U$, $F$ the Burgers forcing, $b$ the translation and $H$ the rapidity offset. Tildes indicate translated coordinates; $T,X$ are inertial coordinates. $\xi$ and $\zeta$ label initial positions, $I_0$ is their interval, $\beta_0$ the initial characteristic profile, $J$ the characteristic Jacobian, $\Phi_{t_{\rm f}}$ the pre-caustic map, $m$ the minimum initial derivative, $t_c$ the caustic time and $t_{\rm f}$ a pre-caustic time bound. $X_c$ is the comoving coordinate, $f_{\rm ev}$ the even profile and $\beta_{\rm rigid}$ the rigid shift.

### Split displays

| Old number and label | Revised labels and numbers | Added explanations (opening words) |
|---|---|---|
| 31 `eq:planar-einstein` | `eq:planar-einstein-longitudinal` (39a), `eq:planar-einstein-transverse` (39b) | The longitudinal block cancels by the two-dimensional Ricci identity.…; The scalar-curvature term survives in the transverse block and determines… |
| 35 `eq:planar-coframe-derivatives` | `eq:planar-coframe-derivatives` (44), `eq:planar-coframe-derivatives-space` (45), `eq:planar-coframe-derivatives-time-derivative` (46), `eq:planar-coframe-derivatives-space-derivative` (47) | The exact time form measures normal proper time.…; The spatial form subtracts the shift from the coordinate displacement.…; Exterior differentiation of the time form gives zero.…; The exterior derivative of the spatial form is proportional to… |
| 36 `eq:omega` | `eq:omega` (48), `eq:omega-expansion` (49) | The torsion-free connection is obtained by substituting the coframe derivatives…; The expansion equals the longitudinal shift gradient in this planar… |
| 39 `eq:planar-raychaudhuri` | `eq:planar-raychaudhuri` (52), `eq:planar-raychaudhuri-expansion` (53) | The coefficient of the curvature form is the indicated frame…; Rearranging the curvature identity gives the geodesic Raychaudhuri equation \cite{Raychaudhuri1955,Wald1984}.… |
| 40 `eq:planar-rapidity-potential` | `eq:planar-rapidity-potential` (54), `eq:planar-rapidity-potential-space` (55), `eq:planar-rapidity-potential-time` (56) | The closed connection is locally exact by the Poincaré lemma.…; Comparing the spatial coefficients determines the spatial rapidity gradient.…; Comparing the time coefficients determines the time derivative needed for… |
| 41 `eq:jacobi-connecting-field` | `eq:jacobi-connecting-field` (57), `eq:jacobi-connecting-field-commutator` (58) | The family derivative defines the connecting vector between nearby geodesics.…; Commuting the two family derivatives expresses transport along the congruence.… |
| 42 `eq:jacobi-frame` | `eq:jacobi-frame-normal` (59a), `eq:jacobi-frame-space` (59b), `eq:jacobi-frame-orthogonal` (59c), `eq:jacobi-frame-transport` (59d) | The normal is unit timelike.…; The longitudinal coordinate vector has unit spatial length.…; The two vectors are orthogonal in the shifted metric.…; The planar connection makes the longitudinal frame vector parallel along… |
| 43 `eq:jacobi-length` | `eq:jacobi-length` (60), `eq:jacobi-length-length` (61) | The connecting vector has only a longitudinal component before focusing.…; Its positive norm defines the separation function.… |
| 44 `eq:jacobi-equation` | `eq:jacobi-equation` (62), `eq:jacobi-equation-covariant-derivative` (63) | The standard geodesic-deviation equation relates relative acceleration to curvature \cite{Wald1984,Poisson2004}.…; The derivative along the normal is covariant, so it acts… |
| 49 `eq:translation-chain-rule` | `eq:translation-chain-rule-time` (68a), `eq:translation-chain-rule-space` (68b) | The time derivative includes both the translation velocity and its…; At fixed time the translation has unit spatial derivative.… |
| 54 `eq:rapidity-offset` | `eq:rapidity-offset` (73), `eq:rapidity-offset-offset` (74) | Integrating the spatial integrability condition fixes the rapidity up to…; The remaining integrability condition fixes the derivative of that function.… |
| 56 `eq:eulerian-inertial-components` | `eq:eulerian-inertial-components` (76), `eq:eulerian-inertial-components-space` (77), `eq:eulerian-inertial-components-velocity` (78) | Evaluating the inertial time form on the normal gives its…; The spatial form gives the longitudinal component of the same…; Their ratio is the inertial coordinate velocity.… |
| 57 `eq:initial-profile-definition` | `eq:initial-profile-definition` (79), `eq:initial-profile-definition-value` (80), `eq:initial-profile-definition-regularity` (81) | The initial profile is a real function on the interval…; Each label records the shift on the initial slice.…; The stated regularity permits differentiation of the characteristic map.… |
| 58 `eq:characteristic-odes` | `eq:characteristic-odes-position` (82a), `eq:characteristic-odes-shift` (82b) | The normal coordinate velocity is the shift itself.…; Homogeneous Burgers makes this velocity constant along each characteristic.… |
| 60 `eq:characteristic-chart-domain` | `eq:characteristic-chart-domain` (84), `eq:characteristic-chart-domain-map` (85), `eq:characteristic-chart-domain-image` (86) | The map is defined on the chosen pre-caustic product domain.…; Its first component is unchanged physical time and its second…; The image defines precisely the spacetime region covered.… |
| 65 `eq:caustic-time` | `eq:caustic-time` (91), `eq:caustic-time-time` (92) | The most negative initial derivative selects the earliest loss of…; The zero of the characteristic Jacobian at that minimum gives… |
| 67 `eq:rigid-even-profile` | `eq:rigid-even-profile` (94), `eq:rigid-even-profile-rigid` (95) | The even extension describes the two halves of the planar…; The rigid shift transports the fixed shape with the prescribed… |
| 68 `eq:rigid-chain-rule` | `eq:rigid-chain-rule-time` (96a), `eq:rigid-chain-rule-space` (96b) | Time differentiation at fixed longitudinal position introduces the translation speed.…; Spatial differentiation at fixed time simply differentiates the comoving profile.… |
| 33 `eq:cartan1` | `eq:cartan1` (41), `eq:cartan-metric-compatibility` (42) | The first Cartan equation implements vanishing torsion.…; Metric compatibility makes the lowered connection antisymmetric.… |
| 29a `eq:planar-ricci-components` | `eq:planar-ricci-components` (37a), `eq:planar-ricci-transverse` (37b) | The two-dimensional curvature determines the longitudinal Ricci block.…; The transverse plane is independently flat.… |
| 47a `eq:translation-ode` | `eq:translation-ode` (66a), `eq:translation-origin` (66b), `eq:translation-velocity` (66c) | The translation acceleration is chosen to cancel the Burgers forcing.…; The initial translation fixes the origin.…; The initial translation velocity fixes the original inertial-frame velocity.… |
| 48a `eq:translated-coordinates` | `eq:translated-time` (67a), `eq:translated-coordinates` (67b) | Physical time is not changed by the coordinate transformation.…; The spatial coordinate follows the translating origin.… |

### Explanations added to already numbered displays

- `eq:product-tensor` (35a): The metric is a direct sum with a fixed flat transverse plane.
- `eq:product-longitudinal` (35b): The two-dimensional factor retains unit lapse and the longitudinal shift.
- `eq:planar-ricci-components` (37a): The two-dimensional curvature determines the longitudinal Ricci block.
- `eq:planar-ricci-transverse` (37b): The transverse plane is independently flat.
- `eq:planar-ricci-scalar` (37c): Tracing the longitudinal block yields the scalar curvature.
- `eq:two-dimensional-riemann-tensor` (38a): In two dimensions the Riemann tensor is determined by its scalar trace.
- `eq:two-dimensional-riemann-scalar` (38b): For this shift the scalar is twice the coordinate-acceleration gradient.
- `eq:cartan1` (41): The first Cartan equation implements vanishing torsion.
- `eq:cartan-metric-compatibility` (42): Metric compatibility makes the lowered connection antisymmetric.
- `eq:cartan2` (43): The second Cartan equation constructs the curvature two-form from the connection.
- `eq:tidal-curvature` (64a): This contraction is the longitudinal tidal curvature in the adapted frame.
- `eq:tidal-separation` (64b): The Jacobi equation then determines the relative proper acceleration of nearby geodesics.
- `eq:translation-ode` (66a): The translation acceleration is chosen to cancel the Burgers forcing.
- `eq:translation-origin` (66b): The initial translation fixes the origin.
- `eq:translation-velocity` (66c): The initial translation velocity fixes the original inertial-frame velocity.
- `eq:translation-integral` (66d): Integrating the forcing twice with these initial data yields the translation.
- `eq:translated-time` (67a): Physical time is not changed by the coordinate transformation.
- `eq:translated-coordinates` (67b): The spatial coordinate follows the translating origin.
- `eq:translated-shift` (67c): The shift transforms by subtraction of the origin velocity.
- `eq:remove-forcing-metric` (69a): The differential form is unchanged under the translation.
- `eq:remove-forcing-equation` (69b): The transformed shift satisfies homogeneous Burgers.
- `eq:chart-T` (70): The Lorentz boost combines the original time and space forms into the inertial time form.
- `eq:chart-X` (71): The companion boosted form defines the inertial longitudinal displacement when closed.
- `eq:chart-integrability-space` (72a): The closure conditions identify the spatial rapidity gradient with the shift gradient.
- `eq:chart-integrability-time` (72b): The same conditions enforce transport of rapidity along the normal.
- `eq:characteristic-position` (83a): Integrating the constant characteristic velocity gives its position.
- `eq:characteristic-shift` (83b): The shift remains equal to its prescribed initial value there.
- `eq:characteristic-Jacobian` (83c): Differentiating the position with respect to its label yields the separation factor.
- `eq:inertial-T` (89): Integrating the boosted time form yields this inertial time coordinate.
- `eq:inertial-X` (90): Integrating the boosted spatial form yields the companion spatial coordinate.
- `eq:planar-coframe-metric` (40): The coframe expresses the metric as the fixed Minkowski inner product of one-forms; curvature is then computed from their derivatives.
- `eq:planar-derivative` (50): Acting on a scalar with this operator differentiates it along the unit normal rather than at fixed spatial position.
- `eq:characteristic-differential` (87): The total differential of the characteristic position separates the motion along the geodesic from the separation of neighbouring labels.

### Didactic bridges

- Before 3.1: The preceding calculation relates the coordinate acceleration gradient to curvature.
- Before 3.3: The Jacobi equation measures curvature by relative acceleration…

## 4. Leaving the Alcubierre ansatz

**Notation.** $\beta$ is the scalar longitudinal shift, $\vartheta^{\hat A}$ its initial orthonormal coframe, $D$ the normal derivative, $Q$ the longitudinal curvature function, $q$ the squared transverse shift gradient, $C_a$ the mixed auxiliary components and $\Delta_\perp$ the transverse Laplacian. The indices $a,b$ run over $y,z$. The lapse $\alpha$, spatial metric $h_{ij}$ and shift $\boldsymbol\beta$ are differentiated in the flow parameter $\lambda$; the vertical bar with subscript zero denotes evaluation on the initial metric.

### Split displays

| Old number and label | Revised labels and numbers | Added explanations (opening words) |
|---|---|---|
| 70 `eq:scalar-coframe` | `eq:scalar-coframe-time` (98a), `eq:scalar-coframe-longitudinal` (98b), `eq:scalar-coframe-y` (98c), `eq:scalar-coframe-z` (98d) | The time form fixes unit lapse.…; The longitudinal form contains the entire initial shift.…; The first transverse form is Cartesian.…; The second transverse form completes the orthonormal coframe.… |
| 71 `eq:scalar-aux` | `eq:scalar-aux` (99), `eq:scalar-aux-gradient` (100), `eq:scalar-aux-mixed` (101) | The normal derivative follows the Eulerian congruence.…; The squared transverse gradient collects the transverse contributions to curvature.…; The mixed auxiliary components combine normal derivatives and longitudinal strain.… |
| 79 `eq:scalar-other-rates` | `eq:scalar-other-rates-lapse` (109a), `eq:scalar-other-rates-shift` (109b) | The normal Ricci projection determines the initial lapse rate.…; The mixed Ricci projections determine the shift rate after the… |
| 80 `eq:radial-rates` | `eq:radial-rates-y` (110a), `eq:radial-rates-z` (110b) | The transverse radial derivative along $y$ determines this spatial rate.…; The corresponding $z$ derivative determines the other transverse diagonal rate.… |
| 81 `eq:scalar-closure-conditions` | `eq:scalar-closure-conditions` (111), `eq:scalar-closure-conditions-curvature` (112) | The shift must be independent of both transverse coordinates.…; The remaining planar curvature must also vanish.… |
| 83 `eq:scalar-closure-stationarity` | `eq:scalar-closure-stationarity` (114), `eq:scalar-closure-stationarity-shift` (115) | The Ricci tensor vanishes, so the metric does not change…; Because the shift is an algebraic component of the metric,… |

### Explanations added to already numbered displays

- `eq:scalar-hxx` (106): The longitudinal spatial rate is minus twice the corresponding initial Ricci coefficient.
- `eq:scalar-hxa` (107): The mixed spatial rate is set by the auxiliary component.
- `eq:scalar-hab` (108): The transverse rate is the negative outer product of transverse shift gradients.
- `eq:scalar-transverse-laplacian` (102): The operator collects the second derivatives on the flat transverse plane.
- `eq:scalar-Ricci` (103): The component matrix follows from the connection and curvature contractions; its entries give the initial normal, mixed and spatial flow rates.
- `eq:initial-Taylor` (105): The first-order expansion is obtained by evaluating the Ricci-flow right-hand side at the initial metric.

## 5. The planar flow is conformal

**Notation.** The flow multiplies the initial longitudinal metric $\mathring{g}_2$ by the positive conformal factor $\chi(\lambda,t,x)$, with $\chi(0)=1$; $g_2(\lambda)$ denotes the evolving metric, $u=\tfrac12\log\chi$, $\mathring{\beta}$ the seed shift, $\mathring{Q}$ half the seed scalar curvature and $\mathring{\Box}$ the seed wave operator. The ring distinguishes a fixed spacetime metric and its associated fields from the characteristic initial profile $\beta_0(\xi)$ of Section~\ref{sec:planar}, which is specified on a single time slice. The scalar test function is $\psi$, the affine gradient $\gamma$, and $\lambda_{\max}$ the upper limit of the flow interval.

### Split displays

| Old number and label | Revised labels and numbers | Added explanations (opening words) |
|---|---|---|
| 88 `eq:conformal-family` | `eq:conformal-family` (120), `eq:conformal-family-normalisation` (121) | The product metric is rescaled only in the longitudinal directions;…; The initial multiplier is unity so the initial metric is… |
| 94 `eq:chiexp` | `eq:chiexp` (127), `eq:chiexp-multiplier` (128) | The relation states that the evolving metric remains in the…; Integrating the common scalar rate of all longitudinal components gives… |
| 97 `eq:conformal-lapse-spatial` | `eq:conformal-lapse-spatial-lapse` (131a), `eq:conformal-lapse-spatial-spatial` (131b) | The time coefficient in the lapse decomposition scales the lapse…; The spatial coefficient is multiplied directly by the same conformal… |
| 98 `eq:conformal-inverse-seed` | `eq:conformal-inverse-seed` (132), `eq:conformal-inverse-seed-tx` (133), `eq:conformal-inverse-seed-xx` (134), `eq:conformal-inverse-seed-determinant` (135) | Inverting the longitudinal metric gives the inverse temporal coefficient.…; The mixed inverse coefficient retains the sign-reversed shift.…; The longitudinal inverse coefficient contains the shift square.…; The determinant is constant, which removes the determinant derivative from… |
| 100 `eq:affine-seed-identities` | `eq:affine-seed-identities` (137), `eq:affine-seed-identities-curvature` (138), `eq:affine-seed-identities-wave` (139) | The affine profile fixes the longitudinal gradient to a constant.…; Substituting it in the curvature definition gives the constant seed…; The multiplier depends only on the flow parameter, so its… |
| 101 `eq:exact-shrinking` | `eq:exact-shrinking` (140), `eq:exact-shrinking-metric` (141) | The conformal equation has a constant right-hand side in this…; Inserting the multiplier into the product family gives the full… |
| 104 `eq:affine-remaining-components` | `eq:affine-remaining-components` (144), `eq:affine-remaining-components-shift` (145) | The two flat transverse directions are unchanged.…; The original affine shift remains as the longitudinal shift.… |

### Explanations added to already numbered displays

- `eq:conformal-shift-seed` (117): This is the two-dimensional longitudinal metric with unit lapse and shift $\mathring{\beta}(t,x)$, in the same form as Eq.~\eqref{eq:product-longitudinal}.
- `eq:conformal-seed-acceleration` (118): The seed curvature quantity is the longitudinal derivative of its coordinate acceleration.
- `eq:conformal-product-ricci` (129): The Ricci tensor splits into the longitudinal tensor and a vanishing flat block.
- `eq:conformal-product-flow` (130): The two-dimensional Ricci identity reduces the metric evolution to scalar multiplication.
- `eq:conformal-flow` (123): The flow equation is now scalar, with the fixed seed wave operator acting on the logarithm of the multiplier.
- `eq:explicit-box` (136): The inverse seed coefficients and constant determinant give this expression by applying the scalar divergence formula for the wave operator.
- `eq:affine-forward-interval` (142): The range is exactly the positive-multiplier portion of the forward affine solution.

### Didactic bridges

- Opening: The preceding component rates show why the unit-lapse, Euclidean ansatz is generally not closed.

## 6. Stationary walls and logarithmic diffusion

**Notation.** $\mathring{g}_2$ is the fixed longitudinal seed and $g_2(\lambda)$ its evolving counterpart; $\chi$ is the multiplier, $\mathring{Q}$ half the seed curvature, $B$ the stationary shift profile and $\beta_c=B-v_s$ the comoving seed shift. The Killing field is $\mathcal T$, the negative norms are $\mathcal N_0$ initially, $\mathcal N$ during the flow, $\mathcal N_\infty$ at infinity and $\mathcal N_{\min}$ the positive lower bound where applicable. $X_c,X_*,\tau_*$ are the comoving coordinate, tortoise coordinate and Killing time; $\tau_{\rm obs}$ is observer proper time and $\tau_E$ the Euclidean time. $\delta$ is the excess over the far-field norm, $\mathcal M$ its conserved integral in the subluminal case and $\mathcal G$ the fundamental solution. $C,c,C_1,C_2$ denote estimate constants (here $c$ is not the speed of light), $K$ the cutoff radius (not extrinsic curvature), $\psi_K$ the cutoff, $\ell$ the rescaling length, $\hat X,\hat\lambda$ the rescaled coordinates and $w$ the rescaled logarithmic deviation. $X_\pm,\kappa_\pm,L_h$ are the horizons, gravities and separation; $\varrho$ is the static radial coordinate, $A_\pm$ asymptotic coefficients, $\lambda_\star$ the extinction parameter, $\Lambda_{\rm reg}$ the regular-flow upper endpoint and $\chi_{\rm E}$ the Euler characteristic.

### Split displays

| Old number and label | Revised labels and numbers | Added explanations (opening words) |
|---|---|---|
| 105 `eq:betac` | `eq:betac` (146), `eq:betac-shift` (147), `eq:betac-one-form` (148) | In the comoving coordinate the profile is stationary.…; The relative shift subtracts the translation speed.…; The coordinate differential verifies that the shifted one-form is unchanged… |
| 106 `eq:g2comoving` | `eq:g2comoving` (149), `eq:g2comoving-norm` (150) | Expanding the shifted line element gives the stationary seed metric.…; The negative norm of the Killing field is its negative… |
| 109 `eq:tortoise` | `eq:tortoise` (153), `eq:tortoise-space` (154), `eq:tortoise-metric` (155) | The first differential absorbs the mixed term in the completed…; The second differential rescales the longitudinal coordinate so the two…; Substitution gives the conformally flat longitudinal seed.… |
| 110 `eq:Rslab` | `eq:Rslab` (156), `eq:Rslab-Q` (157) | The two-dimensional conformal curvature formula gives the scalar curvature in…; The initial curvature quantity agrees with the rigid-profile derivative.… |
| 112 `eq:Ndef` | `eq:Ndef` (159), `eq:Ndef-metric` (160) | The conformal multiplier scales the Killing norm because the Killing…; Substituting this evolving norm into the static seed expresses the… |
| 113 `eq:logdiff` | `eq:logdiff` (161), `eq:logdiff-initial` (162) | The logarithmic diffusion equation follows from the conformal Ricci identity.…; The initial value fixes the solution to the prescribed wall.… |
| 115 `eq:norm-curvature` | `eq:norm-curvature` (164), `eq:norm-curvature-rate` (165) | The curvature is obtained by differentiating the logarithmic norm in…; The longitudinal Ricci flow gives the norm rate by multiplication… |
| 116 `eq:stationary-chain` | `eq:stationary-chain` (166), `eq:stationary-chain-log` (167) | The tortoise differential gives the derivative conversion.…; The product rule applied to the norm then gives its… |
| 117 `eq:riemannian-log` | `eq:riemannian-log` (168), `eq:riemannian-log-flow` (169) | The positive norm defines a Riemannian conformal metric in the…; The Riemannian Ricci identity gives its logarithmic diffusion equation \cite{Hamilton1988,Wu1993}.… |
| 119 `eq:norm-minimum` | `eq:norm-minimum` (171), `eq:norm-minimum-bounds` (172) | The strict lower bound follows from the subluminal shift restriction.…; The initial norm lies between that bound and unity.… |
| 122 `eq:flat-endpoint` | `eq:flat-endpoint` (176), `eq:flat-endpoint-metric` (177) | Dividing the far-field norm by the initial norm gives the…; The static-chart metric then has constant coefficients and is flat.… |
| 125 `eq:convergence` | `eq:convergence-deviation` (180a), `eq:convergence-curvature` (180b) | The first bound controls the nonlinear deviation uniformly in space.…; The second controls the scalar curvature, including the quadratic gradient… |
| 126 `eq:norm-diffusivity` | `eq:norm-diffusivity` (181), `eq:norm-diffusivity-bounds` (182) | Writing the logarithmic derivative in divergence form identifies the variable…; The comparison bounds make this coefficient uniformly positive and bounded.… |
| 127 `eq:linear-profile` | `eq:linear-profile` (183), `eq:linear-profile-curvature` (184) | The heat kernel of the linearised equation determines the leading…; Linearising the curvature formula relates curvature to the second spatial… |
| 131 `eq:log-control` | `eq:log-control` (189), `eq:log-control-log` (190) | The spatial integral of the Gaussian estimate bounds the total…; Concavity of the logarithm bounds its excess by the deviation.… |
| 133 `eq:parabolic-rescaling` | `eq:parabolic-rescaling` (192), `eq:parabolic-rescaling-deviation` (193), `eq:parabolic-rescaling-equation` (194) | The rescaling changes the time and spatial coordinates with the…; The rescaled deviation subtracts the same far-field constant.…; The rescaled evolution retains the original logarithmic diffusion form.… |
| 134 `eq:rescaled-log` | `eq:rescaled-log` (195), `eq:rescaled-log-equation` (196), `eq:rescaled-log-bound` (197) | The logarithmic variable is defined relative to the constant far-field…; The chain rule yields a linear equation with the rescaled…; Concavity of the logarithm again controls its size.… |
| 135 `eq:rescaled-derivatives` | `eq:rescaled-derivatives-first` (198a), `eq:rescaled-derivatives-second` (198b) | Differentiating the exponential once gives the first derivative.…; A second differentiation separates the second logarithmic derivative from the… |
| 136 `eq:norm-derivatives` | `eq:norm-derivatives-first` (199a), `eq:norm-derivatives-second` (199b) | Undoing the spatial rescaling gives the first uniform derivative bound.…; The second derivative acquires an additional inverse length factor.… |
| 139 `eq:endpoint-lapse` | `eq:endpoint-lapse` (202), `eq:endpoint-lapse-lapse` (203), `eq:endpoint-lapse-centre` (204) | The limiting spatial coefficient equals the endpoint conformal multiplier.…; The limiting lapse is its square root by the metric…; At a point where the profile equals the bubble speed,… |
| 142 `eq:kappa` | `eq:kappa-gravity` (207a), `eq:kappa-left` (207b), `eq:kappa-right` (207c) | At a simple Killing horizon the usual surface-gravity formula reduces…; At the left horizon the norm increases into the timelike…; At the right horizon it decreases into the exterior.… |
| 148 `eq:horizon-invariance` | `eq:horizon-invariance` (213), `eq:horizon-invariance-gravity` (214) | The new spatial differential brings the longitudinal metric into static…; The horizon limit of the radial norm derivative gives the… |
| 150 `eq:horizon-measure` | `eq:horizon-measure` (216), `eq:horizon-measure-measure` (217) | The difference of the signed initial derivatives is the net…; The tortoise differential converts the evolving norm integral to the… |
| 151 `eq:horizon-asymptotics` | `eq:horizon-asymptotics` (218), `eq:horizon-asymptotics-left` (219), `eq:horizon-asymptotics-right` (220) | Integrating the reciprocal of the simple-zero expansion gives logarithmic divergence…; Inverting the left asymptotic formula produces exponential decay of the…; The right simple zero gives the corresponding decay at positive… |
| 153 `eq:euclidean-integral` | `eq:euclidean-integral` (222), `eq:euclidean-integral-characteristic` (223) | Integrating the scalar curvature over the regular Euclidean period gives…; The corresponding Euler characteristic is that of a two-sphere.… |
| 121 `eq:mass` | `eq:mass` (174), `eq:mass-initial-integral` (175) | This integral is independent of $\lambda$.…; The expression is entirely in terms of the prescribed initial… |
| 130 `eq:aronson` | `eq:aronson` (187), `eq:aronson-bound` (188) | The fundamental solution represents the deviation as a convolution with…; This proves the first inequality… |

### Explanations added to already numbered displays

- `eq:square` (152): The completed square separates the Killing-time direction from the spatial direction wherever the norm is nonzero.
- `eq:chiXc` (163): The chain rule converts the tortoise equation to a divergence in the comoving coordinate, which is regular at simple zeros of the initial norm.
- `eq:subluminal-range` (173): The constant solutions act as lower and upper barriers for the initial-value problem.
- `eq:decay` (179): This leading linearised coefficient follows from the second derivative at the centre of the heat kernel, not from an assumed nonlinear expansion.
- `eq:kernel-bound` (186): The upper bound controls the spreading of initially localised deviation by Gaussian decay in the spatial coordinate.
- `eq:mass-cutoff` (191): The right-hand side tends to zero as the cutoff expands, allowing conservation to be justified without a prescribed flux at infinity.
- `eq:horizon-balance` (208): The two integrals are the same quantity in different coordinates, and their common rate is the difference of the limiting logarithmic fluxes.
- `eq:regular-lifetime` (209): Positivity of the common integral requires that a regular interior cannot outlast the zero of its linear balance.
- `eq:horizon-curvature-density` (211): Multiplication by the conformal factor converts the curvature formula to a total derivative in the original coordinate.
- `eq:fluxes` (221): The initial norm times the tortoise differential equals the original spatial differential, so the integral equals the horizon separation.

### Didactic bridges

- Opening of 6.2: The static chart has isolated the two directions with opposite signs…
- Proof 6.2(e): The strategy is to bound the amplitude using a Gaussian estimate…
- Before Proposition 6.3: A horizon flux is the limiting spatial derivative…

## 7. The general shift

**Notation.** $\boldsymbol\beta$ is the sign-reversed vector shift; $\mathsf L$ is its Cartesian gradient, $S,W$ the symmetric and antisymmetric parts, $\Sigma$ the trace-free strain and $\theta$ its trace before the trace-free projection. $D$ is the material derivative, $n$ the normal and $\mathbf a$ the coordinate acceleration. The brackets $[S,W]$ denote a matrix commutator, $I$ is the identity matrix (not a time interval), $e_i$ an adapted spatial frame vector and $s_i$ strain eigenvalues. $p_i$ are Kasner exponents, $q_i$ transformed spatial coordinates (not the squared transverse gradient), $t_0$ a constant time scale, $M$ Schwarzschild mass (not $\mathcal M$), $r$ the radial coordinate and $\dd\Omega^2$ the unit-sphere line element. The flow parameter is $\lambda$ and $\alpha,h_{ij}$ the lapse and spatial metric.

### Split displays

| Old number and label | Revised labels and numbers | Added explanations (opening words) |
|---|---|---|
| 155 `eq:vector-gradient` | `eq:vector-gradient` (225), `eq:vector-gradient-strain` (226), `eq:vector-gradient-curl` (227) | The Cartesian velocity-gradient matrix records the first spatial derivatives of…; Its symmetric part is the strain controlling extrinsic curvature.…; Its antisymmetric part describes spatial curl and is distinct from… |
| 156 `eq:vector-material` | `eq:vector-material` (228), `eq:vector-material-normal` (229), `eq:vector-material-derivative` (230) | The trace of the strain is the divergence of the…; The normal follows the shifted coordinate velocities.…; Acting on Cartesian components along this normal defines the material… |
| 158 `eq:vector-ricci` | `eq:vector-ricci-normal` (232a), `eq:vector-ricci-mixed` (232b), `eq:vector-ricci-spatial` (232c) | The normal projection measures expansion focusing and strain.…; The mixed projection depends on the spatial curl through the…; The spatial projection couples strain evolution, expansion and adapted-frame rotation.… |
| 158 `eq:vector-ricci` | `eq:vector-ricci-commutator` (233) | It records the order dependence of the two matrix products.… |
| 159 `eq:vector-adapted-connection` | `eq:vector-adapted-connection-normal` (234a), `eq:vector-adapted-connection-spatial` (234b), `eq:vector-adapted-connection-transport` (234c) | The spatial derivative of the normal is determined by strain.…; Metric compatibility fixes the normal component of the spatial frame…; Transport along the normal rotates the spatial frame according to… |
| 160 `eq:vector-ricci-traces` | `eq:vector-ricci-traces` (235), `eq:vector-ricci-traces-scalar` (236) | Tracing the spatial projection eliminates the commutator.…; Combining the spatial trace with the negative normal projection gives… |
| 164 `eq:vector-initial-flow` | `eq:vector-initial-flow-lapse` (240a), `eq:vector-initial-flow-spatial` (240b), `eq:vector-initial-flow-shift` (240c) | The initial lapse rate equals the normal Ricci projection.…; The spatial metric changes according to minus twice the spatial…; The shift rate is twice the mixed projection, equivalently minus… |
| 165 `eq:vector-fixed-system` | `eq:vector-fixed-system-normal` (241a), `eq:vector-fixed-system-mixed` (241b), `eq:vector-fixed-system-spatial` (241c) | Vanishing normal Ricci curvature gives the expansion equation.…; Vanishing mixed curvature imposes a curl-curl condition.…; Vanishing spatial curvature gives the tensor equation for strain.… |
| 167 `eq:vector-gradient-acceleration` | `eq:vector-gradient-acceleration` (243), `eq:vector-gradient-acceleration-strain` (244) | Differentiating coordinate acceleration requires commuting the material and spatial derivatives.…; Taking the symmetric part gives the strain rate; the mixed… |
| 168 `eq:vector-acceleration-ricci` | `eq:vector-acceleration-ricci-normal` (245a), `eq:vector-acceleration-ricci-spatial` (245b) | The trace of the gradient evolution gives the normal Ricci…; Substitution of the strain rate gives the spatial projection.… |
| 174 `eq:vector-riemann-projections` | `eq:vector-riemann-projections-spatial` (251a), `eq:vector-riemann-projections-mixed` (251b), `eq:vector-riemann-projections-normal` (251c) | The spatial projection is quadratic in strain, as in the…; The mixed projection differentiates the antisymmetric gradient.…; The normal projection contains both the strain rate and its… |
| 176 `eq:vector-counterexample-strain` | `eq:vector-counterexample-strain` (253), `eq:vector-counterexample-strain-strain` (254), `eq:vector-counterexample-strain-curl` (255) | Direct evaluation shows that the coordinate acceleration vanishes.…; The spatial gradient is isotropic with the indicated strain eigenvalue.…; The antisymmetric gradient is zero.… |
| 177 `eq:vector-counterexample-curvature` | `eq:vector-counterexample-curvature-normal-mixed` (256a), `eq:vector-counterexample-curvature-spatial` (256b), `eq:vector-counterexample-curvature-scalar` (256c) | Substitution into the Ricci projections gives zero normal and mixed…; The spatial Ricci projection remains nonzero.…; Tracing the Ricci tensor gives the nonzero scalar curvature.… |
| 179 `eq:vector-kasner-shift` | `eq:vector-kasner-shift` (258), `eq:vector-kasner-shift-constraints` (259) | The shift is diagonal in the Cartesian coordinates.…; The two Kasner constraints fix the vacuum exponents.… |
| 183 `eq:vector-kasner-invariant` | `eq:vector-kasner-invariant` (263), `eq:vector-kasner-invariant-invariant` (264) | These exponents supply a nonflat member of the Kasner family.…; The quadratic Riemann invariant computed for this choice demonstrates nonzero… |
| 184 `eq:vector-schwarzschild-pg` | `eq:vector-schwarzschild-pg` (265), `eq:vector-schwarzschild-pg-metric` (266) | The radial shift is directed inward in the sign convention…; Substituting the shift into the unit-lapse line element gives the… |
| 186 `eq:vector-preserved-ansatz` | `eq:vector-preserved-ansatz` (268), `eq:vector-preserved-ansatz-spatial` (269), `eq:vector-preserved-ansatz-ricci` (270) | Preservation of unit lapse requires its rate to vanish.…; Preservation of the flat spatial metric requires its rate to…; The initial-rate relations imply the corresponding normal and spatial Ricci… |

### Explanations added to already numbered displays

- `eq:vector-tracefree-strain` (237): Subtracting one third of the trace from the diagonal isolates the shear contribution.
- `eq:vector-hamiltonian` (242): The normal and traced spatial fixed-point relations eliminate the expansion derivative, giving the flat-slice vacuum constraint.
- `eq:vector-kasner` (261): The coordinate substitution eliminates the shift and produces the standard diagonal Kasner line element with its original exponents.

## 8. Data availability

**Notation.** The names \texttt{src} and \texttt{assets} refer to the calculation scripts and generated evidence, respectively; the verification record uses the equation labels of this manuscript.

## 9. Discussion

**Notation.** $Q$ is the planar curvature quantity, $\lambda$ the flow parameter, $\mathcal N$ the negative Killing norm, $\lambda_\star$ the superluminal interior extinction parameter and $S,W$ the symmetric and antisymmetric spatial shift gradients. The lapse and spatial metric refer to the same decomposition as in Section~\ref{sec:geometry}.

## A. Tensor components

**Notation.** $g_{\mu\nu},g^{\mu\nu}$ denote the coordinate metric and inverse, $E^\mu{}_{\hat A}$ the adapted-frame transformation, $R,G$ the curvature scalar and Einstein tensor (with indices for tensor components), $Q,q,C_a,\Delta_\perp$ the scalar-shift quantities of Section~\ref{sec:scalar}. The lapse, shift and induced metric are $\alpha,\beta^i,h_{ij}$; a comma followed by $\lambda$ denotes a flow derivative at the initial metric in the rate calculation.

### Split displays

| Old number and label | Revised labels and numbers | Added explanations (opening words) |
|---|---|---|
| 188 `eq:inverse-metric-app` | `eq:inverse-metric-app` (272), `eq:inverse-metric-app-inverse` (273) | Expanding the shifted line element gives the covariant matrix.…; Matrix inversion produces the contravariant coefficients used in the Christoffel… |
| 189 `eq:frame-transform-app` | `eq:frame-transform-app` (274), `eq:frame-transform-app-projection` (275) | The columns of this matrix are the adapted frame vectors…; Contracting the coordinate Ricci tensor with two frame vectors gives… |
| 191 `eq:source-projections-app` | `eq:source-projections-app-normal` (277a), `eq:source-projections-app-longitudinal` (277b) | The normal projection is proportional to the squared transverse shift…; The longitudinal projection has a different coefficient, distinguishing the two… |
| 192 `eq:adm-component-identities` | `eq:adm-component-identities-space` (278a), `eq:adm-component-identities-mixed` (278b), `eq:adm-component-identities-time` (278c) | The spatial block is the induced spatial metric.…; The mixed components contain the shift with the chosen negative…; The temporal coefficient contains both the lapse and the squared… |
| 196 `eq:planar-invariants-app` | `eq:planar-invariants-app-scalar` (282a), `eq:planar-invariants-app-ricci-square` (282b), `eq:planar-invariants-app-riemann-square` (282c) | The scalar curvature is twice the planar curvature quantity.…; Contracting two Ricci tensors gives the second invariant.…; The two-dimensional Riemann identity fixes the quadratic Riemann invariant.… |

### Explanations added to already numbered displays

- `eq:spatial-rate-app` (279): The spatial block of the Ricci-flow equation directly gives the rate of the induced metric.
- `eq:shift-rate-proof` (280): The shift rate combines the mixed coordinate Ricci components with the change of the induced metric.
- `eq:lapse-rate-proof` (281): The time-time component, after the other rates are inserted, reduces to the normal Ricci projection.

## B. Symbolic and numerical verification

**Notation.** $\mathcal M$ is the subluminal excess Killing norm, $R_{\rm b}$ the reference wall radius, $\lambda$ the flow parameter and $\lambda_\star$ the interior extinction parameter; $Q$ is the initial planar curvature quantity. The file names identify the stored tables rather than new mathematical quantities.

## C. Notation

**Notation.** This global table collects symbols across sections; meanings that depend on context are identified in the relevant section and in the section notes below. A ring denotes seed quantities, whereas the subscript zero on $\beta_0$ denotes a characteristic initial profile.

## Compilation

pdfLaTeX / BibTeX / pdfLaTeX / pdfLaTeX: 38 pages. Final log: no undefined references or citations, no duplicate labels, no overfull boxes. Bibliography unchanged. The source retains its existing automatic date macro.

The full computational result and recorded source revision are provided in the regenerated repository evidence.
