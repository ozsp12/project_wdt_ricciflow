"""Local stationary-wall identities and the differential algebra of Section 6.

Calculations with the logarithm are on the positive interior. For the horizon
traces we substitute the signed slopes only after cancelling the interior
quotient, so no logarithm is evaluated at zero. These checks concern algebra.
The analytic estimates and the existence and uniqueness arguments are separate.
"""
from itertools import product
import sympy as sp

from geom import christoffel, ricci, scalar
from symbolic_records import Checks


def stationary_geometry(tests):
    check = tests.check
    t, x = sp.symbols("t X_c", real=True)
    coords = [t, x]
    beta = sp.Function("beta_c")(x)
    n0 = 1 - beta**2
    seed = sp.Matrix([[-n0, -beta], [-beta, 1]])
    ric, _, inverse = ricci(seed, coords)
    curvature = scalar(ric, inverse)
    q = sp.diff(beta * sp.diff(beta, x), x)

    def dxstar(expr):
        return n0 * sp.diff(expr, x)

    check("eq:Rslab", "Stationary seed scalar curvature R = 2Q", curvature - 2*q)
    flat = (seed/n0).applyfunc(sp.simplify)
    flat_ric, _, _ = ricci(flat, coords)
    check("eq:tortoise", "Vanishing Ricci tensor of the rescaled seed", flat_ric)
    check("eq:Rslab", "Initial curvature in the tortoise coordinate",
          curvature + dxstar(dxstar(sp.log(n0)))/n0)

    norm = sp.Function("N")(x)
    metric = norm * flat
    evolving_ric, _, evolving_inverse = ricci(metric, coords)
    evolving_curvature = sp.simplify(scalar(evolving_ric, evolving_inverse))
    check("eq:norm-curvature", "Evolving scalar curvature of Theorem 6.1",
          evolving_curvature + dxstar(dxstar(sp.log(norm)))/norm)
    check("eq:conformal-product-flow", "Conformal closure of the longitudinal flow",
          evolving_ric - evolving_curvature*metric/2)

    # The normalisation of the Killing field is kept fixed.
    connection, _ = christoffel(seed, coords)
    dual = seed[:, 0]
    derivative = sp.Matrix(2, 2, lambda i, j: sp.diff(dual[j], coords[i])
                           - sum(connection[k][i][j]*dual[k] for k in range(2)))
    gravity_squared = -sp.Rational(1, 2)*sum(
        inverse[i, k]*inverse[j, l]*derivative[i, j]*derivative[k, l]
        for i, j, k, l in product(range(2), repeat=4))
    check("eq:surface-gravity", "Killing derivative contraction",
          gravity_squared - beta**2*sp.diff(beta, x)**2)
    check("eq:kappa", "Squared gravity at a simple zero of the norm",
          sp.factor(gravity_squared).subs(beta**2, 1) - sp.diff(beta, x)**2)

    chi = sp.Function("chi")(x)
    density = sp.sqrt(-seed.det())
    box = sum(sp.diff(density*inverse[i, j]*sp.diff(sp.log(chi), coords[j]), coords[i])
              for i, j in product(range(2), repeat=2)) / density
    flux = n0 * sp.diff(sp.log(chi*n0), x)
    rhs = sp.diff(flux, x)
    check("eq:chiXc", "Comoving divergence form from the conformal wave operator",
          box - 2*q - rhs)
    constant = sp.Symbol("N_infinity", positive=True)
    check("eq:flat-endpoint", "Flat constant-norm endpoint",
          evolving_curvature.subs(norm, constant).doit())
    check("eq:flat-flux", "Flat endpoint solves the stationary multiplier equation",
          rhs.subs(chi, constant/n0).doit())
    check("eq:scalar-other-rates", "Initial planar lapse rate equals minus Q",
          rhs.subs(chi, 1).doit()/2 + q)
    check("eq:horizon-curvature-density", "Scalar curvature density as a flux derivative",
          chi * evolving_curvature.subs(norm, chi*n0).doit() + rhs)


def parabolic_rescaling(tests):
    check = tests.check
    x, lam, p, q = sp.symbols("X_star lambda p q", real=True)
    ell, ninf = sp.symbols("ell N_infinity", positive=True)
    N = sp.Function("N")
    norm = N(lam, x)
    scaled = N(ell**2*lam, ell*x)
    arguments = {p: ell**2*lam, q: ell*x}
    check("eq:parabolic-rescaling", "Scale factor for the flow derivative",
          sp.diff(scaled, lam) - ell**2*sp.diff(N(p, q), p).subs(arguments))
    check("eq:parabolic-rescaling", "Scale factor for the logarithmic second derivative",
          sp.diff(sp.log(scaled), x, 2)
          - ell**2*sp.diff(sp.log(N(p, q)), q, 2).subs(arguments))
    w = sp.log(norm/ninf)
    check("eq:rescaled-log", "Equation for the logarithmic deviation",
          norm*(sp.diff(w, lam) - sp.diff(w, x, 2)/norm)
          - (sp.diff(norm, lam) - sp.diff(sp.log(norm), x, 2)))
    check("eq:rescaled-derivatives", "First derivative of the rescaled norm",
          sp.diff(norm, x) - norm*sp.diff(w, x))
    check("eq:rescaled-derivatives", "Second derivative of the rescaled norm",
          sp.diff(norm, x, 2) - norm*(sp.diff(w, x, 2) + sp.diff(w, x)**2))
    check("eq:expanded-curvature", "Expanded curvature in the timelike sector",
          -sp.diff(sp.log(norm), x, 2)/norm
          + sp.diff(norm, x, 2)/norm**2 - sp.diff(norm, x)**2/norm**3)


def horizon_identities(tests):
    check = tests.check
    x, lam = sp.symbols("X_c lambda", real=True)
    km, kp, k = sp.symbols("kappa_minus kappa_plus kappa", positive=True)
    n0 = sp.Function("N0")(x)
    chi = sp.Function("chi")(lam, x)
    norm = chi*n0
    flux = n0*sp.diff(sp.log(norm), x)
    check("eq:stationary-chain", "Logarithmic flux in comoving coordinates",
          flux - (sp.diff(n0, x) + n0*sp.diff(sp.log(chi), x)))
    check("eq:horizon-invariance", "Signed radial derivative in the rescaled static chart",
          sp.diff(norm, x)/chi - flux)
    check("eq:horizon-measure", "Interior mass measure under the tortoise map",
          norm/n0 - chi)

    # At each simple zero, positivity and differentiability make chi'/chi finite.
    traces = []
    for end, slope in (("left", 2*km), ("right", -2*kp)):
        trace = sp.cancel(flux).subs(sp.diff(n0, x), slope).subs(n0, 0)
        traces.append(trace)
        check("eq:horizon-traces", f"Signed logarithmic flux at the {end} horizon",
              trace - slope)

    boundary = traces[1] - traces[0]
    check("eq:horizon-balance", "Interior mass derivative from the signed traces",
          boundary + 2*(km+kp))
    check("eq:horizon-curvature", "Integrated Gaussian curvature of Proposition 6.3",
          -boundary/2 - (km+kp))
    check("eq:euclidean-integral", "Scalar curvature integral for equal gravities",
          (2*sp.pi/k)*(-boundary).subs({km:k, kp:k}) - 8*sp.pi)


def main():
    tests = Checks("W", "check_new.py")
    stationary_geometry(tests)
    parabolic_rescaling(tests)
    horizon_identities(tests)
    tests.save(stationary=True)


if __name__ == "__main__":
    main()
