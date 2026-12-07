"""Exact component calculations for the manuscript's geometric sectors.

Every reference value is compared with tensors obtained by coordinate
differentiation of the displayed metric. ``run_checks`` returns expressions and
residuals for the report generator; a nonzero residual must never be relabelled
as a successful calculation. All functions beta_i(t,x,y,z) are unrestricted.
"""
from __future__ import annotations

from itertools import combinations, product
import sympy as sp

from tensor_core import (Geometry, independent_riemann_indices, normal_frame,
                         shift_metric, simplify)


def record(identifier, title, labels, assumptions, expressions, residuals,
           component_tables=None):
    result = dict(id=identifier, title=title, equation_labels=labels,
                  assumptions=assumptions, expressions=expressions,
                  residuals=residuals)
    if component_tables is not None:
        result['component_tables'] = component_tables
    return result


def symmetric_entries(matrix, symbol):
    base = symbol.split('_{', 1)[0]
    return {rf'{base}_{{\hat {i}\hat {j}}}': sp.expand(matrix[i, j])
            for i in range(matrix.rows) for j in range(i, matrix.cols)}


def scalar_wave_operator(geometry, field):
    x = geometry.coordinates
    volume = sp.sqrt(-geometry.metric.det())
    return sp.expand(sum(sp.diff(volume * geometry.inverse[i, j]
                                 * sp.diff(field, x[j]), x[i])
                         for i in range(len(x)) for j in range(len(x))) / volume)


