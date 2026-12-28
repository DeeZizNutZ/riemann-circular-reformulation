#!/usr/bin/env python3
"""
verify_mobius_circle.py
Author: Daniel Raul Rodriguez, I (D.R.-ONE)

Standalone, zero-dependency Python 3 verifier for the exact Möbius circle residual:
    w(ρ) = (ρ - 3/2) / (ρ + 1/2),   ρ = σ + iγ
    R(ρ) = |w(ρ)|^2 - 1
         = ((σ - 3/2)^2 + γ^2) / ((σ + 1/2)^2 + γ^2) - 1
         = (2 - 4σ) / ((σ + 1/2)^2 + γ^2)

Modes:
  1. Exact rational mode (fractions.Fraction): requires R(ρ) == 0 with NO tolerance.
  2. Numerical mode (decimal.Decimal): requires |R(ρ)| <= epsilon (explicitly stated).

Note: This checks supplied candidate zeros ONLY. Every candidate must first
satisfy ζ(ρ) = 0 independently.
"""

from decimal import Decimal, getcontext
from fractions import Fraction
import sys

getcontext().prec = 50


def circle_residual_exact(sigma: Fraction, gamma: Fraction) -> Fraction:
    """Exact rational circle residual R(ρ) = |w(ρ)|^2 - 1 (zero tolerance)."""
    num = (sigma - Fraction(3, 2)) ** 2 + gamma ** 2
    den = (sigma + Fraction(1, 2)) ** 2 + gamma ** 2
    if den == 0:
        raise ZeroDivisionError("Pole at ρ = -1/2: denominator is zero.")
    return (num / den) - 1


def circle_residual_decimal(sigma: Decimal, gamma: Decimal) -> Decimal:
    """High-precision Decimal circle residual R(ρ) = |w(ρ)|^2 - 1."""
    num = (sigma - Decimal("1.5")) ** 2 + gamma ** 2
    den = (sigma + Decimal("0.5")) ** 2 + gamma ** 2
    if den == 0:
        raise ZeroDivisionError("Pole at ρ = -1/2: denominator is zero.")
    return (num / den) - Decimal(1)


def classify_residual(value) -> str:
    if value == 0:
        return "unit circle / critical line (σ = 1/2)"
    if value < 0:
        return "inside circle (σ > 1/2)"
    return "outside circle (σ < 1/2)"


def run_verification() -> int:
    print("=== EXACT RATIONAL TESTS (NO TOLERANCE) ===")
    exact_cases = [
        ("On line (1/2, 14)", Fraction(1, 2), Fraction(14, 1), 0),
        ("On line (1/2, 0)", Fraction(1, 2), Fraction(0, 1), 0),
        ("Inside (3/5, 14)", Fraction(3, 5), Fraction(14, 1), -1),
        ("Outside (2/5, 14)", Fraction(2, 5), Fraction(14, 1), 1),
    ]
    failures = 0
    for label, s, g, exp_sign in exact_cases:
        r = circle_residual_exact(s, g)
        closed = (2 - 4 * s) / ((s + Fraction(1, 2)) ** 2 + g ** 2)
        sign = 0 if r == 0 else (-1 if r < 0 else 1)
        ok = (r == closed) and (sign == exp_sign)
        if not ok:
            failures += 1
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}: R={r} -> {classify_residual(r)}")

    # Pole check ρ = -1/2
    try:
        circle_residual_exact(Fraction(-1, 2), Fraction(0, 1))
        print("  [FAIL] Pole check did not raise ZeroDivisionError")
        failures += 1
    except ZeroDivisionError:
        print("  [PASS] Pole ρ = -1/2 properly rejected (ZeroDivisionError)")

    print("\n=== NUMERICAL TESTS ON FIRST 10 VERIFIED ZETA ZEROS (ε = 1e-40) ===")
    eps = Decimal("1e-40")
    verified_zeros = [
    (1, Fraction("1/2"), Decimal("14.134725142")),
    (2, Fraction("1/2"), Decimal("21.022039639")),
    (3, Fraction("1/2"), Decimal("25.01085758")),
    (4, Fraction("1/2"), Decimal("30.424876126")),
    (5, Fraction("1/2"), Decimal("32.935061588")),
    (6, Fraction("1/2"), Decimal("37.586178159")),
    (7, Fraction("1/2"), Decimal("40.918719012")),
    (8, Fraction("1/2"), Decimal("43.327073281")),
    (9, Fraction("1/2"), Decimal("48.005150881")),
    (10, Fraction("1/2"), Decimal("49.773832478")),
    ]
    for n, s_frac, gamma_dec in verified_zeros:
        s_dec = Decimal(s_frac.numerator) / Decimal(s_frac.denominator)
        r = circle_residual_decimal(s_dec, gamma_dec)
        ok = abs(r) <= eps
        if not ok:
            failures += 1
        print(f"  [{'PASS' if ok else 'FAIL'}] Zero #{n:2d}: γ={gamma_dec}, |R|={abs(r):.3e} <= {eps:.1e}")

    print(f"\nSummary: {failures} failure(s).")
    print("Reminder: passing R(ρ)=0 checks critical-line membership for a supplied zero;")
    print("it does NOT prove that all nontrivial zeros of ζ(s) lie on σ = 1/2.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(run_verification())
