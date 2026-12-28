#!/usr/bin/env python3
"""Verify the exact Möbius circle residual.

This script checks the algebraic residual for supplied points. It does not
evaluate the Riemann zeta function; therefore a point in the test data must be
independently identified as a zeta zero before it is called a zeta zero here.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import sys

getcontext().prec = 50


def circle_residual_exact(sigma: Fraction, gamma: Fraction) -> Fraction:
    """Exact rational residual R = |w|^2 - 1."""
    num = (sigma - Fraction(3, 2)) ** 2 + gamma ** 2
    den = (sigma + Fraction(1, 2)) ** 2 + gamma ** 2
    if den == 0:
        raise ZeroDivisionError("Pole at rho = -1/2: denominator is zero.")
    return num / den - 1


def circle_residual_decimal(sigma: Decimal, gamma: Decimal) -> Decimal:
    """High-precision Decimal residual R = |w|^2 - 1."""
    num = (sigma - Decimal("1.5")) ** 2 + gamma ** 2
    den = (sigma + Decimal("0.5")) ** 2 + gamma ** 2
    if den == 0:
        raise ZeroDivisionError("Pole at rho = -1/2: denominator is zero.")
    return num / den - Decimal(1)


def classify_residual(value) -> str:
    if value == 0:
        return "unit circle / critical line (sigma = 1/2)"
    if value < 0:
        return "inside circle (sigma > 1/2)"
    return "outside circle (sigma < 1/2)"


def run_verification() -> int:
    print("=== EXACT RATIONAL RESIDUAL TESTS (NO TOLERANCE) ===")
    exact_cases = [
        ("On line (1/2, 14)", Fraction(1, 2), Fraction(14, 1), 0),
        ("On line (1/2, 0)", Fraction(1, 2), Fraction(0, 1), 0),
        ("Inside (3/5, 14)", Fraction(3, 5), Fraction(14, 1), -1),
        ("Outside (2/5, 14)", Fraction(2, 5), Fraction(14, 1), 1),
    ]
    failures = 0
    for label, sigma, gamma, expected_sign in exact_cases:
        residual = circle_residual_exact(sigma, gamma)
        closed = (2 - 4 * sigma) / ((sigma + Fraction(1, 2)) ** 2 + gamma ** 2)
        sign = 0 if residual == 0 else (-1 if residual < 0 else 1)
        ok = residual == closed and sign == expected_sign
        failures += not ok
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}: R={residual} -> {classify_residual(residual)}")

    try:
        circle_residual_exact(Fraction(-1, 2), Fraction(0, 1))
        print("  [FAIL] Pole check did not raise ZeroDivisionError")
        failures += 1
    except ZeroDivisionError:
        print("  [PASS] Pole rho = -1/2 properly rejected")

    print("\n=== NUMERICAL RESIDUAL TESTS ON REPORTED CRITICAL-LINE ORDINATES ===")
    eps = Decimal("1e-40")
    ordinates = [
        Decimal("14.134725142"), Decimal("21.022039639"),
        Decimal("25.01085758"), Decimal("30.424876126"),
        Decimal("32.935061588"), Decimal("37.586178159"),
        Decimal("40.918719012"), Decimal("43.327073281"),
        Decimal("48.005150881"), Decimal("49.773832478"),
    ]
    sigma = Decimal("0.5")
    for index, gamma in enumerate(ordinates, start=1):
        residual = circle_residual_decimal(sigma, gamma)
        ok = abs(residual) <= eps
        failures += not ok
        print(f"  [{'PASS' if ok else 'FAIL'}] Point #{index:2d}: gamma={gamma}, "
              f"|R|={abs(residual):.3e} <= {eps:.1e}")

    print(f"\nSummary: {failures} failure(s).")
    print("This verifies circle membership for supplied points only.")
    print("It does not evaluate zeta(rho) or prove the Riemann Hypothesis.")
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(run_verification())
