"""Independent coordinate tensor calculus in the manuscript's conventions.

The Riemann convention is R^a_bcd = d_c Gamma^a_db - d_d Gamma^a_cb
                                      + Gamma^a_ce Gamma^e_db
                                      - Gamma^a_de Gamma^e_cb.
All coordinate functions are unrestricted unless a caller states otherwise.
No field equation is used in constructing a curvature tensor.
"""
from __future__ import annotations

from functools import cached_property, lru_cache
from itertools import combinations, product
import sympy as sp


def simplify(expression):
    """Simplify an actual calculated residual, including matrix entries."""
    if isinstance(expression, sp.MatrixBase):
        return expression.applyfunc(simplify)
    expanded = sp.expand(expression)
    if expanded == 0:
        return sp.S.Zero
    try:
        return sp.simplify(expanded)
    except NotImplementedError:
        # SymPy 1.14's exponential/trigonometric simplifier can call collect
        # on mixed derivatives of unrestricted multivariate functions. Its
        # algebraic cancellation path remains exact and avoids that limitation.
        return sp.cancel(sp.factor_terms(expanded))


def zero(expression):
    result = simplify(expression)
    if isinstance(result, sp.MatrixBase):
        return result == sp.zeros(*result.shape)
    return result == 0


def shift_metric(beta):
    """Unit lapse, Euclidean spatial metric and negative shift one-forms."""
    beta = sp.Matrix(beta)
    metric = sp.eye(len(beta) + 1)
    metric[0, 0] = -1 + beta.dot(beta)
    for i, component in enumerate(beta):
        metric[0, i + 1] = metric[i + 1, 0] = -component
    return metric


def normal_frame(beta):
    """Columns are n=(1,beta) and the Cartesian spatial vectors."""
    frame = sp.eye(len(beta) + 1)
    for i, component in enumerate(beta):
        frame[i + 1, 0] = component
    return frame


def independent_riemann_indices(n=4):
    """Twenty algebraically independent 4D components; Bianchi supplies 21st.

    In four dimensions the symmetric six-by-six bivector representation has
    twenty-one entries; R_0312 is omitted and supplied by the first Bianchi
    identity. In other dimensions return the full upper bivector triangle.
    """
    pairs = list(combinations(range(n), 2))
    return [a + b for i, a in enumerate(pairs) for b in pairs[i:]
            if not (n == 4 and a == (0, 3) and b == (1, 2))]


class Geometry:
    """Lazy exact tensor calculation from a metric and a coordinate chart."""

    def __init__(self, metric, coordinates):
        self.metric = sp.Matrix(metric)
        self.coordinates = tuple(coordinates)
        self.dimension = len(self.coordinates)
        if self.metric.shape != (self.dimension, self.dimension):
            raise ValueError("Metric and coordinate dimensions differ")
        if self.metric != self.metric.T:
            raise ValueError("The metric must be symmetric")

    @cached_property
    def inverse(self):
        return self.metric.inv().applyfunc(sp.simplify)

    @cached_property
    def christoffel(self):
        n, x, g, inverse = (self.dimension, self.coordinates,
                            self.metric, self.inverse)
        derivatives = [[[sp.diff(g[a, b], x[c]) for c in range(n)]
                        for b in range(n)] for a in range(n)]
        gamma = [[[sp.S.Zero for _ in range(n)] for _ in range(n)]
                 for _ in range(n)]
        for a in range(n):
            for b in range(n):
                for c in range(b, n):
                    value = sum(inverse[a, d] *
                                (derivatives[d][c][b] + derivatives[d][b][c]
                                 - derivatives[b][c][d])
                                for d in range(n) if inverse[a, d] != 0) / 2
                    gamma[a][b][c] = gamma[a][c][b] = sp.expand(value)
        return gamma

    @lru_cache(maxsize=None)
    def riemann_up(self, a, b, c, d):
        if c == d:
            return sp.S.Zero
        if c > d:
            return -self.riemann_up(a, b, d, c)
        gamma, x, n = self.christoffel, self.coordinates, self.dimension
        value = (sp.diff(gamma[a][d][b], x[c])
                 - sp.diff(gamma[a][c][b], x[d]))
        value += sum(gamma[a][c][e] * gamma[e][d][b]
                     - gamma[a][d][e] * gamma[e][c][b]
                     for e in range(n))
        return sp.expand(value)

    @lru_cache(maxsize=None)
    def riemann_down(self, a, b, c, d):
        # Do not impose the first-pair or pair-exchange symmetries here:
        # the verification suite checks them from the calculated components.
        return sp.expand(sum(self.metric[a, e] * self.riemann_up(e, b, c, d)
                             for e in range(self.dimension)
                             if self.metric[a, e] != 0))

    @cached_property
    def ricci(self):
        n = self.dimension
        return sp.Matrix(n, n, lambda a, b: sp.expand(sum(
            self.riemann_up(c, a, c, b) for c in range(n))))

    @cached_property
    def scalar(self):
        return sp.expand(sum(self.inverse[a, b] * self.ricci[a, b]
                             for a in range(self.dimension)
                             for b in range(self.dimension)
                             if self.inverse[a, b] != 0))

    @cached_property
    def einstein(self):
        return (self.ricci - self.scalar * self.metric / 2).applyfunc(sp.expand)

    def frame_ricci(self, frame):
        frame = sp.Matrix(frame)
        return (frame.T * self.ricci * frame).applyfunc(sp.expand)

    def frame_riemann(self, frame, a, b, c, d):
        frame = sp.Matrix(frame)
        columns = [[(i, frame[i, j]) for i in range(self.dimension)
                    if frame[i, j] != 0] for j in (a, b, c, d)]
        return sp.expand(sum(va * vb * vc * vd * self.riemann_down(i, j, k, l)
                             for (i, va), (j, vb), (k, vc), (l, vd)
                             in product(*columns)))

    def kretschmann(self, frame=None):
        """Contract the computed tensor, optionally in an orthonormal frame."""
        n = self.dimension
        if frame is not None:
            frame = sp.Matrix(frame)
            frame_metric = simplify(frame.T * self.metric * frame)
            if any(frame_metric[i, j] != 0
                   for i in range(n) for j in range(n) if i != j):
                raise ValueError("The supplied frame must be orthogonal")
            weights = [1 / frame_metric[i, i] for i in range(n)]
            pairs = list(combinations(range(n), 2))
            value = sum(4 * weights[a] * weights[b] * weights[c] * weights[d]
                        * self.frame_riemann(frame, a, b, c, d) ** 2
                        for a, b in pairs for c, d in pairs)
            return simplify(value)
        inverse = self.inverse
        value = sp.S.Zero
        for a, b, c, d in product(range(n), repeat=4):
            lower = self.riemann_down(a, b, c, d)
            if lower == 0:
                continue
            choices = [[(j, inverse[i, j]) for j in range(n)
                        if inverse[i, j] != 0] for i in (a, b, c, d)]
            raised = sum(va * vb * vc * vd * self.riemann_down(i, j, k, l)
                         for (i, va), (j, vb), (k, vc), (l, vd)
                         in product(*choices))
            value += lower * raised
        return simplify(value)
