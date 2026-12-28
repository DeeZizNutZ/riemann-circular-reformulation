/-
  MobiusCircleEquivalence.lean
  Author: Daniel Raul Rodriguez, I (D.R.-ONE)

  Machine-checkable Lean 4 formalization of the exact Möbius circular
  reformulation of the Riemann critical line:
      w(ρ) = (ρ - 3/2) / (ρ + 1/2),   ρ = σ + iγ
      R(ρ) = ((σ - 3/2)^2 + γ^2) / ((σ + 1/2)^2 + γ^2) - 1

  Proves (with zero `sorry` placeholders):
    1. R(σ, γ) = (2 - 4σ) / ((σ + 1/2)^2 + γ^2)
    2. R(σ, γ) = 0  ↔  4σ - 2 = 0  ↔  σ = 1/2
    3. R(σ, γ) < 0  ↔  σ > 1/2   (inside unit circle)
    4. R(σ, γ) > 0  ↔  σ < 1/2   (outside unit circle)

  Honesty statement:
    This formalizes the exact circular reformulation ONLY. It does NOT
    claim a proof of the Riemann Hypothesis (RiemannCircleReformulation
    is stated as an equivalent proposition, not proved here).
-/

import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace MobiusCircle

/-- Denominator D(σ, γ) = (σ + 1/2)^2 + γ^2 of |w(ρ)|^2. -/
noncomputable def denom (σ γ : ℝ) : ℝ :=
  (σ + 1 / 2) ^ 2 + γ ^ 2

/-- Circle residual R(ρ) = |w(ρ)|^2 - 1 expanded in real coordinates. -/
noncomputable def circleResidual (σ γ : ℝ) : ℝ :=
  ((σ - 3 / 2) ^ 2 + γ ^ 2) / denom σ γ - 1

/-- Exact closed form: R(σ, γ) = (2 - 4σ) / ((σ + 1/2)^2 + γ^2). -/
theorem circleResidual_eq (σ γ : ℝ) (hden : denom σ γ ≠ 0) :
    circleResidual σ γ = (2 - 4 * σ) / denom σ γ := by
  unfold circleResidual denom at *
  field_simp [hden]
  ring

/-- Denominator is strictly positive everywhere except ρ = -1/2. -/
theorem denom_pos (σ γ : ℝ) (hden : denom σ γ ≠ 0) : 0 < denom σ γ := by
  have hnonneg : 0 ≤ denom σ γ := by
    unfold denom
    positivity
  exact lt_of_le_of_ne hnonneg (Ne.symm hden)

/-- Exact pass condition: R(ρ) = 0 ↔ 4σ - 2 = 0. -/
theorem circleResidual_eq_zero_iff_linear (σ γ : ℝ) (hden : denom σ γ ≠ 0) :
    circleResidual σ γ = 0 ↔ 4 * σ - 2 = 0 := by
  rw [circleResidual_eq σ γ hden, div_eq_zero_iff]
  constructor
  · intro h
    cases h with
    | inl hnum => linarith
    | inr hzero => exact False.elim (hden hzero)
  · intro hlin
    left
    linarith

/-- Exact critical-line equivalence: R(ρ) = 0 ↔ σ = 1/2. -/
theorem circleResidual_eq_zero_iff (σ γ : ℝ) (hden : denom σ γ ≠ 0) :
    circleResidual σ γ = 0 ↔ σ = 1 / 2 := by
  rw [circleResidual_eq_zero_iff_linear σ γ hden]
  constructor <;> intro h <;> linarith

/-- Inside unit circle: R(ρ) < 0 ↔ σ > 1/2. -/
theorem circleResidual_lt_zero_iff (σ γ : ℝ) (hden : denom σ γ ≠ 0) :
    circleResidual σ γ < 0 ↔ σ > 1 / 2 := by
  rw [circleResidual_eq σ γ hden, div_neg_iff]
  have hpos : 0 < denom σ γ := denom_pos σ γ hden
  constructor
  · intro h
    cases h with
    | inl h1 => linarith
    | inr h2 => linarith
  · intro hgt
    right
    exact ⟨by linarith, hpos⟩

/-- Outside unit circle: R(ρ) > 0 ↔ σ < 1/2. -/
theorem circleResidual_gt_zero_iff (σ γ : ℝ) (hden : denom σ γ ≠ 0) :
    circleResidual σ γ > 0 ↔ σ < 1 / 2 := by
  rw [circleResidual_eq σ γ hden, div_pos_iff]
  have hpos : 0 < denom σ γ := denom_pos σ γ hden
  constructor
  · intro h
    cases h with
    | inl h1 => linarith
    | inr h2 => linarith
  · intro hlt
    left
    exact ⟨by linarith, hpos⟩

/--
  Equivalent circular reformulation statement (NOT proved here).
  Requires an independent predicate `isNontrivialZetaZero σ γ` representing
  ζ(σ + iγ) = 0 with 0 < σ < 1.
-/
def CircularRHStatement (isNontrivialZetaZero : ℝ → ℝ → Prop) : Prop :=
  ∀ σ γ : ℝ, isNontrivialZetaZero σ γ → denom σ γ ≠ 0 → circleResidual σ γ = 0

end MobiusCircle
