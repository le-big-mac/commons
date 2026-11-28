/-
The order `1/√m` for the share of bad signings, first file: a bound for the middle binomial
coefficient, `C(s, ⌊s/2⌋)^2 · (s + 1) ≤ 4^s`.
(Statement fixed on 28 November 2026, before any Lean proof of it.)
-/
import Mathlib

namespace Pnq

namespace RootBinomAux

/-- The even case, for the central binomial coefficient: `C(2k, k)^2 · (2k + 1) ≤ 16^k`.
Induction on `k` with `(k + 1) · C(2k+2, k+1) = 2 (2k + 1) · C(2k, k)`. -/
theorem centralBinom_sq_mul_le (k : ℕ) : Nat.centralBinom k ^ 2 * (2 * k + 1) ≤ 16 ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h : (k + 1) * Nat.centralBinom (k + 1) = 2 * (2 * k + 1) * Nat.centralBinom k :=
      Nat.succ_mul_centralBinom_succ k
    have hpos : 0 < (k + 1) ^ 2 := by positivity
    have hq : 4 * (2 * k + 1) * (2 * k + 3) ≤ 16 * (k + 1) ^ 2 := by nlinarith
    refine Nat.le_of_mul_le_mul_left ?_ hpos
    calc (k + 1) ^ 2 * (Nat.centralBinom (k + 1) ^ 2 * (2 * (k + 1) + 1))
        = ((k + 1) * Nat.centralBinom (k + 1)) ^ 2 * (2 * k + 3) := by ring
      _ = (2 * (2 * k + 1) * Nat.centralBinom k) ^ 2 * (2 * k + 3) := by rw [h]
      _ = 4 * (2 * k + 1) * (2 * k + 3) * (Nat.centralBinom k ^ 2 * (2 * k + 1)) := by ring
      _ ≤ 4 * (2 * k + 1) * (2 * k + 3) * 16 ^ k := Nat.mul_le_mul_left _ ih
      _ ≤ 16 * (k + 1) ^ 2 * 16 ^ k := Nat.mul_le_mul_right _ hq
      _ = (k + 1) ^ 2 * 16 ^ (k + 1) := by ring

/-- `C(2k+2, k+1) = 2 · C(2k+1, k)`: Pascal's rule and the symmetry of the middle pair. -/
theorem centralBinom_succ_eq (k : ℕ) :
    Nat.centralBinom (k + 1) = 2 * (2 * k + 1).choose k := by
  have h1 : 2 * (k + 1) = 2 * k + 1 + 1 := by ring
  rw [Nat.centralBinom_eq_two_mul_choose, h1, Nat.choose_succ_succ' (2 * k + 1) k,
    Nat.choose_symm_half]
  ring

end RootBinomAux

/-- **The middle binomial coefficient.**  `C(s, ⌊s/2⌋)^2 · (s + 1) ≤ 4^s` for every `s`. -/
theorem choose_half_sq_mul_le (s : ℕ) : (s.choose (s / 2)) ^ 2 * (s + 1) ≤ 4 ^ s := by
  rcases Nat.even_or_odd' s with ⟨k, rfl | rfl⟩
  · -- `s = 2k`
    have h2 : 2 * k / 2 = k := by omega
    have h := RootBinomAux.centralBinom_sq_mul_le k
    rw [Nat.centralBinom_eq_two_mul_choose] at h
    rw [h2]
    calc (2 * k).choose k ^ 2 * (2 * k + 1) ≤ 16 ^ k := h
      _ = 4 ^ (2 * k) := by rw [pow_mul]; norm_num
  · -- `s = 2k + 1`
    have h2 : (2 * k + 1) / 2 = k := by omega
    have h := RootBinomAux.centralBinom_sq_mul_le (k + 1)
    rw [RootBinomAux.centralBinom_succ_eq] at h
    rw [h2]
    have h4 : 0 < 4 := by norm_num
    refine Nat.le_of_mul_le_mul_left ?_ h4
    calc 4 * ((2 * k + 1).choose k ^ 2 * (2 * k + 1 + 1))
        = (2 * (2 * k + 1).choose k) ^ 2 * (2 * k + 2) := by ring
      _ ≤ (2 * (2 * k + 1).choose k) ^ 2 * (2 * (k + 1) + 1) :=
          Nat.mul_le_mul_left _ (by omega)
      _ ≤ 16 ^ (k + 1) := h
      _ = 4 * 4 ^ (2 * k + 1) := by
          have h5 : 2 * (k + 1) = 2 * k + 1 + 1 := by ring
          rw [show (16 : ℕ) = 4 ^ 2 by norm_num, ← pow_mul, h5, pow_succ]
          ring

end Pnq
