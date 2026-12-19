"""Project paths, reporting helpers and predeclared acceptance criteria."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
TABLES = ASSETS / "tables"
FIGURES = ASSETS / "figures"
DATA = ASSETS / "data"
LOGS = ASSETS / "logs"
MANUSCRIPT = ROOT / "manuscript"

# Frozen before the version 3 reproduction. Do not infer limits from measurements.
EXACT_TOL = 0
RTOL = 1e-9
ATOL = 1e-10
MASS_DRIFT_TOL = 1e-7
INITIAL_CURVATURE_TOL = 0.005
DECAY_RATIO_TOL = 0.05
MASS_LAW_TOL = 1e-7
CONTINUUM_TOL = 1e-4
BOUND_TOL = 1e-10
ROOT_TOL = 1e-10
FIGURE_TOL = 1e-12


def write_csv(name, rows):
    """Write named columns with consistent quoting and portable line endings."""
    rows = list(rows)
    if not rows:
        raise ValueError(f"Empty evidence table: {name}")
    TABLES.mkdir(parents=True, exist_ok=True)
    path = TABLES / name
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return path


def read_csv(name):
    with (TABLES / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def equation(label):
    """Resolve the stable source label against the compiled manuscript index."""
    from equations import NUMBERS
    return f"{label} ({NUMBERS[label]})"
