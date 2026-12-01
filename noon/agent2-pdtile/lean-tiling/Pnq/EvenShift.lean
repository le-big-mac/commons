/-
Where a signing is bad, and the exponents (30 November 2026): two statements about `BadAt` of `Pnq/SignDefs.lean`.
For elements with exponents `e : ι → ℕ` and a signing `ε`, `BadAt e ε d` says that the cyclotomic polynomial `Φ_d`
divides the signed mask `∑ k, sg (ε k) X ^ e k`.
  1. Whether a signing is bad at `d` depends only on the exponents modulo `d`.
  2. Adding one number to all exponents changes nothing.
(A third, on multiplying all exponents by one number, is in `Pnq/EvenMul.lean`.)
(Statements fixed before any Lean proof of them.)
-/
import Pnq.SignDefs

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

namespace ShiftAux

/-- `Φ_d` divides `X ^ a - X ^ (a % d)` (for `d = 0` the difference is `0`) -/
theorem cyclotomic_dvd_X_pow_sub_X_pow_mod (d a : ℕ) :
    Polynomial.cyclotomic d ℤ ∣ (Polynomial.X ^ a - Polynomial.X ^ (a % d) : Polynomial ℤ) := by
  have h1 : Polynomial.cyclotomic d ℤ ∣ (Polynomial.X ^ d - 1 : Polynomial ℤ) :=
    Polynomial.cyclotomic.dvd_X_pow_sub_one d ℤ
  have h2 : (Polynomial.X ^ d - 1 : Polynomial ℤ) ∣ (Polynomial.X ^ d) ^ (a / d) - 1 := by
    simpa using sub_dvd_pow_sub_pow (Polynomial.X ^ d : Polynomial ℤ) 1 (a / d)
  have h3 : (Polynomial.X ^ a : Polynomial ℤ)
      = Polynomial.X ^ (a % d) * (Polynomial.X ^ d) ^ (a / d) := by
    rw [← pow_mul, ← pow_add, Nat.mod_add_div]
  have h4 : (Polynomial.X ^ a - Polynomial.X ^ (a % d) : Polynomial ℤ)
      = Polynomial.X ^ (a % d) * ((Polynomial.X ^ d) ^ (a / d) - 1) := by
    rw [h3]; ring
  rw [h4]
  exact Dvd.dvd.mul_left (h1.trans h2) _

/-- `Φ_d` divides the difference of the signed mask and the signed mask with the exponents reduced modulo `d` -/
theorem cyclotomic_dvd_P_sub_P_mod (e : ι → ℕ) (ε : ι → Bool) (d : ℕ) :
    Polynomial.cyclotomic d ℤ ∣ P e ε - P (fun k => e k % d) ε := by
  unfold P
  rw [← Finset.sum_sub_distrib]
  refine Finset.dvd_sum fun k _ => ?_
  rw [← mul_sub]
  exact Dvd.dvd.mul_left (cyclotomic_dvd_X_pow_sub_X_pow_mod d (e k)) _

/-- bad at `d` exactly when bad at `d` with the exponents reduced modulo `d` -/
theorem badAt_mod_iff (e : ι → ℕ) (ε : ι → Bool) (d : ℕ) :
    BadAt e ε d ↔ BadAt (fun k => e k % d) ε d :=
  dvd_iff_dvd_of_dvd_sub (cyclotomic_dvd_P_sub_P_mod e ε d)

/-- the signed mask of the shifted exponents is `X ^ c` times the signed mask -/
theorem P_add_left (e : ι → ℕ) (ε : ι → Bool) (c : ℕ) :
    P (fun k => c + e k) ε = Polynomial.X ^ c * P e ε := by
  unfold P
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [pow_add]; ring

/-- `Φ_d` and `X ^ c` are coprime in `ℤ[X]` (for `d = 0`, `Φ_0 = 1`) -/
theorem isCoprime_cyclotomic_X_pow (d c : ℕ) :
    IsCoprime (Polynomial.cyclotomic d ℤ) (Polynomial.X ^ c : Polynomial ℤ) := by
  rcases Nat.eq_zero_or_pos d with hd | hd
  · rw [hd, Polynomial.cyclotomic_zero]
    exact isCoprime_one_left
  · obtain ⟨q, hq⟩ := Polynomial.cyclotomic.dvd_X_pow_sub_one d ℤ
    have hX : (Polynomial.X : Polynomial ℤ) ^ d = Polynomial.X ^ (d - 1) * Polynomial.X := by
      rw [← pow_succ, Nat.sub_add_cancel hd]
    have h1 : IsCoprime (Polynomial.cyclotomic d ℤ) (Polynomial.X : Polynomial ℤ) :=
      ⟨-q, Polynomial.X ^ (d - 1), by linear_combination hq - hX⟩
    exact h1.pow_right

end ShiftAux

/-- **Exponents modulo `d`.**  If the exponents `e` and `e'` agree modulo `d`, element by element, then a signing is
bad at `d` for the one exactly when it is bad at `d` for the other. -/
theorem badAt_congr {e e' : ι → ℕ} {d : ℕ} (h : ∀ k, e k % d = e' k % d) (ε : ι → Bool) :
    BadAt e ε d ↔ BadAt e' ε d := by
  rw [ShiftAux.badAt_mod_iff e ε d, ShiftAux.badAt_mod_iff e' ε d]
  have hfun : (fun k => e k % d) = (fun k => e' k % d) := funext h
  rw [hfun]

/-- **Shift.**  Adding one number `c` to all exponents does not change whether a signing is bad at `d`. -/
theorem badAt_add_left_iff (e : ι → ℕ) (ε : ι → Bool) (c d : ℕ) :
    BadAt (fun k => c + e k) ε d ↔ BadAt e ε d := by
  unfold BadAt
  rw [ShiftAux.P_add_left e ε c]
  exact ⟨fun hdvd => (ShiftAux.isCoprime_cyclotomic_X_pow d c).dvd_of_dvd_mul_left hdvd,
    fun hdvd => Dvd.dvd.mul_left hdvd _⟩

end Pnq
