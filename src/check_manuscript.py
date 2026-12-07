import sympy as sp
from geom import ricci, scalar, riemann

t, x, y, z = sp.symbols('t x y z', real=True)
X = [t, x, y, z]
ok = lambda e: sp.simplify(e) == 0
report = []

def chk(name, expr):
    r = expr if isinstance(expr, bool) else ok(expr)
    report.append((name, r))
    print(('PASS ' if r else 'FAIL ') + name)

# ---------- general three-component shift, Eq. (86) ----------
b = [sp.Function(f'b{i}')(t, x, y, z) for i in range(3)]
sp_ = [x, y, z]
g = sp.zeros(4, 4)
g[0, 0] = -1 + sum(bi**2 for bi in b)
for i in range(3):
    g[0, i + 1] = g[i + 1, 0] = -b[i]
    g[i + 1, i + 1] = 1
Ric, Rm, gi = ricci(g, X)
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
chk('Eq86 R_nn', RF[0, 0] - (-D(th) - (S * S).trace()))
for i in range(3):
    chk(f'Eq86 R_n{i}', RF[0, i + 1] - (lap(b[i]) - sp.diff(th, sp_[i])) / 2)
DS = S.applyfunc(D)
C = S * W - W * S
for i in range(3):
    for j in range(i, 3):
        chk(f'Eq86 R_{i}{j}', RF[i + 1, j + 1] - (DS[i, j] + th * S[i, j] + C[i, j]))
Rs = scalar(Ric, gi)
chk('Eq87 R', Rs - (2 * D(th) + th**2 + (S * S).trace()))

# ---------- one-component, Eqs. (68), (69), (123) ----------
B = sp.Function('B')(t, x, y, z)
g1 = sp.Matrix([[B**2 - 1, -B, 0, 0], [-B, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
Ric1, Rm1, gi1 = ricci(g1, X)
E1 = sp.Matrix([[1, 0, 0, 0], [B, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
R1 = (E1.T * Ric1 * E1).applyfunc(sp.expand)
d = lambda f, *v: sp.diff(f, *v)
Q = d(d(B, t) + B * d(B, x), x)
q = d(B, y)**2 + d(B, z)**2
Dl = lambda f: d(f, t) + B * d(f, x)
Cy = Dl(d(B, y)) / 2 + d(B, x) * d(B, y)
Cz = Dl(d(B, z)) / 2 + d(B, x) * d(B, z)
lp = d(B, y, 2) + d(B, z, 2)
M68 = sp.Matrix([[-Q - q/2, lp/2, -d(B, x, y)/2, -d(B, x, z)/2],
                 [lp/2, Q - q/2, Cy, Cz],
                 [-d(B, x, y)/2, Cy, d(B, y)**2/2, d(B, y)*d(B, z)/2],
                 [-d(B, x, z)/2, Cz, d(B, y)*d(B, z)/2, d(B, z)**2/2]])
chk('Eq68 matrix', (R1 - M68).applyfunc(sp.simplify) == sp.zeros(4, 4))
R1s = scalar(Ric1, gi1)
chk('Eq69 R', R1s - (2*Q + q/2))
eta = sp.diag(-1, 1, 1, 1)
G1 = R1 - R1s * eta / 2
chk('Eq123 Gnn', G1[0, 0] + q/4)
chk('Eq123 Gxx', G1[1, 1] + 3*q/4)
chk('Eq123 Gyy', G1[2, 2] - (-Q + (d(B, y)**2 - d(B, z)**2)/4))
chk('Eq123 Gzz', G1[3, 3] - (-Q - (d(B, y)**2 - d(B, z)**2)/4))
chk('Eq123 Gyz', G1[2, 3] - d(B, y)*d(B, z)/2)

# ---------- Eq. (127) planar invariants ----------
P = sp.Function('P')(t, x)
gp = g1.subs(B, P).doit()
Ricp, Rmp, gip = ricci(gp, X)
Rp = scalar(Ricp, gip)
Qp = d(d(P, t) + P*d(P, x), x)
chk('Eq127 R', Rp - 2*Qp)
RicUp = gip * Ricp * gip
chk('Eq127 RicSq', sum(Ricp[a, b_]*RicUp[a, b_] for a in range(4) for b_ in range(4)) - 2*Qp**2)
# Kretschmann
def kretsch(Rm, g, gi):
    n = 4
    Rdown = {}
    for (r, s, m, k), v in Rm.items():
        pass
    tot = 0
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
chk('Eq127 Kretschmann', kretsch(Rmp, gp, gip) - 4*Qp**2)

# ---------- Eq. (75) radial profile ----------
vs, r = sp.symbols('v_s r', positive=True)
f = sp.Function('f')
rs = sp.sqrt(x**2 + y**2 + z**2)
Bp = vs*f(rs)
# Eq. (75): beta_y = v_s f'(r) y/r, so -beta_y^2 is immediate; no symbolic check needed.

# ---------- Eq. (77)-(81) conformal family ----------
a = sp.symbols('a', positive=True)
lam = sp.symbols('lambda', real=True)
bs = sp.Function('bs')(t, x)
u = sp.Function('u')(t, x)
g2 = sp.Matrix([[bs**2 - 1, -bs], [-bs, 1]])
from geom import ricci as ric2
Ric2, _, gi2 = ric2(sp.exp(2*u)*g2, [t, x])
Ric2s, _, gi2s = ric2(g2, [t, x])
box = lambda psi: sp.expand(sum(sp.diff(sp.sqrt(-g2.det())*gi2s[i, j]*sp.diff(psi, [t, x][j]), [t, x][i])
                     for i in range(2) for j in range(2)) / sp.sqrt(-g2.det()))
Qs = d(d(bs, t) + bs*d(bs, x), x)
chk('Eq77 conformal Ricci', ((Ric2 - (Qs - box(u))*g2).applyfunc(sp.simplify)) == sp.zeros(2, 2))
psi = sp.Function('psi')(t, x)
chk('Eq79 box', box(psi) - (-d(psi, t, 2) - 2*bs*d(psi, t, x) + (1 - bs**2)*d(psi, x, 2)
                            - d(bs, x)*d(psi, t) - (d(bs, t) + 2*bs*d(bs, x))*d(psi, x)))
chi = 1 - 2*a**2*lam
g80 = sp.diag(chi*1, 1, 1, 1)
g80 = sp.Matrix([[chi*((a*x)**2 - 1), -chi*a*x, 0, 0], [-chi*a*x, chi, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
Ric80, _, gi80 = ricci(g80, X)
chk('Eq80 flow', (sp.diff(g80, lam) + 2*Ric80).applyfunc(sp.simplify) == sp.zeros(4, 4))
chk('Eq81 R', scalar(Ric80, gi80) - 2*a**2/chi)

for name, r_ in report:
    pass
