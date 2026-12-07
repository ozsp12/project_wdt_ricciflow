"""Exact algebraic control for a toroidal perturbation of Zhao's radial state.

Reference: Q. Zhao, arXiv:2611.34061v1, Theorem 1.1.
This program checks spatial differential identities and linearised generators.
It is not a stability proof, numerical time evolution, Lorentzian existence
argument, or identification of physical time t with Ricci-flow parameter lambda.

The positive symbol nu is Burgers viscosity. It is deliberately distinct from
the manuscript's rest-density symbol mu. The field is written as u=w+eps*q;
eps carries the small amplitude and q=f(t,r)*(a cross e_r).
Internal code aliases: f is the manuscript amplitude psi, W is V_B, and
a is the constant vector c (not the relativistic coordinate acceleration).

Cartesian derivatives are evaluated with the exact radial chain rule
    d_i = partial_(x_i) + (x_i/r)*partial_r,
then reduced modulo x*x+y*y+z*z-r*r. This treats r=|x| on r>r0>0
without hiding the componentwise vector Laplacian in a spherical formula.
All arithmetic is exact; no numerical samples enter the identities below.
"""

from __future__ import annotations

import sympy as sp


t, r, b, nu, eps = sp.symbols("t r b nu eps", real=True)
x, y, z = sp.symbols("x y z", real=True)
ax, ay, az = sp.symbols("a_x a_y a_z", real=True)
xyz = (x, y, z)
position = sp.Matrix(xyz)
a = sp.Matrix([ax, ay, az])
er = position / r
identity = sp.eye(3)
radial_relation = x*x + y*y + z*z - r*r
f = sp.Function("f")(t, r)
W = b + 2*nu/r
A = a.cross(er)
w = W*er
q = f*A


def derivative(expression: sp.Expr, coordinate: sp.Symbol) -> sp.Expr:
    """Exact Cartesian derivative of an expression depending on r=|x|."""
    return sp.diff(expression, coordinate) + coordinate/r*sp.diff(expression, r)


def reduce_radial(expression: sp.Expr) -> sp.Expr:
    """Impose r^2=x^2+y^2+z^2 after taking Cartesian derivatives."""
    numerator, denominator = sp.fraction(sp.together(expression))
    remainder = sp.rem(numerator, radial_relation, x)
    return sp.simplify(sp.cancel(remainder / denominator))


def reduce_matrix(matrix: sp.Matrix) -> sp.Matrix:
    return matrix.applyfunc(reduce_radial)


def gradient(vector: sp.Matrix) -> sp.Matrix:
    return sp.Matrix(3, 3, lambda i, j: derivative(vector[i], xyz[j]))


def scalar_gradient(scalar: sp.Expr) -> sp.Matrix:
    return sp.Matrix([derivative(scalar, c) for c in xyz])


def divergence(vector: sp.Matrix) -> sp.Expr:
    return sum(derivative(vector[i], xyz[i]) for i in range(3))


def curl(vector: sp.Matrix) -> sp.Matrix:
    return sp.Matrix([
        derivative(vector[2], y) - derivative(vector[1], z),
        derivative(vector[0], z) - derivative(vector[2], x),
        derivative(vector[1], x) - derivative(vector[0], y),
    ])


def laplacian(vector: sp.Matrix) -> sp.Matrix:
    return sp.Matrix([
        sum(derivative(derivative(component, c), c) for c in xyz)
        for component in vector
    ])


def advection(flow: sp.Matrix, field: sp.Matrix) -> sp.Matrix:
    return gradient(field) * flow


def check_zero(expression: sp.Expr | sp.Matrix, name: str) -> None:
    if isinstance(expression, sp.MatrixBase):
        residual = reduce_matrix(expression)
        assert residual == sp.zeros(*residual.shape), (name, residual)
    else:
        residual = reduce_radial(expression)
        assert residual == 0, (name, residual)
    print(f"PASS: {name}")


