import Mathlib

/-!
Scalar core of Lemma 2 (T-lemma) in `proof.md`, Problem 80 two-sector theorem.

After the block decomposition of `T` (paper proof, §4.5) the half quadratic form is bounded by
  α p² + β p'² + X p r + Y p' r + k r²,
with `X² = 2α(s - 2α)`, `Y² = 2β(s - 2β)`, `2 m s = 1 + m² - k²`, `m = α + β`,
`0 ≤ k ≤ 1 - m`, `α, β ≤ 1/2`.  We show it is at most `(1 - m/2)(p² + p'² + r²)`.
No sign conditions on `p, p', r, X, Y` are needed.
-/

/-- The scalar inequality `Φ(k) ≤ 1 - m/2`, in polynomial form (cleared denominators). -/
theorem phi_le (α β s k : ℝ) (hα : 0 ≤ α) (hβ : 0 ≤ β) (hm : 0 < α + β)
    (hα2 : α ≤ 1 / 2) (hβ2 : β ≤ 1 / 2) (hk1 : k ≤ 1 - (α + β))
    (hs : 2 * (α + β) * s = 1 + (α + β) ^ 2 - k ^ 2) :
    α * (s - 2 * α) * (2 - α - 3 * β) + β * (s - 2 * β) * (2 - 3 * α - β)
      + k * (2 - 3 * α - β) * (2 - α - 3 * β)
      ≤ (1 - (α + β) / 2) * (2 - 3 * α - β) * (2 - α - 3 * β) := by
  have hP1 : 0 ≤ 2 - 3 * α - β := by linarith
  have hP2 : 0 ≤ 2 - α - 3 * β := by linarith
  have hid : 2 * (α + β) * (α * (s - 2 * α) * (2 - α - 3 * β) + β * (s - 2 * β) * (2 - 3 * α - β)
      + k * (2 - 3 * α - β) * (2 - α - 3 * β)
      - (1 - (α + β) / 2) * (2 - 3 * α - β) * (2 - α - 3 * β))
      = (1 - (α + β) - k) * ((α * (2 - α - 3 * β) + β * (2 - 3 * α - β)) * (k + 1 - (α + β))
          - 2 * (α + β) * (2 - 3 * α - β) * (2 - α - 3 * β))
        - (α + β) * (α - β) ^ 2 * (2 - α - β) := by
    linear_combination (α * (2 - α - 3 * β) + β * (2 - 3 * α - β)) * hs
  -- (α P2 + β P1)(k + 1 - m) ≤ 2 m P1 P2
  have hA : α * (2 - α - 3 * β) * (1 - (α + β)) ≤ α * (2 - 3 * α - β) * (2 - α - 3 * β) := by
    have : 1 - (α + β) ≤ 2 - 3 * α - β := by linarith
    have h0 : 0 ≤ α * (2 - α - 3 * β) := mul_nonneg hα hP2
    nlinarith
  have hB : β * (2 - 3 * α - β) * (1 - (α + β)) ≤ β * (2 - 3 * α - β) * (2 - α - 3 * β) := by
    have : 1 - (α + β) ≤ 2 - α - 3 * β := by linarith
    have h0 : 0 ≤ β * (2 - 3 * α - β) := mul_nonneg hβ hP1
    nlinarith
  have hC0 : 0 ≤ α * (2 - α - 3 * β) + β * (2 - 3 * α - β) :=
    add_nonneg (mul_nonneg hα hP2) (mul_nonneg hβ hP1)
  have hC : (α * (2 - α - 3 * β) + β * (2 - 3 * α - β)) * (k + 1 - (α + β))
      ≤ 2 * (α + β) * (2 - 3 * α - β) * (2 - α - 3 * β) := by
    have hk : k + 1 - (α + β) ≤ 2 * (1 - (α + β)) := by linarith
    nlinarith
  have hfac : (1 - (α + β) - k) * ((α * (2 - α - 3 * β) + β * (2 - 3 * α - β)) * (k + 1 - (α + β))
          - 2 * (α + β) * (2 - 3 * α - β) * (2 - α - 3 * β)) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (by linarith) (by linarith)
  have hlast : 0 ≤ (α + β) * (α - β) ^ 2 * (2 - α - β) :=
    mul_nonneg (mul_nonneg hm.le (sq_nonneg _)) (by linarith)
  have h2m : 0 < 2 * (α + β) := by linarith
  nlinarith

