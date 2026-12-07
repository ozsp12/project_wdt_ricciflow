"""Stationary planar slab under Lorentzian Ricci flow.

Reduced equation (exact, within the class of metrics invariant under the
comoving Killing field d/dt):   W_lambda = (log W)_{rho rho},
W = -g(d_t, d_t) (squared redshift factor), rho = tortoise coordinate, d rho = dX / (1 - gamma^2).
"""
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.sparse import diags
import json, sys
from pathlib import Path

Rb, sigma = 1.0, 8.0


def f(r):
    return (np.tanh(sigma * (r + Rb)) - np.tanh(sigma * (r - Rb))) / (2 * np.tanh(sigma * Rb))


def fp(r):
    s = lambda u: 1 / np.cosh(u) ** 2
    return sigma * (s(sigma * (r + Rb)) - s(sigma * (r - Rb))) / (2 * np.tanh(sigma * Rb))


def rhs_factory(h, n, flux_left, flux_right):
    # unknown U = log W ; finite-volume form W_lambda = d_rho F, F = U_rho
    def rhs(lam, U):
        F = np.empty(n + 1)
        F[1:-1] = (U[1:] - U[:-1]) / h
        F[0], F[-1] = flux_left, flux_right
        return np.exp(-U) * (F[1:] - F[:-1]) / h
    return rhs


class Sol:
    pass


def solve(W0, h, lam_eval, flux_left=0.0, flux_right=0.0, events=None):
    n = len(W0)
    sparsity = diags([1.0, 1.0, 1.0], [-1, 0, 1], shape=(n, n))
    r = solve_ivp(rhs_factory(h, n, flux_left, flux_right), (0, lam_eval[-1]), np.log(W0), method='BDF',
                  t_eval=lam_eval, jac_sparsity=sparsity, rtol=1e-9, atol=1e-10, events=events)
    if r.status != 0:
        print('solver:', r.message)
    out = Sol(); out.t = r.t; out.y = np.exp(r.y)
    return out


def curvature(W, h):
    L = np.log(W)
    Lrr = np.zeros_like(L)
    Lrr[1:-1] = (L[2:] - 2 * L[1:-1] + L[:-2]) / h ** 2
    return -Lrr / W


def subluminal(vs=0.5):
    X = np.linspace(-40, 40, 800001)
    gam = vs * (f(np.abs(X)) - 1)
    N2 = 1 - gam ** 2
    rho_of_X = cumulative_trapezoid(1 / N2, X, initial=0)
    rho_of_X -= np.interp(0, X, rho_of_X)
    rho = np.linspace(-45, 45, 9001)
    h = rho[1] - rho[0]
    W0 = np.interp(rho, rho_of_X, N2)
    # analytic initial curvature R = 2Q, Q = d/dX(gamma gamma')
    gp = vs * fp(np.abs(X)) * np.sign(X)
    Qx = np.gradient(gam * gp, X)
    R0_exact = np.interp(rho, rho_of_X, 2 * Qx)
    lam = np.concatenate([[0], np.logspace(-4, 3, 120)])
    sol = solve(W0, h, lam)
    out = dict(vs=vs, rho=rho.tolist(), lam=sol.t.tolist(),
               W=[sol.y[:, k].tolist() for k in range(sol.y.shape[1])])
    R = np.array([curvature(sol.y[:, k], h) for k in range(sol.y.shape[1])])
    inner = slice(5, -5)
    mass = [np.sum(sol.y[:, k] - (1 - vs ** 2)) * h for k in range(sol.y.shape[1])]
    out['Rmax'] = np.max(np.abs(R[:, inner]), axis=1).tolist()
    out['mass'] = mass
    out['R0_check'] = float(np.max(np.abs(R[0, inner] - R0_exact[inner])) / np.max(np.abs(R0_exact)))
    out['Wmin'] = float(sol.y.min()); out['Wmax'] = float(sol.y.max())
    out['Wfinal_dev'] = float(np.max(np.abs(sol.y[:, -1] - (1 - vs ** 2))))
    out['R_profiles'] = [R[k].tolist() for k in range(R.shape[0])]
    return out


def superluminal(vs=2.0):
    # interior region between the two Killing horizons |gamma| = 1
    from scipy.optimize import brentq
    g = lambda X: vs * (f(abs(X)) - 1)
    Xp = brentq(lambda X: abs(g(X)) - 1, 0.1, 5)
    kap = vs * abs(fp(Xp))  # |gamma'| at the horizon
    eps = 1e-12
    X = np.linspace(-Xp + 1e-9, Xp - 1e-9, 2000001)
    gam = vs * (f(np.abs(X)) - 1)
    N2 = 1 - gam ** 2
    rho_of_X = cumulative_trapezoid(1 / N2, X, initial=0)
    rho_of_X -= np.interp(0, X, rho_of_X)
    Lr = 3.0
    rho = np.linspace(-Lr, Lr, 2401)
    h = rho[1] - rho[0]
    W0 = np.interp(rho, rho_of_X, N2)
    M0 = 2 * Xp
    lam_star = M0 / (4 * kap)
    lam = np.linspace(0, 0.97 * lam_star, 60)
    sol = solve(W0, h, lam, flux_left=2 * kap, flux_right=-2 * kap)
    mass = [np.sum(sol.y[:, k]) * h for k in range(sol.y.shape[1])]
    return dict(vs=vs, Xp=Xp, kappa=kap, lam_star=lam_star, rho=rho.tolist(), lam=sol.t.tolist(),
                mass=mass, M0=M0, W=[sol.y[:, k].tolist() for k in range(sol.y.shape[1])],
                truncated_mass=float(np.sum(W0) * h))


if __name__ == '__main__':
    a = subluminal(0.5)
    print('subluminal: R0 numerical vs 2Q rel.err', a['R0_check'], ' W range', a['Wmin'], a['Wmax'],
          ' final |W-(1-v^2)|', a['Wfinal_dev'], ' mass drift', a['mass'][0], a['mass'][-1])
    for k in [0, 20, 40, 60, 80, 100, 120]:
        print('  lam=%.3g  max|R|=%.3e' % (a['lam'][k], a['Rmax'][k]))
    b = superluminal(2.0)
    print('superluminal: X+', b['Xp'], 'kappa', b['kappa'], 'lam*', b['lam_star'], 'M(0) trunc', b['truncated_mass'], 'M0', b['M0'])
    for k in [0, 15, 30, 45, 59]:
        print('  lam=%.4g mass=%.5f predicted=%.5f' % (b['lam'][k], b['mass'][k], b['truncated_mass'] - 4 * b['kappa'] * b['lam'][k]))
    output = Path(__file__).resolve().parents[1] / 'assets' / 'data' / 'slab_flow.json'
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open('w') as stream:
        json.dump(dict(sub=a, sup=b), stream)
