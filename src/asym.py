import numpy as np
from slab_flow import f, solve, curvature
from scipy.integrate import cumulative_trapezoid
vs = 0.5
X = np.linspace(-300, 300, 3000001)
gam = vs*(f(np.abs(X)) - 1); N2 = 1 - gam**2
r = cumulative_trapezoid(1/N2, X, initial=0); r -= np.interp(0, X, r)
rho = np.linspace(-380, 380, 38001); h = rho[1]-rho[0]
W0 = np.interp(rho, r, N2)
lam = np.array([0, 10, 100, 1000, 3000])
s = solve(W0, h, lam)
Ninf = 1 - vs**2
M = np.sum(W0 - Ninf)*h
for k in range(1, len(lam)):
    R = curvature(s.y[:, k], h)
    pred = M/(4*np.sqrt(np.pi*Ninf))*lam[k]**-1.5  # Eq. (decay)
    print(lam[k], 'R(0)=%.4e  max|R|=%.4e  pred=%.4e ratio=%.3f' % (R[len(R)//2], np.abs(R[5:-5]).max(), pred, R[len(R)//2]/pred))
