"""Exact residuals shared by the symbolic verification scripts.

Each scalar, vector or matrix equality is one test. A failed tensor residual
reports the actual nonzero entries. Exact rational substitution verifies a
specific two-jet and is distinguished from simplification of a general formula.
"""
from __future__ import annotations

import csv
import sympy as sp

from paths import EXACT_TOL, TABLES, equation, write_csv


class Checks:
    """Compute residuals and retain all outcomes before signalling failure."""

    def __init__(self, family: str, script: str):
        self.family = family
        self.script = script
        self.rows = []

    def check(self, label: str, description: str, difference, *, rational=False):
        if isinstance(difference, bool):
            raise TypeError("Pass the symbolic difference, not a Boolean comparison.")
        expr = sp.sympify(difference)
        if expr.has(sp.Float):
            raise ValueError(f"Inexact expression in {description}")
        if isinstance(expr, sp.MatrixBase):
            residual = expr.applyfunc(sp.simplify)
            nonzero = residual.todok()
            result = str(nonzero) if nonzero else str(sp.S.Zero)
            passed = not nonzero
        else:
            residual = sp.simplify(expr)
            result = sp.sstr(residual)
            passed = residual == 0
        record = dict(
            check_id=f"{self.family}-{len(self.rows) + 1:03d}",
            manuscript_equation=equation(label),
            description=description,
            method="exact rational evaluation" if rational else "symbolic simplification",
            residual=result,
            status="PASS" if passed else "FAIL",
            tolerance=EXACT_TOL,
            script=self.script,
        )
        self.rows.append(record)
        print(record["status"], record["check_id"], record["manuscript_equation"],
              description, "residual", result, flush=True)

    def save(self, *, stationary=False):
        """Replace just this script's records when a script is rerun separately."""
        if not self.rows:
            raise RuntimeError("An empty family is not a test result.")
        if EXACT_TOL != 0:
            raise ValueError("Symbolic verification requires exact zero.")
        ledger = TABLES / "symbolic_checks.csv"
        other = []
        if ledger.exists():
            with ledger.open(encoding="utf-8-sig", newline="") as source:
                other = [r for r in csv.DictReader(source) if r["script"] != self.script]
        rows = other + self.rows
        if len({r["check_id"] for r in rows}) != len(rows):
            raise ValueError("Duplicate symbolic check identifier.")
        write_csv(ledger.name, rows)
        if stationary:
            # These have the same identifiers as the corresponding ledger rows.
            write_csv("stationary_identities.csv", self.rows)
        failed = sum(row["status"] == "FAIL" for row in self.rows)
        print(f"{self.script} checked {len(self.rows)} identities, {failed} failed.")
        if failed:
            raise SystemExit(1)
