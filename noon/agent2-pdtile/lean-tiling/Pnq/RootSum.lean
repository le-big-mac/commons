/-
The order `1/√m` for the share of bad signings, fourth file: the weighted sum over the patterns.
For a finite set `T` of odd numbers greater than `1`:  `∑_{t ∈ T} (μ t + 5) / 2^(μ t + 1) ≤ 5`.
(The sum over all odd `t > 1` is about `4.39`.)
(Statement fixed on 28 November 2026, before any Lean proof of it.  `μ` is from `Pnq/SignDefs.lean`;
the counts of the odd `t` with `μ t ≤ 2u` and the unweighted sum are in `Pnq/SignSum.lean`.)
-/
import Mathlib
import Pnq.SignSum

open Finset

namespace Pnq

namespace RootSumAux

/-!
The route: the proof of `SumAux.sum_le` in `Pnq/SignSum.lean`, with the weight
`w u = (2 * u + 5) / (2 * 4 ^ u)` in place of `1 / 4 ^ u`.  A `t` with `μ t = 2 * u` has
`(μ t + 5) / 2 ^ (μ t + 1) = w u` (`weight_eq`), and `w` is decreasing (`w_succ_le`).
* Layers (`layersw`): the part of the sum with `μ t ≤ 2 * U` is at most
  `Ww U = ∑_{u=1}^{U} (a u - a (u - 1)) * w u`, with `a` the count of `Pnq/SignSum.lean`.
* The tail (`lay_le`, `F_step`, `tailw`, `sumw_le`): the layer `u` adds at most
  `(2 * u + 5) / 2 * (5/7)^u = F (u - 1) - F u` with `F u = (5 * u / 2 + 15) * (5/7)^u`, so the
  whole sum is at most `Ww U₀ + F U₀` for every `U₀`.
* The numbers (`Ww_19`), with `U₀ = 19`: `Ww 19 + F 19 < 5` (it is about `4.494`).
-/

/-- the weight of a `t` with `μ t = 2 * u` -/
def w (u : ℕ) : ℚ := (2 * (u : ℚ) + 5) / (2 * 4 ^ u)

theorem w_nonneg (u : ℕ) : 0 ≤ w u := by
  unfold w
  positivity

/-- the weight is decreasing -/
theorem w_succ_le (u : ℕ) : w (u + 1) ≤ w u := by
  unfold w
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  push_cast
  rw [pow_succ]
  have h : (0 : ℚ) < 4 ^ u := by positivity
  have hu : (0 : ℚ) ≤ u := Nat.cast_nonneg u
  nlinarith [mul_nonneg hu h.le]

/-- the term of a `t` with `μ t = 2 * u` is `w u` -/
theorem weight_eq {t u : ℕ} (h : μ t = 2 * u) : ((μ t : ℚ) + 5) / 2 ^ (μ t + 1) = w u := by
  rw [h]
  unfold w
  have e : (2 : ℚ) ^ (2 * u + 1) = 2 * 4 ^ u := by
    rw [pow_succ, pow_mul]
    norm_num
    ring
  rw [e]
  push_cast
  ring

/-- the weighted sum over the `t ∈ T` with `μ t ≤ 2 * U` -/
def partw (T : Finset ℕ) (U : ℕ) : ℚ :=
  ∑ t ∈ T.filter (fun t => μ t ≤ 2 * U), ((μ t : ℚ) + 5) / 2 ^ (μ t + 1)

theorem partw_succ (T : Finset ℕ) (hT : ∀ t ∈ T, ¬ 2 ∣ t) (U : ℕ) :
    partw T (U + 1) = partw T U + (SumAux.lay T (U + 1) : ℚ) * w (U + 1) := by
  unfold partw SumAux.lay
  rw [SumAux.filter_succ T hT U, Finset.sum_union (SumAux.disjoint_succ T U)]
  congr 1
  have h : ∀ t ∈ T.filter (fun t => μ t = 2 * (U + 1)),
      ((μ t : ℚ) + 5) / 2 ^ (μ t + 1) = w (U + 1) := by
    intro t ht
    exact weight_eq (Finset.mem_filter.1 ht).2
  rw [Finset.sum_congr rfl h, Finset.sum_const, nsmul_eq_mul]