def main() -> None:
    print("Exact flat-space toroidal benchmark; r>r0>0, b>0, nu>0.")
    print("nu denotes viscosity; t is physical PDE time; lambda is a separate flow parameter.")

    check_zero(er.dot(er)-1, "unit radial direction")
    check_zero(q.dot(er), "tangential perturbation")
    check_zero(divergence(q), "Cartesian divergence vanishes")

    dot_a_er = a.dot(er)
    expected_curl = (sp.diff(f, r)+f/r)*a + (f/r-sp.diff(f, r))*dot_a_er*er
    check_zero(curl(q)-expected_curl, "curl of a general radial-amplitude toroidal field")

    # An explicit point shows that nonzero curl is admitted, not assumed away.
    curl_example = reduce_matrix(expected_curl).subs({x:r, y:0, z:0, ax:0, ay:0, az:1})
    check_zero(curl_example-sp.Matrix([0,0,sp.diff(f,r)+f/r]),
               "nonzero-curl example on a radial ray")

    w_adv_q = advection(w, q)
    q_adv_w = advection(q, w)
    lap_q = laplacian(q)
    check_zero(w_adv_q-W*sp.diff(f,r)*A, "background transport: (w dot grad)q=W f_r A")
    check_zero(q_adv_w-(W/r)*q, "tangential stretching: (q dot grad)w=(W/r)q")
    lap_amplitude = sp.diff(f,r,2)+2*sp.diff(f,r)/r-2*f/r**2
    check_zero(lap_q-lap_amplitude*A,
               "componentwise vector Laplacian, including angular -2 f/r^2")

    check_zero(advection(w,w)-nu*laplacian(w),
               "radial background is an exact steady viscous Burgers solution")

    nonlinear = f**2/r * (dot_a_er*a-a.dot(a)*er)
    check_zero(advection(q,q)-nonlinear,
               "quadratic perturbation term generates radial/poloidal components")

    expected_generator = (
        nu*sp.diff(f,r,2)-b*sp.diff(f,r)-(b/r+4*nu/r**2)*f
    )
    linear_generator = nu*lap_q-w_adv_q-q_adv_w
    check_zero(linear_generator-expected_generator*A,
               "simplified tangential amplitude generator")

    # Compute and compare all coefficients of the full vector Burgers residual.
    u = w+eps*q
    full_residual = u.diff(t)+advection(u,u)-nu*laplacian(u)
    expected_residual = eps*(sp.diff(f,t)-expected_generator)*A+eps**2*nonlinear
    check_zero(full_residual-expected_residual,
               "exact epsilon expansion of the full nonlinear Burgers equation")

    # The negative control is positive for b,nu,r>0 with f=1 and a=e_z.
    # Thus dropping (q dot grad)w cannot accidentally pass the comparison.
    omitted_stretching = nu*lap_q-w_adv_q
    omission_error = reduce_matrix(omitted_stretching-linear_generator)
    test_error = omission_error.subs({x:r,y:0,z:0,ax:0,ay:0,az:1,f:1})
    expected_error = sp.Matrix([0,b/r+2*nu/r**2,0])
    check_zero(test_error-expected_error, "negative-control residual when stretching is omitted")
    assert expected_error[1] != 0
    print("PASS: omitting stretching fails: nonzero test residual b/r+2 nu/r^2")

    # Initial negative-shift projection of unmodified Lorentzian Ricci flow.
    def rf_shift(field: sp.Matrix) -> sp.Matrix:
        return laplacian(field)-scalar_gradient(divergence(field))

    check_zero(rf_shift(w), "radial seed has zero initial Ricci-flow shift rate")
    check_zero(rf_shift(w+eps*q)-eps*lap_q,
               "Ricci-flow shift linearisation is only the divergence-free Laplacian")
    mismatch = reduce_matrix(linear_generator-nu*lap_q)
    check_zero(mismatch+W*(sp.diff(f,r)+f/r)*A,
               "Burgers minus scaled shift-flow generator retains transport and stretching")

    # Radial specialisation of the full unit-lapse, flat-slice Ricci formulas.
    # This checks the radial reduction, not a second independent derivation
    # of the general Ricci formula from Christoffel symbols.
    L = reduce_matrix(gradient(w))
    S = (L+L.T)/2
    rotation = reduce_matrix((L-L.T)/2)
    theta = reduce_radial(sp.trace(S))
    check_zero(rotation, "radial seed has zero antisymmetric spatial gradient")
    DS = sp.Matrix(3,3,lambda i,j: sum(w[k]*derivative(S[i,j],xyz[k]) for k in range(3)))
    Dtheta = sum(w[k]*derivative(theta,xyz[k]) for k in range(3))
    Rnn = reduce_radial(-Dtheta-sp.trace(S*S))
    Rni = reduce_matrix((laplacian(w)-scalar_gradient(theta))/2)
    Rij = reduce_matrix(DS+theta*S+S*rotation-rotation*S)
    Rrad = 4*nu**2/r**4
    Rtan = b**2/r**2-4*nu**2/r**4
    expected_Rij = Rrad*(er*er.T)+Rtan*(identity-er*er.T)
    check_zero(Rnn+4*nu**2/r**4, "normal Ricci projection of the Burgers steady seed")
    check_zero(Rni, "mixed Ricci projection of the radial seed")
    check_zero(Rij-expected_Rij, "radial and tangential spatial Ricci projections")
    check_zero(-Rnn+sp.trace(Rij)-2*b**2/r**2, "scalar curvature R=2 b^2/r^2")

    print("Amplitude PDE: f_t = nu f_rr - b f_r - (b/r+4 nu/r^2) f.")
    print("Initial RF amplitude: f_lambda = f_rr + 2 f_r/r - 2 f/r^2.")
    print("Radial seed Ricci: Rnn=-4 nu^2/r^4, Rrr=4 nu^2/r^4,")
    print("Rtheta=Rphi=b^2/r^2-4 nu^2/r^4; R=2 b^2/r^2.")
    print("All exact benchmark checks passed.")
    print("Scope: algebraic and linearisation controls only; no stability or Ricci-flow existence proof.")


if __name__ == "__main__":
    main()
