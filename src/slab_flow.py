"""Reproduce the stationary planar-wall solutions and numerical checks.

Length is measured in bubble radii R_b. The independent variables are
rho = X_*/R_b and lam = lambda/R_b**2. W is the positive Killing norm on
the selected sector. The logarithm U = log W obeys U_lam = exp(-U) U_rhorho.
There is no exterior evolution in the superluminal computation.
"""
import hashlib
import json
import lzma

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_ivp
from scipy.optimize import brentq
from scipy.sparse import diags

from paths import (
    ATOL, BOUND_TOL, CONTINUUM_TOL, DATA, INITIAL_CURVATURE_TOL,
    MASS_DRIFT_TOL, MASS_LAW_TOL, ROOT_TOL, RTOL, write_csv,
)

Rb, sigma = 1.0, 8.0
SUB_SPEED, SUP_SPEED = 0.5, 2.0
# The comparison omits five edge cells at each end, since the second
# difference for scalar curvature is an interior stencil.
INTERIOR = slice(5, -5)


def f(r):
    """Smooth, even Alcubierre wall profile."""
    return (np.tanh(sigma * (r + Rb)) - np.tanh(sigma * (r - Rb))) / (2 * np.tanh(sigma * Rb))


def fp(r):
    """Derivative of the wall profile with respect to radius."""
    def sech2(u):
        return 1 / np.cosh(u) ** 2

    return sigma * (sech2(sigma * (r + Rb)) - sech2(sigma * (r - Rb))) / (2 * np.tanh(sigma * Rb))


def seed(X, rho, vs):
    """Interpolate the initial norm using the centred tortoise coordinate."""
    gam = vs * (f(np.abs(X)) - 1)
    norm = 1 - gam**2
    if not np.all(np.isfinite(norm) & (norm > 0)):
        raise ValueError("The initial coordinate interval leaves the positive sector.")
    rho_of_X = cumulative_trapezoid(1 / norm, X, initial=0)
    rho_of_X -= np.interp(0, X, rho_of_X)
    if rho[0] < rho_of_X[0] or rho[-1] > rho_of_X[-1]:
        raise ValueError("The comoving mesh does not cover the tortoise mesh.")
    return np.interp(rho, rho_of_X, norm), gam, rho_of_X


def rhs_factory(h, n, flux_left, flux_right):
    """Conservative interface fluxes for W_lam = d_rho F with F = d_rho U."""
    def rhs(lam, U):
        flux = np.empty(n + 1)
        flux[1:-1] = (U[1:] - U[:-1]) / h
        flux[0], flux[-1] = flux_left, flux_right
        return np.exp(-U) * (flux[1:] - flux[:-1]) / h

    return rhs


def solve(W0, h, lam_eval, flux_left=0.0, flux_right=0.0):
    """Integrate using SciPy's implicit backward differentiation formula."""
    n = len(W0)
    sparsity = diags([1.0, 1.0, 1.0], [-1, 0, 1], shape=(n, n))
    result = solve_ivp(
        rhs_factory(h, n, flux_left, flux_right),
        (0, lam_eval[-1]), np.log(W0), method="BDF",
        t_eval=lam_eval, jac_sparsity=sparsity, rtol=RTOL, atol=ATOL,
    )
    if not result.success or result.status != 0 or not np.array_equal(result.t, lam_eval):
        raise RuntimeError(f"FAIL: integration did not reach every requested sample. {result.message}")
    W = np.exp(result.y)
    if W.shape != (n, len(lam_eval)) or not np.all(np.isfinite(W) & (W > 0)):
        raise ArithmeticError("FAIL: the positive solution is incomplete or non-finite.")
    print(f"cells={n}, spacing={h:.12g}, fluxes=({flux_left:.12g}, {flux_right:.12g}), "
          f"samples={result.t.size}, function evaluations={result.nfev}, "
          f"relative tolerance={RTOL}, absolute tolerance={ATOL}")
    return W


def curvature(W, h):
    """Return -W^{-1} (log W)_{rho rho} in units of R_b^{-2}."""
    L = np.log(W)
    Lrr = np.zeros_like(L)
    Lrr[1:-1] = (L[2:] - 2 * L[1:-1] + L[:-2]) / h ** 2
    return -Lrr / W


