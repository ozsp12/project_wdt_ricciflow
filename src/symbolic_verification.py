#!/usr/bin/env python3
"""Independent exact checks for the Ricci-flow/warp-drive manuscript.

The principal check constructs coordinate Christoffel symbols and Ricci curvature
from arbitrary metric two-jets, then compares their orthonormal projections with
the compact strain/vorticity formula. No relativity package is required.

Run from the repository root with python src/symbolic_verification.py.
"""
from __future__ import annotations

import random
import sympy as sp


from symbolic_records import Checks


def coordinate_ricci_from_jets(g, dg, ddg):
    """Use R_bc = d_a Gamma^a_bc - d_c Gamma^a_ba + Gamma Gamma."""
    n = 4
    inverse = g.inv()
    dinverse = [-inverse * dg[k] * inverse for k in range(n)]
    gamma = [[[sp.S.Zero for _ in range(n)] for _ in range(n)]
             for _ in range(n)]
    dgamma = [[[[sp.S.Zero for _ in range(n)] for _ in range(n)]
              for _ in range(n)] for _ in range(n)]
    for a in range(n):
        for b in range(n):
            for c in range(n):
                gamma[a][b][c] = sum(
                    inverse[a, d] * (dg[b][d, c] + dg[c][d, b] - dg[d][b, c])
                    for d in range(n)) / 2
                for ell in range(n):
                    dgamma[ell][a][b][c] = sum(
                        dinverse[ell][a, d] *
                        (dg[b][d, c] + dg[c][d, b] - dg[d][b, c])
                        + inverse[a, d] *
                        (ddg[ell][b][d, c] + ddg[ell][c][d, b]
                         - ddg[ell][d][b, c]) for d in range(n)) / 2
    return sp.Matrix(n, n, lambda b, c: sum(
        dgamma[a][a][b][c] - dgamma[c][a][b][a]
        + sum(gamma[a][a][d] * gamma[d][b][c]
              - gamma[a][c][d] * gamma[d][b][a] for d in range(n))
        for a in range(n)))