/-- the partial sums `∑_{u=1}^{U} (a u - a (u-1)) * w u` -/
def Ww (U : ℕ) : ℚ :=
  ∑ u ∈ Finset.range U, ((SumAux.a (u + 1) : ℚ) - SumAux.a u) * w (u + 1)

theorem Ww_succ (U : ℕ) :
    Ww (U + 1) = Ww U + ((SumAux.a (U + 1) : ℚ) - SumAux.a U) * w (U + 1) :=
  Finset.sum_range_succ _ _

theorem gapw_nonneg (T : Finset ℕ) (hT : ∀ t ∈ T, ¬ 2 ∣ t ∧ 1 < t) (U : ℕ) :
    (0 : ℚ) ≤ (SumAux.a U : ℚ) - 1 - SumAux.cnt T U := by
  have hc := SumAux.card_filter_add_one_le T hT U
  have h1 : ((SumAux.cnt T U + 1 : ℕ) : ℚ) ≤ (SumAux.a U : ℚ) := by
    unfold SumAux.cnt
    exact_mod_cast hc
  push_cast at h1
  linarith

/-- **Layers**, with the weight, in the form that survives induction. -/
theorem layersw (T : Finset ℕ) (hT : ∀ t ∈ T, ¬ 2 ∣ t ∧ 1 < t) (U : ℕ) :
    partw T U + ((SumAux.a U : ℚ) - 1 - SumAux.cnt T U) * w U ≤ Ww U := by
  induction U with
  | zero =>
    have hempty : T.filter (fun t => μ t ≤ 2 * 0) = ∅ := by
      apply Finset.filter_false_of_mem
      intro t ht
      have := SumAux.two_le_mu (hT t ht).1 (hT t ht).2
      omega
    unfold partw SumAux.cnt Ww
    rw [hempty, SumAux.a_zero]
    simp
  | succ U ih =>
    have hT' : ∀ t ∈ T, ¬ 2 ∣ t := fun t ht => (hT t ht).1
    have hd := gapw_nonneg T hT U
    have hw := w_succ_le U
    have key : partw T (U + 1)
          + ((SumAux.a (U + 1) : ℚ) - 1 - SumAux.cnt T (U + 1)) * w (U + 1) =
        partw T U + ((SumAux.a U : ℚ) - 1 - SumAux.cnt T U) * w (U + 1)
          + ((SumAux.a (U + 1) : ℚ) - SumAux.a U) * w (U + 1) := by
      rw [partw_succ T hT' U, SumAux.cnt_succ T hT' U]
      push_cast
      ring
    rw [key, Ww_succ]
    have hmul := mul_le_mul_of_nonneg_left hw hd
    linarith

theorem partw_le_Ww (T : Finset ℕ) (hT : ∀ t ∈ T, ¬ 2 ∣ t ∧ 1 < t) (U : ℕ) :
    partw T U ≤ Ww U := by
  have h := layersw T hT U
  have hd := mul_nonneg (gapw_nonneg T hT U) (w_nonneg U)
  linarith

/-! ### The tail -/

/-- the telescoping bound for the tail -/
def F (u : ℕ) : ℚ := (5 * (u : ℚ) / 2 + 15) * (5 / 7) ^ u

theorem F_nonneg (u : ℕ) : 0 ≤ F u := by
  unfold F
  positivity

theorem F_step (u : ℕ) :
    (2 * ((u + 1 : ℕ) : ℚ) + 5) / 2 * (5 / 7) ^ (u + 1) = F u - F (u + 1) := by
  unfold F
  push_cast
  rw [pow_succ]
  ring

