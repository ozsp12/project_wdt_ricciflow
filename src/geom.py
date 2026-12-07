"""Curvature utilities with the manuscript's conventions.

Riemann: R^r_{s m n} = d_m Gamma^r_{n s} - d_n Gamma^r_{m s}
                       + Gamma^r_{m e} Gamma^e_{n s} - Gamma^r_{n e} Gamma^e_{m s}
Ricci:   R_{mn} = R^r_{m r n}
"""
import sympy as sp


def christoffel(g, X):
    n = len(X)
    gi = sp.simplify(g.inv())
    dg = [[[sp.diff(g[a, b], X[c]) for c in range(n)] for b in range(n)] for a in range(n)]
    G = [[[0] * n for _ in range(n)] for _ in range(n)]
    for r in range(n):
        for m in range(n):
            for k in range(m, n):
                s = 0
                for l in range(n):
                    if gi[r, l] != 0:
                        s += gi[r, l] * (dg[l][k][m] + dg[l][m][k] - dg[m][k][l])
                G[r][m][k] = G[r][k][m] = sp.expand(s / 2)
    return G, gi


def riemann(g, X):
    n = len(X)
    G, gi = christoffel(g, X)
    R = {}
    for r in range(n):
        for s in range(n):
            for m in range(n):
                for k in range(n):
                    if m >= k:
                        continue
                    val = sp.diff(G[r][k][s], X[m]) - sp.diff(G[r][m][s], X[k])
                    for e in range(n):
                        val += G[r][m][e] * G[e][k][s] - G[r][k][e] * G[e][m][s]
                    val = sp.expand(val)
                    R[(r, s, m, k)] = val
                    R[(r, s, k, m)] = -val
    for r in range(n):
        for s in range(n):
            for m in range(n):
                R[(r, s, m, m)] = 0
    return R, G, gi


def ricci(g, X):
    n = len(X)
    R, G, gi = riemann(g, X)
    Ric = sp.zeros(n, n)
    for m in range(n):
        for k in range(n):
            Ric[m, k] = sp.expand(sum(R[(r, m, r, k)] for r in range(n)))
    return Ric, R, gi


def scalar(Ric, gi):
    n = Ric.shape[0]
    return sp.expand(sum(gi[a, b] * Ric[a, b] for a in range(n) for b in range(n)))