def generic_two_jet_check(tests: Checks, seed: int) -> None:
    """Exact dense second-jet check, including nonzero velocity and vorticity."""
    random_generator = random.Random(seed)
    rational = lambda: sp.Rational(random_generator.randint(-5, 5), 7)
    velocity = sp.Matrix([rational() for _ in range(3)])
    first = [sp.Matrix([rational() for _ in range(3)]) for _ in range(4)]
    second = [[None for _ in range(4)] for _ in range(4)]
    for a in range(4):
        for b in range(a, 4):
            second[a][b] = second[b][a] = sp.Matrix(
                [rational() for _ in range(3)])
    g = sp.eye(4)
    g[0, 0] = velocity.dot(velocity) - 1
    for i in range(3):
        g[0, i + 1] = g[i + 1, 0] = -velocity[i]
    dg, ddg = [], [[None for _ in range(4)] for _ in range(4)]
    for a in range(4):
        derivative = sp.zeros(4)
        derivative[0, 0] = 2 * velocity.dot(first[a])
        for i in range(3):
            derivative[0, i + 1] = derivative[i + 1, 0] = -first[a][i]
        dg.append(derivative)
        for b in range(4):
            derivative2 = sp.zeros(4)
            derivative2[0, 0] = 2 * (first[a].dot(first[b])
                                      + velocity.dot(second[a][b]))
            for i in range(3):
                derivative2[0, i + 1] = derivative2[i + 1, 0] = -second[a][b][i]
            ddg[a][b] = derivative2
    ricci_coordinate = coordinate_ricci_from_jets(g, dg, ddg)
    frame = sp.eye(4)
    for i in range(3):
        frame[i + 1, 0] = velocity[i]
    ricci_frame = frame.T * ricci_coordinate * frame
    gradient = sp.Matrix(3, 3, lambda i, j: first[j + 1][i])
    strain = (gradient + gradient.T) / 2
    rotation = (gradient - gradient.T) / 2
    expansion = sp.trace(strain)
    dstrain = [sp.Matrix(3, 3, lambda i, j:
               (second[a][j + 1][i] + second[a][i + 1][j]) / 2)
               for a in range(4)]
    material_strain = dstrain[0] + sum(
        (velocity[k] * dstrain[k + 1] for k in range(3)), sp.zeros(3))
    material_expansion = sp.trace(material_strain)
    mixed = sp.Matrix([sum(second[j + 1][j + 1][i] for j in range(3))
                       - sum(second[i + 1][j + 1][j] for j in range(3))
                       for i in range(3)]) / 2
    spatial = (material_strain + expansion * strain
               + strain * rotation - rotation * strain)
    expected = sp.zeros(4)
    expected[0, 0] = -material_expansion - sp.trace(strain * strain)
    expected[1:4, 1:4] = spatial
    for i in range(3):
        expected[0, i + 1] = expected[i + 1, 0] = mixed[i]
    def check(label, description, residual):
        tests.check(label, f"Two-jet seed {seed}, {description}", residual, rational=True)

    check("eq:vector-ricci", "adapted-frame Ricci tensor", ricci_frame - expected)

    # Reconstruct lapse, shift and spatial rates from the coordinate Ricci tensor.
    h_s = -2 * ricci_coordinate[1:4, 1:4]
    v_s = 2 * ricci_coordinate[0, 1:4].T - h_s * velocity
    alpha_s = (2 * ricci_coordinate[0, 0]
               + (velocity.T * h_s * velocity)[0]
               + 2 * velocity.dot(v_s)) / 2
    check("eq:vector-initial-flow", "spatial metric rate", h_s + 2*spatial)
    check("eq:vector-initial-flow", "shift rate", v_s - 2*mixed)
    check("eq:vector-initial-flow", "lapse rate", alpha_s - expected[0, 0])

    # Independent acceleration-gradient rewriting.
    acceleration_gradient = sp.Matrix(3, 3, lambda i, j:
        second[j + 1][0][i] + sum(
            first[j + 1][k] * gradient[i, k]
            + velocity[k] * second[j + 1][k + 1][i] for k in range(3)))
    acceleration_spatial = ((acceleration_gradient + acceleration_gradient.T) / 2
                            + expansion * strain - strain * strain
                            - rotation * rotation
                            + strain * rotation - rotation * strain)
    check("eq:vector-acceleration-ricci", "acceleration form of spatial Ricci tensor",
          spatial - acceleration_spatial)
    check("eq:vector-acceleration-ricci", "acceleration form of normal Ricci component",
          expected[0, 0] + sp.trace(acceleration_gradient) - sp.trace(rotation * rotation))