def subluminal(vs=SUB_SPEED):
    """Finite box used for the profiles and the conservation test."""
    X = np.linspace(-40, 40, 800001)
    rho = np.linspace(-45, 45, 9001)
    h = rho[1] - rho[0]
    W0, gam, rho_of_X = seed(X, rho, vs)
    # Independent reference: differentiate gamma gamma' on the much finer
    # comoving mesh, then transfer 2Q to the initial tortoise mesh.
    gp = vs * fp(np.abs(X)) * np.sign(X)
    Qx = np.gradient(gam * gp, X)
    reference = np.interp(rho, rho_of_X, 2 * Qx)
    lam = np.concatenate([[0], np.logspace(-4, 3, 120)])
    W = solve(W0, h, lam)
    R = np.array([curvature(col, h) for col in W.T])
    mass = [np.sum(col - (1 - vs**2)) * h for col in W.T]
    error = np.max(np.abs(R[0, INTERIOR] - reference[INTERIOR])) / np.max(np.abs(reference))
    return dict(
        vs=vs, rho=rho.tolist(), lam=lam.tolist(), W=W.T.tolist(),
        Rmax=np.max(np.abs(R[:, INTERIOR]), axis=1).tolist(), mass=mass,
        R0_check=float(error), Wmin=float(W.min()), Wmax=float(W.max()),
        Wfinal_dev=float(np.max(np.abs(W[:, -1] - (1 - vs**2)))),
        R_profiles=R.tolist(),
    )


def superluminal(vs=SUP_SPEED):
    """Interior positive sector, bounded by the two simple horizon roots."""
    def horizon(x):
        return abs(vs * (f(abs(x)) - 1)) - 1

    # The profile is even, so the second root is -Xp and both gravities agree.
    Xp = brentq(horizon, 0.1, 5)
    kap = vs * abs(fp(Xp))
    X = np.linspace(-Xp + 1e-9, Xp - 1e-9, 2000001)
    rho = np.linspace(-3, 3, 2401)
    h = rho[1] - rho[0]
    W0, _, _ = seed(X, rho, vs)
    L_h = 2 * Xp
    lam_star = L_h / (4 * kap)
    lam = np.linspace(0, 0.97 * lam_star, 60)
    W = solve(W0, h, lam, flux_left=2 * kap, flux_right=-2 * kap)
    mass = [np.sum(col) * h for col in W.T]
    return dict(
        vs=vs, Xp=Xp, kappa=kap, lam_star=lam_star, rho=rho.tolist(),
        lam=lam.tolist(), mass=mass, M0=L_h, W=W.T.tolist(),
        truncated_mass=float(np.sum(W0) * h),
    )


def verdict(*conditions):
    """Require every predeclared condition for the current row."""
    return "PASS" if all(conditions) else "FAIL"


def subluminal_tables(sub):
    """Check conservation and the invariant range at every stored time.

    The scaled deviation and heat-kernel amplitude are diagnostic. In
    particular, the initial profile need not be a late-time heat kernel.
    """
    norm_inf = 1 - sub["vs"]**2
    prediction = np.sqrt(norm_inf / (4 * np.pi))
    M = sub["mass"][0]
    rows = []
    for t, mass, W, rmax in zip(sub["lam"], sub["mass"], sub["W"], sub["Rmax"], strict=True):
        w_min, w_max = min(W), max(W)
        drift = mass - M
        scaled = np.sqrt(t) * (w_max - norm_inf) / M
        rows.append(dict(
            lambda_over_Rb2=t, excess_mass=mass, mass_drift=drift,
            max_abs_curvature=rmax, scaled_max_deviation=scaled,
            linear_prediction=prediction, ratio=scaled / prediction,
            minimum_norm=w_min, maximum_norm=w_max, norm_infinity=norm_inf,
            tolerance=MASS_DRIFT_TOL, bound_tolerance=BOUND_TOL,
            mass_unit="R_b", curvature_unit="R_b^-2",
            status=verdict(
                np.isfinite([mass, drift, rmax, scaled, prediction]).all(),
                abs(drift) <= MASS_DRIFT_TOL, w_min >= norm_inf - BOUND_TOL,
                w_max <= 1 + BOUND_TOL,
            ),
        ))
    largest = max(abs(row["mass_drift"]) for row in rows)
    error = sub["R0_check"]
    summary = dict(
        M=M, largest_drift=largest, initial_curvature_error=error,
        initial_curvature_error_percent=100 * error, tolerance=MASS_DRIFT_TOL,
        initial_curvature_tolerance=INITIAL_CURVATURE_TOL, bound_tolerance=BOUND_TOL,
        R_b=Rb, sigma_Rb=sigma * Rb, v_s=sub["vs"], norm_infinity=norm_inf,
        linear_prediction=prediction, half_width_Rb=sub["rho"][-1], cells=len(sub["rho"]),
        samples=len(rows), mass_unit="R_b", curvature_error_unit="relative",
        solver_rtol=RTOL, solver_atol=ATOL,
        status=verdict(
            all(row["status"] == "PASS" for row in rows),
            largest <= MASS_DRIFT_TOL, error <= INITIAL_CURVATURE_TOL,
        ),
    )
    return rows, [summary]


