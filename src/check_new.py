import sympy as sp
from geom import ricci, scalar
t, X, lam = sp.symbols('t X lambda', real=True)
gam = sp.Function('gamma')(X)
N2 = 1 - gam**2
# rigid slab in comoving chart: -dt^2 + (dX - gam dt)^2
g2 = sp.Matrix([[gam**2 - 1, -gam], [-gam, 1]])
Ric, R4, gi = ricci(g2, [t, X])
Rs = sp.simplify(scalar(Ric, gi))
Q = sp.diff(gam*sp.diff(gam, X), X)
print('R = 2Q :', sp.simplify(Rs - 2*Q) == 0)
# conformal flatness: (1/N2) g2 is flat
Ric_h, _, gih = ricci((g2/N2).applyfunc(sp.simplify), [t, X])
print('(1/N^2) g2 Ricci-flat :', sp.simplify(scalar(Ric_h, gih)) == 0)
# R in terms of tortoise rho: d/drho = N2 d/dX
drho = lambda F: N2*sp.diff(F, X)
print('R = -N^-2 (log N^2)_rhorho :', sp.simplify(Rs + drho(drho(sp.log(N2)))/N2) == 0)
# flow of W(lam, X) * (1/N2) g2 : Ric = -(1/2) box_hat log W * ghat ; check generic stationary W
W = sp.Function('W')(X)
RicW, _, giW = ricci((W*g2/N2).applyfunc(sp.simplify), [t, X])
RW = sp.simplify(scalar(RicW, giW))
print('R[W ghat] = -(log W)_rhorho / W :', sp.simplify(RW + drho(drho(sp.log(W)))/W) == 0)
# 2D: Ric = (R/2) g, so dg/dlam = -R g  ->  W_lam = -R W = (log W)_rhorho
print('2D Ric = R g/2 :', sp.simplify(RicW - RW*(W*g2/N2)/2) == sp.zeros(2, 2))
# surface gravity of xi = d_t at a zero of N2
xi_low = (g2*sp.Matrix([1, 0]))  # xi_a
G_, _ = None, None
from geom import christoffel
Gm, gi2 = christoffel(g2, [t, X])
# nabla_a xi_b = d_a xi_b - Gamma^c_ab xi_c
cov = sp.Matrix(2, 2, lambda a, b: sp.diff(xi_low[b], [t, X][a]) - sum(Gm[c][a][b]*xi_low[c] for c in range(2)))
k2 = -sp.Rational(1, 2)*sum(gi2[a, c]*gi2[b, d]*cov[a, b]*cov[c, d] for a in range(2) for b in range(2) for c in range(2) for d in range(2))
k2 = sp.simplify(k2)
print('kappa^2 =', sp.factor(k2), ' -> at gamma^2=1 equals gamma\'^2 :',
      sp.simplify(k2.subs(gam**2, 1) - sp.diff(gam, X)**2) == 0 or sp.simplify((k2 - sp.diff(gam, X)**2*gam**2)) )

# consistency with manuscript Eq. (78): for chi(X) stationary, box_* log chi - 2 Q_* = d_X[ N2 d_X log(chi N2) ]
chi = sp.Function('chi')(X)
gi_s = g2.inv()
sq = sp.sqrt(-g2.det())
box = lambda psi: sp.simplify(sum(sp.diff(sq*gi_s[i, j]*sp.diff(psi, [t, X][j]), [t, X][i]) for i in range(2) for j in range(2))/sq)
lhs = box(sp.log(chi)) - 2*Q
rhs = sp.diff(N2*sp.diff(sp.log(chi*N2), X), X)
print('Eq78 stationary = divergence form :', sp.simplify(lhs - rhs) == 0)
# flatness condition: N2 (log chi)' + (N2)' = C ; endpoint chi = c/N2 gives zero
print('chi=c/N2 flat :', sp.simplify(rhs.subs(chi, sp.Symbol('c')/N2).doit()) == 0)
# initial lapse rate d_lambda alpha = -Q (planar), alpha = sqrt(chi)
print('d_lam alpha|0 = -Q :', sp.simplify((rhs.subs(chi, 1).doit())/2 + Q) == 0)