def scalar_and_example_checks(tests: Checks) -> None:
    t, x, y, z, s = sp.symbols("t x y z s", real=True)
    beta = sp.Function("beta")(t, x, y, z)
    gradient = sp.Matrix([[sp.diff(beta, x), sp.diff(beta, y), sp.diff(beta, z)],
                          [0, 0, 0], [0, 0, 0]])
    strain, rotation = (gradient + gradient.T) / 2, (gradient - gradient.T) / 2
    material = lambda expression: sp.diff(expression, t) + beta * sp.diff(expression, x)
    spatial = strain.applyfunc(material) + sp.trace(strain) * strain + strain * rotation - rotation * strain
    A = sp.diff(sp.diff(beta, t) + beta * sp.diff(beta, x), x)
    q = sp.diff(beta, y)**2 + sp.diff(beta, z)**2
    expected = sp.Matrix([[A - q/2,
        material(sp.diff(beta, y))/2 + sp.diff(beta, x)*sp.diff(beta, y),
        material(sp.diff(beta, z))/2 + sp.diff(beta, x)*sp.diff(beta, z)],
        [material(sp.diff(beta, y))/2 + sp.diff(beta, x)*sp.diff(beta, y),
         sp.diff(beta, y)**2/2, sp.diff(beta, y)*sp.diff(beta, z)/2],
        [material(sp.diff(beta, z))/2 + sp.diff(beta, x)*sp.diff(beta, z),
         sp.diff(beta, y)*sp.diff(beta, z)/2, sp.diff(beta, z)**2/2]])
    check = tests.check
    check("eq:scalar-Ricci", "Reduction of the vector formula to a longitudinal shift",
          spatial - expected)

    # Substitute the smooth radial profile away from its origin.
    speed = sp.symbols("v_s", real=True)
    radius = sp.sqrt((x-sp.Function("x_s")(t))**2 + y**2 + z**2)
    f = sp.Function("f")
    r = sp.Symbol("r", positive=True)
    derivative = sp.diff(f(r), r).subs(r, radius)
    for j, transverse in enumerate((y,z), start=1):
        rate = -2*expected[j,j].subs(beta, speed*f(radius)).doit()
        check("eq:radial-rates", f"Radial wall, spatial metric rate h_{transverse}{transverse}",
              rate + speed**2 * derivative**2 * transverse**2 / radius**2)

    gamma = sp.symbols("gamma", real=True, nonzero=True)
    chi = 1 - 2*gamma**2*s
    check("eq:exact-shrinking", "Affine multiplier rate", sp.diff(chi, s) + 2*gamma**2)
    check("eq:exact-shrinking-R", "Scalar curvature times affine multiplier",
          (2*gamma**2/chi) * chi - 2*gamma**2)

    H = 1/t
    check("eq:vector-counterexample-strain", "Isotropic Burgers acceleration coefficient",
          sp.diff(H, t) + H**2)
    check("eq:vector-counterexample-curvature", "Isotropic spatial Ricci eigenvalue",
          sp.diff(H, t) + 3*H**2 - 2/t**2)

    # The particular Kasner exponents used for the curvature invariant.
    p = [sp.Rational(-1, 3), sp.Rational(2, 3), sp.Rational(2, 3)]
    check("eq:vector-kasner-shift", "Kasner exponent sum", sum(p)-1, rational=True)
    check("eq:vector-kasner-shift", "Kasner sum of squares",
          sum(pi**2 for pi in p)-1, rational=True)
    for axis, pi in zip((x,y,z), p):
        check("eq:vector-kasner", f"Kasner spatial Ricci component R_{axis}{axis}",
              pi * (sum(p)-1) / t**2)
    kretschmann = 4 * (sum(pi*pi*(pi-1)**2 for pi in p)
        + sum(p[i]**2*p[j]**2 for i in range(3) for j in range(i+1, 3))) / t**4
    check("eq:vector-kasner-invariant", "Kasner Kretschmann scalar",
          kretschmann - sp.Rational(64, 27)/t**4)

    # Schwarzschild in Painlevé–Gullstrand coordinates.
    mass = sp.symbols("M", positive=True)
    velocity = -sp.sqrt(2*mass/r)
    radial_strain, tangential_strain = sp.diff(velocity, r), velocity/r
    theta = radial_strain + 2*tangential_strain
    check("eq:vector-schwarzschild-pg", "Schwarzschild normal Ricci component",
          -velocity*sp.diff(theta, r) - radial_strain**2 - 2*tangential_strain**2)
    for direction, eigenvalue in (("radial",radial_strain),("tangential",tangential_strain)):
        check("eq:vector-schwarzschild-pg", f"Schwarzschild {direction} Ricci eigenvalue",
              velocity*sp.diff(eigenvalue, r) + theta*eigenvalue)
    check("eq:vector-schwarzschild-acceleration", "Radial coordinate acceleration",
          velocity*sp.diff(velocity, r) + mass/r**2)


