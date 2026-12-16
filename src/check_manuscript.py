"""Direct symbolic checks using coordinate curvature and adapted frames."""
import sympy as sp

from geom import ricci, scalar
from symbolic_records import Checks


def main():
    tests = Checks("M", "check_manuscript.py")
    check = tests.check
    t, x, y, z = sp.symbols("t x y z", real=True)
    X = [t, x, y, z]

    # General three-component shift
    b = [sp.Function(f'b{i}')(t, x, y, z) for i in range(3)]
    sp_ = [x, y, z]
    g = sp.zeros(4, 4)
    g[0, 0] = -1 + sum(bi**2 for bi in b)
    for i in range(3):
        g[0, i + 1] = g[i + 1, 0] = -b[i]
        g[i + 1, i + 1] = 1
    Ric, _, gi = ricci(g, X)
    E = sp.zeros(4, 4)
    E[0, 0] = 1
    for i in range(3):
        E[i + 1, 0] = b[i]
        E[i + 1, i + 1] = 1
    RF = (E.T * Ric * E).applyfunc(sp.expand)

    L = sp.Matrix(3, 3, lambda i, j: sp.diff(b[i], sp_[j]))
    S = (L + L.T) / 2
    W = (L - L.T) / 2
    th = S.trace()
    D = lambda f: sp.diff(f, t) + sum(b[k] * sp.diff(f, sp_[k]) for k in range(3))
    lap = lambda f: sum(sp.diff(f, v, 2) for v in sp_)
    check('eq:vector-ricci', 'General shift, normal Ricci component R_nn', RF[0, 0] - (-D(th) - (S * S).trace()))
    for i in range(3):
        check('eq:vector-ricci', f'General shift, mixed Ricci component R_n{sp_[i]}', RF[0, i + 1] - (lap(b[i]) - sp.diff(th, sp_[i])) / 2)
    DS = S.applyfunc(D)
    C = S * W - W * S
    for i in range(3):
        for j in range(i, 3):
            check('eq:vector-ricci', f'General shift, spatial Ricci component R_{sp_[i]}{sp_[j]}', RF[i + 1, j + 1] - (DS[i, j] + th * S[i, j] + C[i, j]))
    Rs = scalar(Ric, gi)
    check('eq:vector-ricci-traces', 'Scalar curvature for the general shift', Rs - (2 * D(th) + th**2 + (S * S).trace()))

    # Longitudinal shift
    B = sp.Function('B')(t, x, y, z)
    g1 = sp.Matrix([[B**2 - 1, -B, 0, 0], [-B, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    Ric1, _, gi1 = ricci(g1, X)
    E1 = sp.Matrix([[1, 0, 0, 0], [B, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    R1 = (E1.T * Ric1 * E1).applyfunc(sp.expand)
    d = lambda f, *v: sp.diff(f, *v)
    Q = d(d(B, t) + B * d(B, x), x)
    q = d(B, y)**2 + d(B, z)**2
    Dl = lambda f: d(f, t) + B * d(f, x)
    Cy = Dl(d(B, y)) / 2 + d(B, x) * d(B, y)
    Cz = Dl(d(B, z)) / 2 + d(B, x) * d(B, z)
    lp = d(B, y, 2) + d(B, z, 2)
    expected = sp.Matrix([[-Q - q/2, lp/2, -d(B, x, y)/2, -d(B, x, z)/2],
                     [lp/2, Q - q/2, Cy, Cz],
                     [-d(B, x, y)/2, Cy, d(B, y)**2/2, d(B, y)*d(B, z)/2],
                     [-d(B, x, z)/2, Cz, d(B, y)*d(B, z)/2, d(B, z)**2/2]])
    check('eq:scalar-Ricci', 'Full adapted-frame Ricci matrix for one shift', R1 - expected)
    R1s = scalar(Ric1, gi1)
    check('eq:scalar-R', 'Scalar curvature for a single shift', R1s - (2*Q + q/2))
    eta = sp.diag(-1, 1, 1, 1)
    G1 = R1 - R1s * eta / 2
    check('eq:full-Einstein-app', 'Normal Einstein component G_nn', G1[0, 0] + q/4)
    check('eq:full-Einstein-app', 'Spatial Einstein component G_xx', G1[1, 1] + 3*q/4)
    check('eq:full-Einstein-app', 'Spatial Einstein component G_yy', G1[2, 2] - (-Q + (d(B, y)**2 - d(B, z)**2)/4))
    check('eq:full-Einstein-app', 'Spatial Einstein component G_zz', G1[3, 3] - (-Q - (d(B, y)**2 - d(B, z)**2)/4))
    check('eq:full-Einstein-app', 'Spatial Einstein component G_yz', G1[2, 3] - d(B, y)*d(B, z)/2)

    # Planar invariants
    P = sp.Function('P')(t, x)
    gp = g1.subs(B, P).doit()
    Ricp, Rmp, gip = ricci(gp, X)
    Rp = scalar(Ricp, gip)
    Qp = d(d(P, t) + P*d(P, x), x)
    check('eq:planar-invariants-app', 'Planar scalar curvature', Rp - 2*Qp)
    RicUp = gip * Ricp * gip
    check('eq:planar-invariants-app', 'Planar squared Ricci norm', sum(Ricp[a, b_]*RicUp[a, b_] for a in range(4) for b_ in range(4)) - 2*Qp**2)
    # Kretschmann
    def kretsch(Rm, g, gi):
        n = 4
        # lower first index
        Rl = {}
        for a in range(n):
            for s in range(n):
                for m in range(n):
                    for k in range(n):
                        Rl[(a, s, m, k)] = sum(g[a, r]*Rm[(r, s, m, k)] for r in range(n))
        Ru = {}
        for a in range(n):
            for s in range(n):
                for m in range(n):
                    for k in range(n):
                        Ru[(a, s, m, k)] = sum(gi[s, s2]*gi[m, m2]*gi[k, k2]*Rm[(a, s2, m2, k2)]
                                               for s2 in range(n) for m2 in range(n) for k2 in range(n)
                                               if gi[s, s2] != 0 and gi[m, m2] != 0 and gi[k, k2] != 0)
        return sp.simplify(sum(Rl[key]*Ru[key] for key in Rl))
    check('eq:planar-invariants-app', 'Planar Kretschmann scalar', kretsch(Rmp, gp, gip) - 4*Qp**2)

    # Conformal family
    gamma = sp.symbols('gamma', real=True, nonzero=True)
    lam = sp.symbols('lambda', real=True)
    bs = sp.Function('bs')(t, x)
    u = sp.Function('u')(t, x)
    g2 = sp.Matrix([[bs**2 - 1, -bs], [-bs, 1]])
    Ric2, _, _ = ricci(sp.exp(2*u)*g2, [t, x])
    gi2s = g2.inv()
    box = lambda psi: sp.expand(sum(sp.diff(sp.sqrt(-g2.det())*gi2s[i, j]*sp.diff(psi, [t, x][j]), [t, x][i])
                         for i in range(2) for j in range(2)) / sp.sqrt(-g2.det()))
    Qs = d(d(bs, t) + bs*d(bs, x), x)
    check('eq:conformal-Ricci', 'Conformal Ricci tensor from an arbitrary shift seed', Ric2 - (Qs - box(u))*g2)
    psi = sp.Function('psi')(t, x)
    check('eq:explicit-box', 'Longitudinal scalar wave operator', box(psi) - (-d(psi, t, 2) - 2*bs*d(psi, t, x) + (1 - bs**2)*d(psi, x, 2)
                                - d(bs, x)*d(psi, t) - (d(bs, t) + 2*bs*d(bs, x))*d(psi, x)))
    chi = 1 - 2*gamma**2*lam
    affine = sp.Matrix([[chi*((gamma*x)**2 - 1), -chi*gamma*x, 0, 0], [-chi*gamma*x, chi, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    Ric_affine, _, gi_affine = ricci(affine, X)
    check('eq:exact-shrinking', 'Ricci flow of the affine seed', sp.diff(affine, lam) + 2*Ric_affine)
    check('eq:exact-shrinking-R', 'Scalar curvature for the affine seed', scalar(Ric_affine, gi_affine) - 2*gamma**2/chi)

    tests.save()


if __name__ == "__main__":
    main()