/-- AM–GM step: `X p r ≤ (P/2) p² + c r²` when `2 P c = X²`, `P > 0`. -/
theorem amgm_step (P c X p r : ℝ) (hP : 0 < P) (hc : c * (2 * P) = X ^ 2) :
    X * p * r ≤ P / 2 * p ^ 2 + c * r ^ 2 := by
  have e : 2 * P * (P / 2 * p ^ 2 + c * r ^ 2 - X * p * r) = (P * p - X * r) ^ 2 := by
    linear_combination r ^ 2 * hc
  have hsq := sq_nonneg (P * p - X * r)
  by_contra h
  have h := not_le.mp h
  have : 2 * P * (P / 2 * p ^ 2 + c * r ^ 2 - X * p * r) < 0 :=
    mul_neg_of_pos_of_neg (by linarith) (by linarith)
  linarith

/-- Scalar core of the T-lemma. -/
theorem tlemma_core (α β s k p p' r X Y : ℝ)
    (hα : 0 ≤ α) (hβ : 0 ≤ β) (hm : 0 < α + β) (hα2 : α ≤ 1 / 2) (hβ2 : β ≤ 1 / 2)
    (hk0 : 0 ≤ k) (hk1 : k ≤ 1 - (α + β))
    (hs : 2 * (α + β) * s = 1 + (α + β) ^ 2 - k ^ 2)
    (hX : X ^ 2 = 2 * α * (s - 2 * α)) (hY : Y ^ 2 = 2 * β * (s - 2 * β)) :
    α * p ^ 2 + β * p' ^ 2 + X * p * r + Y * p' * r + k * r ^ 2
      ≤ (1 - (α + β) / 2) * (p ^ 2 + p' ^ 2 + r ^ 2) := by
  by_cases hdeg : α = 1 / 2 ∧ β = 1 / 2
  · obtain ⟨rfl, rfl⟩ := hdeg
    have hk : k = 0 := by linarith
    subst hk
    have hs1 : s = 1 := by linarith
    subst hs1
    have hX0 : X = 0 := by
      have : X ^ 2 = 0 := by rw [hX]; ring
      exact pow_eq_zero_iff (n := 2) (by norm_num) |>.mp this
    have hY0 : Y = 0 := by
      have : Y ^ 2 = 0 := by rw [hY]; ring
      exact pow_eq_zero_iff (n := 2) (by norm_num) |>.mp this
    subst hX0; subst hY0
    nlinarith [sq_nonneg r]
  · have hP1 : 0 < 2 - 3 * α - β := by
      by_contra h; have h := not_lt.mp h
      exact hdeg ⟨by linarith, by linarith⟩
    have hP2 : 0 < 2 - α - 3 * β := by
      by_contra h; have h := not_lt.mp h
      exact hdeg ⟨by linarith, by linarith⟩
    -- coefficients c_X = X²/(2 P1), c_Y = Y²/(2 P2)
    set cX := X ^ 2 / (2 * (2 - 3 * α - β)) with hcXdef
    set cY := Y ^ 2 / (2 * (2 - α - 3 * β)) with hcYdef
    have hcX : cX * (2 * (2 - 3 * α - β)) = X ^ 2 := div_mul_cancel₀ _ (by positivity)
    have hcY : cY * (2 * (2 - α - 3 * β)) = Y ^ 2 := div_mul_cancel₀ _ (by positivity)
    have h1 := amgm_step _ _ X p r hP1 hcX
    have h2 := amgm_step _ _ Y p' r hP2 hcY
    -- cX + cY + k ≤ 1 - m/2
    have hphi := phi_le α β s k hα hβ hm hα2 hβ2 hk1 hs
    have hcXv : cX * (2 - 3 * α - β) = α * (s - 2 * α) := by linarith
    have hcYv : cY * (2 - α - 3 * β) = β * (s - 2 * β) := by linarith
    have hsum : (cX + cY + k) * ((2 - 3 * α - β) * (2 - α - 3 * β))
        ≤ (1 - (α + β) / 2) * ((2 - 3 * α - β) * (2 - α - 3 * β)) := by
      have e : (cX + cY + k) * ((2 - 3 * α - β) * (2 - α - 3 * β))
          = α * (s - 2 * α) * (2 - α - 3 * β) + β * (s - 2 * β) * (2 - 3 * α - β)
            + k * (2 - 3 * α - β) * (2 - α - 3 * β) := by
        linear_combination (2 - α - 3 * β) * hcXv + (2 - 3 * α - β) * hcYv
      rw [e]; linarith
    have hcoef : cX + cY + k ≤ 1 - (α + β) / 2 :=
      le_of_mul_le_mul_right hsum (mul_pos hP1 hP2)
    have hr : (cX + cY + k) * r ^ 2 ≤ (1 - (α + β) / 2) * r ^ 2 :=
      mul_le_mul_of_nonneg_right hcoef (sq_nonneg r)
    nlinarith [h1, h2, hr]

#print axioms tlemma_core