def superluminal_tables(sup):
    """Separate temporal conservation error from the initial quadrature error."""
    kap = sup["kappa"]
    initial = sup["truncated_mass"]
    L_h = sup["M0"]
    rate = 4 * kap
    rows = []
    for t, mass in zip(sup["lam"], sup["mass"], strict=True):
        linear = initial - rate * t
        analytic = L_h - rate * t
        residual = mass - linear
        analytic_residual = mass - analytic
        rows.append(dict(
            lambda_over_lambda_star=t / sup["lam_star"], integral=mass,
            linear_law=linear, residual=residual, analytic_law=analytic,
            analytic_residual=analytic_residual, lambda_over_Rb2=t,
            tolerance=MASS_LAW_TOL, continuum_tolerance=CONTINUUM_TOL,
            integral_unit="R_b",
            status=verdict(
                np.isfinite([mass, residual, analytic_residual]).all(), mass > 0,
                abs(residual) <= MASS_LAW_TOL, abs(analytic_residual) <= CONTINUUM_TOL,
            ),
        ))
    largest = max(abs(row["residual"]) for row in rows)
    discrepancy = max(abs(row["analytic_residual"]) for row in rows)
    root_error = abs(1 - (sup["vs"] * (f(sup["Xp"]) - 1))**2)
    summary = dict(
        L_h=L_h, kappa_minus=kap, kappa_plus=kap, lambda_star=sup["lam_star"],
        initial_numerical_integral=initial, largest_residual=largest,
        discrepancy_against_analytic_intercept=discrepancy,
        tolerance=MASS_LAW_TOL, continuum_tolerance=CONTINUUM_TOL,
        initial_intercept_offset=initial - L_h, root_error=root_error,
        root_tolerance=ROOT_TOL, X_minus=-sup["Xp"], X_plus=sup["Xp"],
        R_b=Rb, sigma_Rb=sigma * Rb, v_s=sup["vs"], half_width_Rb=sup["rho"][-1],
        cells=len(sup["rho"]), samples=len(rows),
        final_fraction=rows[-1]["lambda_over_lambda_star"],
        integral_unit="R_b", kappa_unit="R_b^-1", lambda_unit="R_b^2",
        solver_rtol=RTOL, solver_atol=ATOL,
        status=verdict(
            all(row["status"] == "PASS" for row in rows), root_error <= ROOT_TOL,
            largest <= MASS_LAW_TOL, discrepancy <= CONTINUUM_TOL,
        ),
    )
    return rows, [summary]


def main():
    sub = subluminal()
    sup = superluminal()
    sub_rows, sub_summary = subluminal_tables(sub)
    sup_rows, sup_summary = superluminal_tables(sup)
    tables = {
        "subluminal_flow.csv": sub_rows,
        "subluminal_summary.csv": sub_summary,
        "superluminal_mass_law.csv": sup_rows,
        "superluminal_summary.csv": sup_summary,
    }
    failures = 0
    for name, rows in tables.items():
        write_csv(name, rows)
        for i, row in enumerate(rows):
            if row["status"] != "PASS":
                print(f"FAIL {name}, data row {i + 1}: {row}")
                failures += 1
        print(f"{name}: {len(rows)} rows")
    for result in (sub_summary[0], sup_summary[0]):
        print(json.dumps(result, allow_nan=False))
    DATA.mkdir(parents=True, exist_ok=True)
    archive = DATA / "slab_flow.json.xz"
    with lzma.open(archive, "wt", encoding="utf-8", format=lzma.FORMAT_XZ) as stream:
        json.dump(dict(sub=sub, sup=sup), stream, allow_nan=False)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".xz.sha256").write_text(
        f"{digest}  {archive.name}\n", encoding="ascii", newline="\n",
    )
    print(f"{archive.name} SHA-256: {digest}")
    if failures:
        raise SystemExit(f"FAIL: {failures} failed numerical rows.")


if __name__ == "__main__":
    main()
