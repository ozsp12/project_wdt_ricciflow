"""Wide-domain central curvature against the linearised heat-kernel law."""
import numpy as np

from paths import ATOL, DECAY_RATIO_TOL, RTOL, write_csv
from slab_flow import INTERIOR, Rb, SUB_SPEED, curvature, seed, sigma, solve, verdict


def main():
    # This run has its own initial mass, domain and grid. Its late-time
    # comparison does not use the smaller box shown in the flow map.
    X = np.linspace(-300, 300, 3000001)
    rho = np.linspace(-380, 380, 38001)
    h = rho[1] - rho[0]
    W0, _, _ = seed(X, rho, SUB_SPEED)
    lam = np.array([0, 10, 100, 1000, 3000])
    W = solve(W0, h, lam)
    norm_inf = 1 - SUB_SPEED**2
    M = np.sum(W0 - norm_inf) * h
    rows = []
    for k, t in enumerate(lam[1:], start=1):
        R = curvature(W[:, k], h)
        central = R[len(R) // 2]
        prediction = M / (4 * np.sqrt(np.pi * norm_inf)) * t**-1.5
        ratio = central / prediction
        scaled = np.sqrt(t) * np.max(W[:, k] - norm_inf) / M
        rmax = np.abs(R[INTERIOR]).max()
        row = dict(
            lambda_over_Rb2=int(t), central_curvature=central,
            linear_prediction=prediction, ratio=ratio, tolerance=DECAY_RATIO_TOL,
            relative_error=abs(ratio - 1), max_abs_curvature=rmax,
            scaled_max_deviation=scaled, M=M, norm_infinity=norm_inf,
            R_b=Rb, sigma_Rb=sigma * Rb, v_s=SUB_SPEED,
            half_width_Rb=rho[-1], cells=len(rho), mass_unit="R_b",
            curvature_unit="R_b^-2", solver_rtol=RTOL, solver_atol=ATOL,
            status=verdict(
                np.isfinite([central, prediction, ratio, rmax, scaled]).all(),
                abs(ratio - 1) <= DECAY_RATIO_TOL,
            ),
        )
        print(f"lambda/R_b^2={t}  central={central:.12g}  prediction={prediction:.12g}  "
              f"ratio={ratio:.12g}  |ratio-1|<={DECAY_RATIO_TOL}: {row['status']}")
        rows.append(row)
    write_csv("curvature_decay.csv", rows)
    if any(row["status"] != "PASS" for row in rows):
        raise SystemExit("FAIL: curvature comparison outside its fixed tolerance.")


if __name__ == "__main__":
    main()
