# Riemann Circular Reformulation

This repository contains an algebraic Mobius-map reformulation of the
condition `Re(rho) = 1/2`.

## Scope

For

```text
w(rho) = (rho - 3/2) / (rho + 1/2)
```

the critical line maps to the unit circle with the point `w = 1` omitted.
The residual `R(rho) = |w(rho)|^2 - 1` has the exact form

```text
R(rho) = (2 - 4 Re(rho)) / ((Re(rho) + 1/2)^2 + (Im(rho))^2).
```

This proves an exact reformulation of critical-line membership. It does not
prove that every nontrivial zero of the Riemann zeta function lies on that
line.

## Files

- `Riemann_circular_reformulation.tex` - LaTeX source.
- `Riemann_circular_reformulation.pdf` - compiled paper.
- `Mobius_Circle_Equivalence.lean` - Lean 4/Mathlib algebraic formalization.
- `verify_mobius_circle.py` - zero-dependency Python residual checker.

## Run the Python checker

```bash
python3 verify_mobius_circle.py
```

The checker verifies the residual formula and circle membership for supplied
points. It does not evaluate `zeta(rho)`; the supplied ordinates must be
independently verified as zeta zeros.

## Lean formalization

The Lean file requires Lean 4 and Mathlib. A reproducible build should pin the
Lean and Mathlib versions with a `lakefile.toml` and `lake-manifest.json` before
the formalization is presented as machine-reproducible.

## Status

This is an independent research artifact and has not been peer reviewed. The
repository is not a direct submission to the Clay Mathematics Institute.
