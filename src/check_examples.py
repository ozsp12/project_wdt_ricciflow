import sympy as sp
t, x, y, z = sp.symbols('t x y z', real=True)
sp_ = [x, y, z]
def parts(b):
    L = sp.Matrix(3, 3, lambda i, j: sp.diff(b[i], sp_[j]))
    S = (L + L.T)/2; W = (L - L.T)/2; th = S.trace()
    D = lambda f: sp.diff(f, t) + sum(b[k]*sp.diff(f, sp_[k]) for k in range(3))
    lap = lambda f: sum(sp.diff(f, v, 2) for v in sp_)
    Rnn = sp.simplify(-D(th) - (S*S).trace())
    Rni = sp.Matrix([sp.simplify((lap(b[i]) - sp.diff(th, sp_[i]))/2) for i in range(3)])
    Rij = (S.applyfunc(D) + th*S + S*W - W*S).applyfunc(sp.simplify)
    a = sp.Matrix([sp.simplify(D(b[i])) for i in range(3)])
    return Rnn, Rni, Rij, a, S, W, th
# (97)-(98)
Rnn, Rni, Rij, a, S, W, th = parts([x/t, y/t, z/t])
print('isotropic: Rnn', Rnn, 'Rni', list(Rni), 'Rij', Rij, 'a', list(a))
# Kasner
p1, p2, p3 = sp.Rational(-1, 3), sp.Rational(2, 3), sp.Rational(2, 3)
Rnn, Rni, Rij, a, *_ = parts([p1*x/t, p2*y/t, p3*z/t])
print('Kasner: Rnn', Rnn, 'Rni', list(Rni), 'Rij', Rij, 'a', list(a))
# Painleve-Gullstrand
M = sp.symbols('M', positive=True)
r = sp.sqrt(x**2 + y**2 + z**2)
V = -sp.sqrt(2*M/r)
Rnn, Rni, Rij, a, *_ = parts([V*x/r, V*y/r, V*z/r])
print('PG: Rnn', Rnn, 'Rni', list(Rni), 'Rij zero', Rij == sp.zeros(3, 3), 'a', [sp.simplify(ai + M*c/r**3) for ai, c in zip(a, sp_)])
# Zhao seed (112)
b_, nu = sp.symbols('b nu', positive=True)
VB = b_ + 2*nu/r
Rnn, Rni, Rij, a, *_ = parts([VB*x/r, VB*y/r, VB*z/r])
pt = {x: sp.Symbol('R', positive=True), y: 0, z: 0}
Rr = sp.Symbol('R', positive=True)
print('Zhao: Rnn', sp.simplify(Rnn.subs(pt)), 'Rrr', sp.simplify(Rij[0, 0].subs(pt)), 'Rthth', sp.simplify(Rij[1, 1].subs(pt)),
      'expected', -4*nu**2/Rr**4, b_**2/Rr**2 - 4*nu**2/Rr**4, 'Rni', [sp.simplify(c) for c in Rni])