def general_conformal_ricci_check(tests: Checks) -> None:
    """Derive conformal Ricci directly, without using the conformal law."""
    t, x = sp.symbols("t x", real=True)
    coordinates = (t, x)
    beta = sp.Function("beta")(t, x)
    u = sp.Function("u")(t, x)
    seed = sp.Matrix([[beta**2 - 1, -beta], [-beta, 1]])
    metric = sp.exp(2*u) * seed
    inverse = metric.inv().applyfunc(sp.simplify)
    gamma = [[[sp.simplify(sum(
        inverse[a, d] * (sp.diff(metric[d, c], coordinates[b])
                         + sp.diff(metric[d, b], coordinates[c])
                         - sp.diff(metric[b, c], coordinates[d]))
        for d in range(2)) / 2)
        for c in range(2)] for b in range(2)] for a in range(2)]
    ricci = sp.Matrix(2, 2, lambda b, c: sp.simplify(sum(
        sp.diff(gamma[a][b][c], coordinates[a])
        - sp.diff(gamma[a][b][a], coordinates[c])
        + sum(gamma[a][a][d] * gamma[d][b][c]
              - gamma[a][c][d] * gamma[d][b][a] for d in range(2))
        for a in range(2))))
    Q = sp.diff(sp.diff(beta, t) + beta*sp.diff(beta, x), x)
    box_u = (-sp.diff(u, t, t) - 2*beta*sp.diff(u, t, x)
             + (1-beta**2)*sp.diff(u, x, x)
             - sp.diff(beta, x)*sp.diff(u, t)
             - (sp.diff(beta, t) + 2*beta*sp.diff(beta, x))*sp.diff(u, x))
    tests.check("eq:conformal-Ricci", "Conformal Ricci law from direct connection derivatives",
                ricci - (Q-box_u)*seed)
    # With chi=exp(2u), g_s=-2 Ric reduces to chi_s=Box(log chi)-2Q.
    scalar_curvature = sp.trace(inverse*ricci)
    # Expand the residual before simplifying: this also avoids SymPy's
    # exponential/trigonometric collector on multivariate Derivative objects.
    tests.check("eq:conformal-Ricci", "Scalar contraction of the conformal Ricci law",
                sp.expand(scalar_curvature - sp.exp(-2*u)*(2*Q-2*box_u)))


def characteristic_minkowski_chart_check(tests: Checks) -> None:
    """Check exact pullback and Jacobians for arbitrary smooth initial b(xi)."""
    t, xi, zeta, xi0, rapidity0 = sp.symbols("t xi zeta xi0 rapidity0", real=True)
    b = sp.Function("b")
    rapidity = b(xi) + rapidity0
    J = 1 + t*sp.diff(b(xi), xi)
    T = (t*sp.cosh(rapidity)
         + sp.Integral(sp.sinh(b(zeta)+rapidity0), (zeta, xi0, xi)))
    X = (t*sp.sinh(rapidity)
         + sp.Integral(sp.cosh(b(zeta)+rapidity0), (zeta, xi0, xi)))
    jacobian = sp.Matrix([T, X]).jacobian([t, xi])
    pullback = jacobian.T * sp.diag(-1, 1) * jacobian
    tests.check("eq:synchronous-main", "Minkowski pullback to characteristic coordinates",
                pullback - sp.diag(-1, J**2))
    tests.check("eq:characteristic-Jacobian", "Jacobian of inertial coordinates in (t,xi)",
                jacobian.det() - J)
    characteristic_x = xi + t*b(xi)
    tests.check("eq:characteristic-Jacobian", "Spatial derivative of the characteristic map",
                sp.diff(characteristic_x, xi) - J)
    tests.check("eq:characteristic-odes", "Characteristic velocity",
                sp.diff(characteristic_x, t) - b(xi))
    # Compose with d(t,xi)/d(t,x) only where J is nonzero.
    inverse_characteristic_jacobian = sp.Matrix([[1, 0], [-b(xi)/J, 1/J]])
    tests.check("eq:chart-unit-det", "Jacobian of the inertial chart in (t,x)",
                (jacobian*inverse_characteristic_jacobian).det()-1)


def main() -> None:
    tests = Checks("S", "symbolic_verification.py")
    for seed in [7, 29, 113]:
        generic_two_jet_check(tests, seed)
    scalar_and_example_checks(tests)
    general_conformal_ricci_check(tests)
    characteristic_minkowski_chart_check(tests)
    tests.save()


if __name__ == "__main__":
    main()