/-- one layer of the tail -/
theorem lay_le (T : Finset ℕ) (hT : ∀ t ∈ T, ¬ 2 ∣ t ∧ 1 < t) (u : ℕ) :
    (SumAux.lay T u : ℚ) * w u ≤ (2 * (u : ℚ) + 5) / 2 * (5 / 7) ^ u := by
  have hl : SumAux.lay T u ≤ SumAux.a u := by
    have h3 := SumAux.card_filter_add_one_le T hT u
    have h4 : SumAux.lay T u ≤ (T.filter fun t => μ t ≤ 2 * u).card := by
      apply Finset.card_le_card
      intro t ht
      rw [Finset.mem_filter] at ht ⊢
      exact ⟨ht.1, ht.2.le⟩
    omega
  have hl' : (SumAux.lay T u : ℚ) ≤ (SumAux.a u : ℚ) := by exact_mod_cast hl
  have ha := SumAux.a_le u
  have e : (SumAux.lay T u : ℚ) * w u =
      (2 * (u : ℚ) + 5) / 2 * ((SumAux.lay T u : ℚ) / 4 ^ u) := by
    unfold w
    field_simp
  rw [e]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  calc (SumAux.lay T u : ℚ) / 4 ^ u ≤ (SumAux.a u : ℚ) / 4 ^ u :=
        div_le_div_of_nonneg_right hl' (by positivity)
    _ ≤ (5 / 7) ^ u := ha

theorem tailw (T : Finset ℕ) (hT : ∀ t ∈ T, ¬ 2 ∣ t ∧ 1 < t) (U₀ n : ℕ) :
    partw T (U₀ + n) ≤ Ww U₀ + F U₀ - F (U₀ + n) := by
  induction n with
  | zero =>
    have := partw_le_Ww T hT U₀
    rw [Nat.add_zero]
    linarith
  | succ n ih =>
    have hT' : ∀ t ∈ T, ¬ 2 ∣ t := fun t ht => (hT t ht).1
    rw [← add_assoc, partw_succ T hT' (U₀ + n)]
    have h1 := lay_le T hT (U₀ + n + 1)
    have h2 := F_step (U₀ + n)
    linarith

/-- the bound for the whole weighted sum, with the layers up to `U₀` counted exactly -/
theorem sumw_le (T : Finset ℕ) (hT : ∀ t ∈ T, ¬ 2 ∣ t ∧ 1 < t) (U₀ : ℕ) :
    ∑ t ∈ T, ((μ t : ℚ) + 5) / 2 ^ (μ t + 1) ≤ Ww U₀ + F U₀ := by
  have h := tailw T hT U₀ (T.sup μ)
  have hall : T.filter (fun t => μ t ≤ 2 * (U₀ + T.sup μ)) = T := by
    apply Finset.filter_true_of_mem
    intro t ht
    have : μ t ≤ T.sup μ := Finset.le_sup ht
    omega
  unfold partw at h
  rw [hall] at h
  have hpos := F_nonneg (U₀ + T.sup μ)
  linarith

/-! ### The numbers -/

/-- the weighted layers up to `u = 19`, exactly -/
theorem Ww_19_eq : Ww 19 = 4713118955 / 1073741824 := by
  norm_num [Ww, w, Finset.sum_range_succ, SumAux.a_zero, SumAux.a_1, SumAux.a_2, SumAux.a_3,
    SumAux.a_4, SumAux.a_5, SumAux.a_6, SumAux.a_7, SumAux.a_8, SumAux.a_9, SumAux.a_10,
    SumAux.a_11, SumAux.a_12, SumAux.a_13, SumAux.a_14, SumAux.a_15, SumAux.a_16, SumAux.a_17,
    SumAux.a_18, SumAux.a_19]

/-- the layers up to `u = 19` and the tail beyond them -/
theorem Ww_19 : Ww 19 + F 19 < 5 := by
  rw [Ww_19_eq]
  norm_num [F]

end RootSumAux

/-- **The weighted sum.**  For a finite set `T` of odd numbers greater than `1`, the sum of
`(μ t + 5) / 2^(μ t + 1)` over `t ∈ T` is at most `5`. -/
theorem sum_weight_le (T : Finset ℕ) (hT : ∀ t ∈ T, ¬ 2 ∣ t ∧ 1 < t) :
    ∑ t ∈ T, ((μ t : ℚ) + 5) / 2 ^ (μ t + 1) ≤ 5 := by
  have h := RootSumAux.sumw_le T hT 19
  have hnum := RootSumAux.Ww_19
  linarith

end Pnq
