import Pnq.EvenMinusWhole
/-! Audit of the evening of 30 November: small facts about `flipOdd` and about the sets in U⁻ and Corollary U⁻,
proved here without `sorry` (none of them uses the two statements under audit). -/
open Pnq

-- `flipOdd` evaluated
#eval (List.finRange 6).map (flipOdd (![0, 1, 2, 3, 1000001, 14] : Fin 6 → ℕ) (fun _ => true))
#eval (List.finRange 6).map (flipOdd (![0, 1, 2, 3, 1000001, 14] : Fin 6 → ℕ) ![true, false, false, true, false, false])
#eval (List.finRange 3).map (flipOdd (![2, 4, 6] : Fin 3 → ℕ) ![true, false, true])
#eval (List.finRange 3).map (flipOdd (![1, 3, 5] : Fin 3 → ℕ) ![true, false, true])
example : flipOdd (![0, 1, 2, 3] : Fin 4 → ℕ) ![true, true, false, false] = ![true, false, false, true] := by decide
example : flipOdd (![7, 15] : Fin 2 → ℕ) ![true, false] = ![false, true] := by decide
example : flipOdd (![8, 16] : Fin 2 → ℕ) ![true, false] = ![true, false] := by decide

section
variable {ι : Type*} [Fintype ι]

/-- `flipOdd e` is the reflection of level `0` of part T (`TwiceAux.tau e 0`) -/
theorem flipOdd_eq_tau (e : ι → ℕ) (ε : ι → Bool) : flipOdd e ε = TwiceAux.tau e 0 ε := by
  funext k
  unfold flipOdd TwiceAux.tau
  have h : (e k % 2 = 1) ↔ (2 ^ 0 ≤ e k % 2 ^ (0 + 1)) := by
    norm_num
    omega
  by_cases h1 : e k % 2 = 1
  · rw [ite_eq_left h1, ite_eq_left (h.mp h1)]
  · rw [ite_eq_right h1, ite_eq_right (fun h2 => h1 (h.mpr h2))]

/-- `flipOdd e` is an involution -/
theorem flipOdd_flipOdd (e : ι → ℕ) (ε : ι → Bool) : flipOdd e (flipOdd e ε) = ε := by
  rw [flipOdd_eq_tau, flipOdd_eq_tau, TwiceAux.tau_tau]

/-- all exponents even: `flipOdd e ε = ε` -/
theorem flipOdd_of_even (e : ι → ℕ) (ε : ι → Bool) (h : ∀ k, e k % 2 = 0) : flipOdd e ε = ε := by
  funext k
  unfold flipOdd
  rw [ite_eq_right (by rw [h k]; omega)]

/-- all exponents odd: `flipOdd e ε` is the negated signing -/
theorem flipOdd_of_odd (e : ι → ℕ) (ε : ι → Bool) (h : ∀ k, e k % 2 = 1) : flipOdd e ε = fun k => !ε k := by
  funext k
  unfold flipOdd
  rw [ite_eq_left (h k)]

/-- the signed mask of `flipOdd e ε` is the signed mask of `ε` with `-X` put for `X`: `flipOdd` IS the twist by the
parity of the exponents -/
theorem P_flipOdd (e : ι → ℕ) (ε : ι → Bool) :
    P e (flipOdd e ε) = (P e ε).comp (-Polynomial.X) := by
  unfold P
  simp only [Polynomial.comp, Polynomial.eval₂_finsetSum, Polynomial.eval₂_mul, Polynomial.eval₂_C,
    Polynomial.eval₂_pow, Polynomial.eval₂_X]
  refine Finset.sum_congr rfl fun k _ => ?_
  unfold flipOdd
  rcases Nat.even_or_odd (e k) with h | h
  · have h1 : ¬ e k % 2 = 1 := by
      have := Nat.even_iff.mp h
      omega
    rw [ite_eq_right h1, h.neg_pow]
  · have h1 : e k % 2 = 1 := Nat.odd_iff.mp h
    rw [ite_eq_left h1, h.neg_pow, TwiceAux.sg_not]
    simp

variable {V : Type*} [AddCommGroup V]

/-- the last set of U⁻ lies in the second one, with one and the same `c`: if both classes modulo `2` have signed
sum `0` for the values `val`, then level `0` and level `1` are bad for `val` (any group `V`) -/
theorem levelBad_zero_one_of_csum (pos : ι → ℕ) (val : ι → V) (ε : ι → Bool)
    (h0 : csum pos val ε 2 0 = 0) (h1 : csum pos val ε 2 1 = 0) :
    levelBad pos val ε 0 ∧ levelBad pos val ε 1 := by
  constructor
  · rw [levelBad_zero, ← TwiceAux.csum_one pos val ε]
    have := TwiceAux.csum_split pos val ε 0 0 (by norm_num)
    norm_num at this
    rw [this, h0, h1, add_zero]
  · rw [levelBad_succ]
    intro r hr
    have hr0 : r = 0 := by
      norm_num at hr
      exact hr
    subst hr0
    norm_num
    rw [h0, h1]

/-- level `1` is bad for `ε` exactly when level `0` is bad for `flipOdd pos ε` (any group) -/
theorem levelBad_one_iff_flipOdd (pos : ι → ℕ) (val : ι → V) (ε : ι → Bool) :
    levelBad pos val ε 1 ↔ levelBad pos val (flipOdd pos ε) 0 := by
  rw [flipOdd_eq_tau, ← TwiceAux.mem_F_zero]
  exact TwiceAux.levelBad_succ_iff pos val ε 0

end
#print axioms flipOdd_eq_tau
#print axioms flipOdd_flipOdd
#print axioms P_flipOdd
#print axioms levelBad_zero_one_of_csum
#print axioms levelBad_one_iff_flipOdd