def run_checks():
    records = []
    t, x, y, z = sp.symbols('t x y z', real=True)
    coordinates, spatial = (t, x, y, z), (x, y, z)
    beta = sp.Matrix([sp.Function(f'beta_{i + 1}')(*coordinates)
                      for i in range(3)])
    g = shift_metric(beta)
    geometry = Geometry(g, coordinates)
    frame = normal_frame(beta)
    eta = sp.diag(-1, 1, 1, 1)

    # Independent connection construction, followed by torsion and metric checks.
    connection = geometry.christoffel
    expressions = {r'g_{\mu\nu}': g, r'g^{\mu\nu}': geometry.inverse,
                   r'E^\mu{}_{\hat A}': frame}
    for a in range(4):
        for b in range(4):
            for c in range(b, 4):
                expressions[rf'\Gamma^{{{a}}}_{{{b}{c}}}'] = connection[a][b][c]
    residuals = {'inverse': g * geometry.inverse - sp.eye(4),
                 'orthonormal_frame': frame.T * g * frame - eta}
    for a in range(4):
        for b in range(a, 4):
            for c in range(4):
                residuals[f'metric_compatibility_{a}{b}{c}'] = sp.expand(
                    sp.diff(g[a, b], coordinates[c])
                    - sum(connection[d][c][a] * g[d, b]
                          + connection[d][c][b] * g[a, d] for d in range(4)))
    residuals['determinant'] = sp.expand(g.det() + 1)
    records.append(record('general_metric_connection',
                          'General shift: metric, inverse and all connection components',
                          ['eq:vector-metric', 'eq:christoffel', 'eq:initial-class',
                           'eq:frame-transform-app'],
                          ['Unit lapse and Cartesian Euclidean spatial metric.',
                           'The three beta_i are arbitrary smooth functions of all four coordinates.',
                           'Forty lower-index-symmetric connection components are displayed; torsion supplies the remaining entries.'],
                          expressions, residuals,
                          {'christoffel_coordinates': {
                              f'{a},{b},{c}': connection[a][b][c]
                              for a, b, c in product(range(4), repeat=3)}}))

    # Coordinate acceleration is not the four-acceleration of the normal
    # observers. Both it and their spacetime vorticity are calculated before
    # imposing any equation on the three shift functions.
    normal = frame[:, 0]
    normal_covector = (g * normal).applyfunc(sp.expand)
    normal_covariant_derivative = sp.Matrix(4, 4, lambda a, b: sp.expand(
        sp.diff(normal_covector[b], coordinates[a])
        - sum(connection[c][a][b] * normal_covector[c] for c in range(4))))
    normal_acceleration = sp.Matrix([sp.expand(
        sum(normal[a] * sp.diff(normal[b], coordinates[a]) for a in range(4))
        + sum(connection[b][a][c] * normal[a] * normal[c]
              for a, c in product(range(4), repeat=2))) for b in range(4)])
    covector_projector = sp.eye(4) + normal_covector * normal.T
    spacetime_vorticity = (covector_projector
                          * (normal_covariant_derivative - normal_covariant_derivative.T)
                          * covector_projector.T / 2).applyfunc(sp.expand)
    coordinate_acceleration = sp.Matrix([
        sp.diff(beta[i], t) + sum(beta[j] * sp.diff(beta[i], spatial[j])
                                 for j in range(3)) for i in range(3)])
    records.append(record('general_normal_congruence',
                          'General shift: normal geodesics and spacetime vorticity',
                          ['eq:initial-normal-vector', 'eq:initial-normal-covector',
                           'eq:vector-coordinate-acceleration'],
                          ['Unit lapse; all three shift functions remain arbitrary.',
                           'The spacetime vorticity is the spatially projected antisymmetric covariant derivative of n_flat.',
                           'The coordinate acceleration D beta may be nonzero although the normal four-acceleration vanishes.'],
                          {r'n^\mu': normal, r'n_\mu': normal_covector,
                           r'(\nabla_n n)^\mu': normal_acceleration,
                           r'\varpi_{\mu\nu}': spacetime_vorticity,
                           r'D\boldsymbol\beta': coordinate_acceleration},
                          {'normal_covector': normal_covector - sp.Matrix([-1, 0, 0, 0]),
                           'normal_unit': sp.expand((normal.T * g * normal)[0] + 1),
                           'normal_four_acceleration': normal_acceleration,
                           'spacetime_vorticity': spacetime_vorticity},
                          {'normal_covariant_derivative': {
                              f'{a},{b}': normal_covariant_derivative[a, b]
                              for a, b in product(range(4), repeat=2)}}))

    gradient = sp.Matrix(3, 3, lambda i, j: sp.diff(beta[i], spatial[j]))
    strain, rotation = (gradient + gradient.T) / 2, (gradient - gradient.T) / 2
    theta = sp.trace(strain)
    derivative = lambda f: sp.diff(f, t) + sum(beta[i] * sp.diff(f, spatial[i])
                                             for i in range(3))
    laplace = lambda f: sum(sp.diff(f, coordinate, 2) for coordinate in spatial)
    strain_rate = strain.applyfunc(derivative)
    commutator = strain * rotation - rotation * strain
    expected_ricci = sp.zeros(4)
    expected_ricci[0, 0] = -derivative(theta) - sp.trace(strain * strain)
    for i in range(3):
        expected_ricci[0, i + 1] = expected_ricci[i + 1, 0] = (
            laplace(beta[i]) - sp.diff(theta, spatial[i])) / 2
        for j in range(3):
            expected_ricci[i + 1, j + 1] = (strain_rate[i, j]
                                           + theta * strain[i, j]
                                           + commutator[i, j])
    ricci_frame = geometry.frame_ricci(frame)
    scalar = geometry.scalar
    expected_scalar = 2 * derivative(theta) + theta ** 2 + sp.trace(strain * strain)
    einstein_frame = (frame.T * geometry.einstein * frame).applyfunc(sp.expand)
    expressions = {r'\mathsf L': gradient, 'S': strain, 'W': rotation,
                   r'\theta': theta, 'R': sp.expand(scalar)}
    expressions.update(symmetric_entries(ricci_frame, r'R_{\hat A\hat B}'))
    expressions.update(symmetric_entries(einstein_frame, r'G_{\hat A\hat B}'))
    expressions[r'\mathcal H'] = (theta ** 2 - sp.trace(strain ** 2)) / 2
    residuals = {f'ricci_{i}{j}': sp.expand(ricci_frame[i, j] - expected_ricci[i, j])
                 for i in range(4) for j in range(i, 4)}
    residuals['scalar_curvature'] = sp.expand(scalar - expected_scalar)
    residuals['einstein_contraction'] = sp.expand(sum(eta[i, i] * einstein_frame[i, i]
                                                    for i in range(4)) + scalar)
    residuals['hamiltonian_constraint'] = sp.expand(
        einstein_frame[0, 0] - (theta ** 2 - sp.trace(strain ** 2)) / 2)
    residuals['spatial_trace'] = sp.expand(sum(ricci_frame[i, i] for i in range(1, 4))
                                          - derivative(theta) - theta ** 2)
    acceleration = beta.applyfunc(derivative)
    acceleration_gradient = sp.Matrix(3, 3, lambda i, j: sp.diff(acceleration[i], spatial[j]))
    residuals['gradient_acceleration'] = (gradient.applyfunc(derivative)
                                         - acceleration_gradient + gradient ** 2).applyfunc(sp.expand)
    residuals['normal_acceleration_form'] = sp.expand(
        ricci_frame[0, 0] + sum(sp.diff(acceleration[i], spatial[i]) for i in range(3))
        - sp.trace(rotation ** 2))
    residuals['spatial_acceleration_form'] = (
        ricci_frame[1:4, 1:4] - (acceleration_gradient + acceleration_gradient.T) / 2
        - theta * strain + strain ** 2 + rotation ** 2 - commutator).applyfunc(sp.expand)
    shear = strain - theta * sp.eye(3) / 3
    residuals['raychaudhuri'] = sp.expand(ricci_frame[0, 0] + derivative(theta)
                                         + theta ** 2 / 3 + sp.trace(shear ** 2))
    residuals['trace_free_spatial'] = (
        ricci_frame[1:4, 1:4] - sum(ricci_frame[i, i] for i in range(1, 4)) * sp.eye(3) / 3
        - shear.applyfunc(derivative) - theta * shear
        - (shear * rotation - rotation * shear)).applyfunc(sp.expand)
    records.append(record('general_ricci_einstein',
                          'General shift: Ricci, Einstein, expansion and strain',
                          ['eq:vector-gradient', 'eq:vector-material', 'eq:vector-ricci',
                           'eq:vector-ricci-traces', 'eq:vector-raychaudhuri',
                           'eq:vector-shear-ricci', 'eq:vector-gradient-acceleration',
                           'eq:vector-acceleration-ricci'],
                          ['All four-coordinate dependence is retained; no vector Burgers or vacuum equation is imposed.',
                           'Indices 0,1,2,3 in the component list denote the adapted orthonormal frame n,x,y,z.'],
                          expressions, residuals,
                          {'ricci_orthonormal': {f'{i},{j}': ricci_frame[i, j]
                                                 for i, j in product(range(4), repeat=2)},
                           'einstein_orthonormal': {f'{i},{j}': einstein_frame[i, j]
                                                    for i, j in product(range(4), repeat=2)}}))

    # Raw coordinate curvature is used to test the symmetries, not to assume them.
    residuals = {}
    for a, b, c, d in product(range(4), repeat=4):
        residuals[f'first_pair_{a}{b}{c}{d}'] = sp.expand(
            geometry.riemann_down(a, b, c, d) + geometry.riemann_down(b, a, c, d))
        residuals[f'pair_exchange_{a}{b}{c}{d}'] = sp.expand(
            geometry.riemann_down(a, b, c, d) - geometry.riemann_down(c, d, a, b))
        residuals[f'bianchi_{a}{b}{c}{d}'] = sp.expand(
            geometry.riemann_down(a, b, c, d) + geometry.riemann_down(a, c, d, b)
            + geometry.riemann_down(a, d, b, c))
    pairs = list(combinations(range(4), 2))
    frame_components = {}
    for p, first in enumerate(pairs):
        for second in pairs[p:]:
            a, b, c, d = first + second
            value = geometry.frame_riemann(frame, a, b, c, d)
            frame_components[(a, b, c, d)] = value
            if a == 0 and c == 0:
                i, j = b - 1, d - 1
                expected = -strain_rate[i, j] - commutator[i, j] - (strain ** 2)[i, j]
            elif a == 0:
                expected = sp.diff(rotation[c - 1, d - 1], spatial[b - 1])
            else:
                i, j, k, l = a - 1, b - 1, c - 1, d - 1
                expected = strain[i, k] * strain[j, l] - strain[i, l] * strain[j, k]
            residuals[f'frame_projection_{a}{b}{c}{d}'] = sp.expand(value - expected)
    expressions = {rf'R_{{\hat {a}\hat {b}\hat {c}\hat {d}}}': frame_components[(a, b, c, d)]
                   for a, b, c, d in independent_riemann_indices()}
    # Reconstruct the complete 256-entry array only after the raw symmetries
    # and the twenty-one frame projection formulas have been checked.
    full_frame = {}
    for a, b, c, d in product(range(4), repeat=4):
        if a == b or c == d:
            value = sp.S.Zero
        else:
            sign = (-1 if a > b else 1) * (-1 if c > d else 1)
            first, second = tuple(sorted((a, b))), tuple(sorted((c, d)))
            if first > second:
                first, second = second, first
            value = sign * frame_components[first + second]
        full_frame[f'{a},{b},{c},{d}'] = value
    records.append(record('general_riemann',
                          'General shift: the full Riemann tensor and its algebraic identities',
                          ['eq:curvature-convention', 'eq:vector-riemann-projections'],
                          ['Twenty independent components are displayed; all twenty-one bivector entries are compared with the strain/rotation formulas.',
                           'First-pair antisymmetry, pair exchange and the algebraic Bianchi identity are checked on all 256 raw coordinate entries.',
                           'The JSON component table contains all 256 orthonormal-frame entries, reconstructed with the verified symmetries.'],
                          expressions, residuals,
                          {'riemann_orthonormal': full_frame}))

    inverse_rate = 2 * geometry.inverse * geometry.ricci * geometry.inverse
    lapse_rate = sp.expand(inverse_rate[0, 0] / 2)
    shift_rate = sp.Matrix([sp.expand(
        (inverse_rate[0, i + 1] * geometry.inverse[0, 0]
         - geometry.inverse[0, i + 1] * inverse_rate[0, 0]) / geometry.inverse[0, 0] ** 2)
                           for i in range(3)])
    spatial_rate = -2 * geometry.ricci[1:4, 1:4]
    expected_shift_rate = sp.Matrix([laplace(beta[i]) - sp.diff(theta, spatial[i])
                                    for i in range(3)])
    records.append(record('general_initial_flow',
                          'General shift: initial lapse, spatial-metric and shift rates',
                          ['eq:vector-evolved-adm', 'eq:vector-initial-flow',
                           'eq:adm-component-identities', 'eq:shift-rate-proof', 'eq:lapse-rate-proof'],
                          ['The metric variation is delta g=-2 Ricci in fixed spacetime coordinates.',
                           'The independent inverse-metric variation is delta(g inverse)=2(g inverse) Ricci (g inverse).',
                           'Rates are initial tangents, not an autonomous flow on the original restricted ansatz.'],
                          {r'\partial_\lambda\alpha\vert_0': lapse_rate,
                           r'\partial_\lambda h\vert_0': spatial_rate,
                           r'\partial_\lambda\boldsymbol\beta\vert_0': shift_rate},
                          {'lapse_rate': sp.expand(lapse_rate - ricci_frame[0, 0]),
                           'spatial_rate': (spatial_rate + 2 * expected_ricci[1:4, 1:4]).applyfunc(sp.expand),
                           'shift_rate': (shift_rate - expected_shift_rate).applyfunc(sp.expand)}))

    one = sp.Function('beta')(*coordinates)
    one_geometry = Geometry(shift_metric([one, 0, 0]), coordinates)
    one_frame = normal_frame([one, 0, 0])
    one_ricci = one_geometry.frame_ricci(one_frame)
    q = sp.diff(one, y) ** 2 + sp.diff(one, z) ** 2
    Q = sp.diff(sp.diff(one, t) + one * sp.diff(one, x), x)
    material = lambda f: sp.diff(f, t) + one * sp.diff(f, x)
    cy = material(sp.diff(one, y)) / 2 + sp.diff(one, x) * sp.diff(one, y)
    cz = material(sp.diff(one, z)) / 2 + sp.diff(one, x) * sp.diff(one, z)
    transverse_laplace = sp.diff(one, y, 2) + sp.diff(one, z, 2)
    stated_ricci = sp.Matrix([
        [-Q - q/2, transverse_laplace/2, -sp.diff(one, x, y)/2, -sp.diff(one, x, z)/2],
        [transverse_laplace/2, Q - q/2, cy, cz],
        [-sp.diff(one, x, y)/2, cy, sp.diff(one, y)**2/2, sp.diff(one, y)*sp.diff(one, z)/2],
        [-sp.diff(one, x, z)/2, cz, sp.diff(one, y)*sp.diff(one, z)/2, sp.diff(one, z)**2/2]])
    stated_einstein = sp.Matrix([
        [-q/4, transverse_laplace/2, -sp.diff(one, x, y)/2, -sp.diff(one, x, z)/2],
        [transverse_laplace/2, -3*q/4, cy, cz],
        [-sp.diff(one, x, y)/2, cy, -Q+(sp.diff(one,y)**2-sp.diff(one,z)**2)/4, sp.diff(one,y)*sp.diff(one,z)/2],
        [-sp.diff(one,x,z)/2, cz, sp.diff(one,y)*sp.diff(one,z)/2, -Q-(sp.diff(one,y)**2-sp.diff(one,z)**2)/4]])
    one_einstein = (one_frame.T * one_geometry.einstein * one_frame).applyfunc(sp.expand)
    expressions = symmetric_entries(one_ricci, r'R_{\hat A\hat B}')
    expressions.update(symmetric_entries(one_einstein, r'G_{\hat A\hat B}'))
    expressions.update({'R': one_geometry.scalar, 'Q': Q, 'q': q})
    residuals = {f'ricci_{i}{j}': sp.expand(one_ricci[i,j]-stated_ricci[i,j])
                 for i in range(4) for j in range(i,4)}
    residuals.update({f'einstein_{i}{j}': sp.expand(one_einstein[i,j]-stated_einstein[i,j])
                      for i in range(4) for j in range(i,4)})
    residuals['scalar'] = sp.expand(one_geometry.scalar - 2*Q - q/2)
    residuals['eulerian_energy'] = sp.expand(one_einstein[0,0]+q/4)
    expressions.update({r'\partial_\lambda\alpha\vert_0':one_ricci[0,0],
                        r'\partial_\lambda\boldsymbol\beta\vert_0':2*one_ricci[0,1:4].T})
    residuals['scalar_lapse_rate']=sp.expand(one_ricci[0,0]+Q+q/2)
    residuals['scalar_shift_rate']=(2*one_ricci[0,1:4].T-sp.Matrix([
        transverse_laplace,-sp.diff(one,x,y),-sp.diff(one,x,z)])).applyfunc(sp.expand)
    rates = -2 * one_geometry.ricci[1:4,1:4]
    residuals.update({'hxx_rate':sp.expand(rates[0,0]+2*Q-q),
                      'hxy_rate':sp.expand(rates[0,1]+2*cy),
                      'hxz_rate':sp.expand(rates[0,2]+2*cz),
                      'hyy_rate':sp.expand(rates[1,1]+sp.diff(one,y)**2),
                      'hyz_rate':sp.expand(rates[1,2]+sp.diff(one,y)*sp.diff(one,z)),
                      'hzz_rate':sp.expand(rates[2,2]+sp.diff(one,z)**2)})
    records.append(record('one_component_curvature',
                          'One-component shift: every Ricci and Einstein component',
                          ['eq:scalar-coframe','eq:scalar-aux','eq:scalar-Ricci','eq:scalar-R',
                           'eq:full-Einstein-app','eq:energy-contraction',
                           'eq:scalar-hxx','eq:scalar-hxa','eq:scalar-hab','eq:scalar-other-rates'],
                          ['The scalar shift beta(t,x,y,z) has arbitrary transverse and physical-time dependence.',
                           'All ten independent entries of both symmetric curvature tensors are checked.'],
                          expressions,residuals))

    # A direct radial chain-rule check closes the previous script's explicit gap.
    speed = sp.Function('v_s')(t)
    centre = sp.Function('x_s')(t)
    radius = sp.sqrt((x-centre)**2+y**2+z**2)
    profile = sp.Function('f')
    radial_beta = speed*profile(radius)
    fy, fz = sp.diff(radial_beta,y), sp.diff(radial_beta,z)
    expected_fy = speed*sp.Subs(sp.Derivative(profile(sp.Symbol('r')),sp.Symbol('r')),sp.Symbol('r'),radius)*y/radius
    expected_fz = speed*sp.Subs(sp.Derivative(profile(sp.Symbol('r')),sp.Symbol('r')),sp.Symbol('r'),radius)*z/radius
    radial_energy = -(fy**2+fz**2)/(32*sp.pi)
    fprime = sp.Subs(sp.Derivative(profile(sp.Symbol('r')),sp.Symbol('r')),sp.Symbol('r'),radius)
    records.append(record('radial_rates',
                          'Radial regulating profile: off-axis rates and energy',
                          ['eq:radial-rates','eq:energy-radial','eq:alcubierre-profile'],
                          ['r_s>0; removable axis or centre limits require the smooth regulating profile.',
                           'The prescribed speed and centre may depend on physical time.'],
                          {r'r_s':radius,r'\beta_y':fy,r'\beta_z':fz,
                           r'\partial_\lambda h_{yy}\vert_0':-fy**2,
                           r'\partial_\lambda h_{zz}\vert_0':-fz**2,
                           r'\mathcal E':radial_energy},
                          {'radial_y_derivative':simplify(fy-expected_fy),
                           'radial_z_derivative':simplify(fz-expected_fz),
                           'radial_hyy':simplify(-fy**2+speed**2*fprime**2*y**2/radius**2),
                           'radial_hzz':simplify(-fz**2+speed**2*fprime**2*z**2/radius**2),
                           'radial_energy':simplify(radial_energy+speed**2*fprime**2*(y**2+z**2)/(32*sp.pi*radius**2))}))

    planar = sp.Function('beta_p')(t,x)
    planar_geometry = Geometry(shift_metric([planar,0,0]),coordinates)
    planar_frame = normal_frame([planar,0,0])
    planar_q = sp.diff(sp.diff(planar,t)+planar*sp.diff(planar,x),x)
    planar_ricci = planar_geometry.frame_ricci(planar_frame)
    ricci_square = sp.trace(planar_geometry.inverse*planar_geometry.ricci
                            *planar_geometry.inverse*planar_geometry.ricci)
    kretschmann = planar_geometry.kretschmann(planar_frame)
    records.append(record('planar_product_curvature',
                          'Planar product: full curvature, tidal component and scalar invariants',
                          ['eq:product','eq:planar-ricci','eq:two-dimensional-riemann',
                           'eq:planar-einstein','eq:tidal-curvature','eq:planar-invariants-app'],
                          ['The shift depends only on physical time t and longitudinal x.',
                           'The transverse plane is an unchanged direct product factor.'],
                          {r'R_{\hat A\hat B}':planar_ricci,
                           r'G_{\hat A\hat B}':(planar_frame.T*planar_geometry.einstein*planar_frame).applyfunc(sp.expand),
                           'R':planar_geometry.scalar,
                           r'R_{\mu\nu}R^{\mu\nu}':simplify(ricci_square),
                           r'R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}':kretschmann,
                           r'R_{\hat1\hat0\hat1\hat0}':planar_geometry.frame_riemann(planar_frame,1,0,1,0)},
                          {'ricci_tensor':(planar_ricci-sp.diag(-planar_q,planar_q,0,0)).applyfunc(sp.expand),
                           'scalar':sp.expand(planar_geometry.scalar-2*planar_q),
                           'ricci_square':sp.expand(ricci_square-2*planar_q**2),
                           'kretschmann':sp.expand(kretschmann-4*planar_q**2),
                           'tidal':sp.expand(planar_geometry.frame_riemann(planar_frame,1,0,1,0)+planar_q)}))

    lam = sp.Symbol('lambda',real=True)
    seed_shift = sp.Function('beta_star')(t,x)
    u = sp.Function('u')(lam,t,x)
    seed = Geometry(shift_metric([seed_shift]),(t,x))
    conformal = Geometry(sp.exp(2*u)*seed.metric,(t,x))
    seed_q = sp.diff(sp.diff(seed_shift,t)+seed_shift*sp.diff(seed_shift,x),x)
    box_u = scalar_wave_operator(seed,u)
    psi = sp.Function('psi')(t,x)
    box_psi = scalar_wave_operator(seed,psi)
    explicit_box = (-sp.diff(psi,t,2)-2*seed_shift*sp.diff(psi,t,x)
                    +(1-seed_shift**2)*sp.diff(psi,x,2)-sp.diff(seed_shift,x)*sp.diff(psi,t)
                    -(sp.diff(seed_shift,t)+2*seed_shift*sp.diff(seed_shift,x))*sp.diff(psi,x))
    flow_factor = sp.diff(sp.exp(2*u),lam)-2*box_u+2*seed_q
    records.append(record('conformal_curvature',
                          'General conformal longitudinal metric and its flow reduction',
                          ['eq:conformal-family','eq:conformal-Ricci','eq:conformal-flow','eq:explicit-box'],
                          ['u(lambda,t,x) is arbitrary and real; exp(2u)>0.',
                           'Lambda derivatives are independent of all spacetime derivatives.',
                           'The factor F below is the unsolved flow residual; comparison with F times the seed proves the reduction, not existence.'],
                          {r'g_{2,*}':seed.metric,r'g_{2,*}^{-1}':seed.inverse,
                           r'\mathrm{Ric}[e^{2u}g_{2,*}]':conformal.ricci,
                           r'R[e^{2u}g_{2,*}]':simplify(conformal.scalar),
                           r'\Box_*\psi':box_psi,'F':flow_factor},
                          {'conformal_ricci':(conformal.ricci-(seed_q-box_u)*seed.metric).applyfunc(simplify),
                           'conformal_scalar':simplify(conformal.scalar-sp.exp(-2*u)*(2*seed_q-2*box_u)),
                           'explicit_wave_operator':sp.expand(box_psi-explicit_box),
                           'flow_reduction':(sp.diff(conformal.metric,lam)+2*conformal.ricci-flow_factor*seed.metric).applyfunc(simplify)}))

    a = sp.Symbol('a',nonzero=True,real=True)
    chi = 1-2*a**2*lam
    affine_metric = sp.diag(1,1,1,1)
    affine_metric[:2,:2] = chi*shift_metric([a*x])
    affine_geometry = Geometry(affine_metric,coordinates)
    records.append(record('affine_conformal_flow',
                          'Affine seed: an exact parameter-dependent metric',
                          ['eq:exact-shrinking','eq:exact-shrinking-R'],
                          ['a is nonzero and 1-2 a^2 lambda>0.',
                           'The shift is spatially nonlocalised; no localised bubble or existence theorem follows.'],
                          {r'g_{\mu\nu}(\lambda)':affine_metric,
                           r'R_{\mu\nu}(\lambda)':affine_geometry.ricci,
                           r'R(\lambda)':simplify(affine_geometry.scalar)},
                          {'flow':(sp.diff(affine_metric,lam)+2*affine_geometry.ricci).applyfunc(simplify),
                           'scalar':simplify(affine_geometry.scalar-2*a**2/chi)}))

    # Independent coordinate examples, including curved vacuum fixed points.
    isotropic_beta = [x/t,y/t,z/t]
    isotropic = Geometry(shift_metric(isotropic_beta),coordinates)
    isotropic_frame = normal_frame(isotropic_beta)
    isotropic_ricci = isotropic.frame_ricci(isotropic_frame)
    records.append(record('isotropic_burgers_counterexample',
                          'Isotropic vector Burgers: nonvacuum counterexample',
                          ['eq:vector-burgers-counterexample','eq:vector-counterexample-curvature'],
                          ['t>0; beta=x/t is not spatially localised.'],
                          {r'R_{\hat A\hat B}':isotropic_ricci,'R':simplify(isotropic.scalar),
                           r'D\boldsymbol\beta':sp.Matrix([sp.diff(v,t)+sum(isotropic_beta[k]*sp.diff(v,spatial[k]) for k in range(3)) for v in isotropic_beta])},
                          {'ricci':(isotropic_ricci-sp.diag(0,2/t**2,2/t**2,2/t**2)).applyfunc(simplify),
                           'scalar':simplify(isotropic.scalar-6/t**2)}))

    exponents = [sp.Rational(-1,3),sp.Rational(2,3),sp.Rational(2,3)]
    kasner_beta = [exponents[i]*spatial[i]/t for i in range(3)]
    kasner = Geometry(shift_metric(kasner_beta),coordinates)
    kasner_k = kasner.kretschmann(normal_frame(kasner_beta))
    records.append(record('kasner_curved_vacuum',
                          'Kasner: curved Ricci-flat geometry in a flat-slice chart',
                          ['eq:vector-kasner'],
                          ['t>0 and exponents (-1/3,2/3,2/3).'],
                          {r'R_{\mu\nu}':kasner.ricci,
                           r'R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}':kasner_k},
                          {'vacuum':kasner.ricci.applyfunc(simplify),
                           'kretschmann':simplify(kasner_k-sp.Rational(64,27)/t**4)}))

    r, polar, azimuth = sp.symbols('r vartheta varphi',positive=True,real=True)
    mass = sp.Symbol('M',positive=True,real=True)
    river = sp.sqrt(2*mass/r)
    schwarzschild_metric = sp.Matrix([[-1+river**2,river,0,0],
                                     [river,1,0,0],[0,0,r**2,0],
                                     [0,0,0,r**2*sp.sin(polar)**2]])
    schwarzschild = Geometry(schwarzschild_metric,(t,r,polar,azimuth))
    schwarzschild_frame = sp.Matrix([[1,0,0,0],[-river,1,0,0],
                                     [0,0,1/r,0],[0,0,0,1/(r*sp.sin(polar))]])
    schwarzschild_k = schwarzschild.kretschmann(schwarzschild_frame)
    records.append(record('schwarzschild_river',
                          'Schwarzschild in Painleve--Gullstrand coordinates',
                          ['eq:vector-schwarzschild-pg'],
                          ['M>0, r>0 and a regular angular chart away from its polar-coordinate axes.'],
                          {r'g_{\mu\nu}':schwarzschild_metric,
                           r'R_{\mu\nu}':schwarzschild.ricci.applyfunc(simplify),
                           r'R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}':schwarzschild_k,
                           r'D\beta^r':simplify((-river)*sp.diff(-river,r))},
                          {'vacuum':schwarzschild.ricci.applyfunc(simplify),
                           'kretschmann':simplify(schwarzschild_k-48*mass**2/r**6),
                           'coordinate_acceleration':simplify((-river)*sp.diff(-river,r)+mass/r**2)}))
    return records


if __name__ == '__main__':
    import time
    start=time.perf_counter()
    records=run_checks()
    failures=[]
    from tensor_core import zero
    for item in records:
        bad=[name for name,value in item['residuals'].items() if not zero(value)]
        print(('FAIL' if bad else 'PASS'),item['id'],len(item['residuals']),bad)
        failures.extend((item['id'],name) for name in bad)
    print('Records:',len(records),'seconds:',round(time.perf_counter()-start,3))
    if failures:raise SystemExit(1)
