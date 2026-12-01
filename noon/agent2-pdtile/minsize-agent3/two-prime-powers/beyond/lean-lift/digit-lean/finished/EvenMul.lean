/-
Where a signing is bad, and multiples of the exponents (30 November 2026): one statement about `BadAt` of
`Pnq/SignDefs.lean`.  For elements with exponents `e : ι → ℕ` and a signing `ε`, `BadAt e ε d` says that the
cyclotomic polynomial `Φ_d` divides the signed mask `∑ k, sg (ε k) X ^ e k`.  With all exponents multiplied by `m`,
a signing is bad at `d` exactly when, with the exponents as they were, it is bad at `d / gcd d m` (`m ≥ 1`, `d ≥ 1`).
(Statement fixed before any Lean proof of it.)
-/
import Pnq.EvenWhole

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

/- Lemmas for the proof of `badAt_mul_left_iff`, in the namespace `Pnq.EvenMulAux`. -/

namespace EvenMulAux

/-- the value of the signed mask at `z`, as a sum -/
theorem aeval_P (e : ι → ℕ) (ε : ι → Bool) (z : ℂ) :
    Polynomial.aeval z (P e ε) = ∑ k, (sg (ε k) : ℂ) * z ^ e k := by
  unfold P
  rw [map_sum]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [map_mul, Polynomial.aeval_C, map_pow, Polynomial.aeval_X, eq_intCast]

/-- the signed mask with all exponents multiplied by `m`, at `z`, is the signed mask at `z ^ m` -/
theorem aeval_P_mul (e : ι → ℕ) (ε : ι → Bool) (m : ℕ) (z : ℂ) :
    Polynomial.aeval z (P (fun k => m * e k) ε) = Polynomial.aeval (z ^ m) (P e ε) := by
  rw [aeval_P, aeval_P]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [pow_mul]

/-- the `m`-th power (`m ≥ 1`) of a root of unity of order `d` has order `d / gcd d m` -/
theorem isPrimitiveRoot_pow {z : ℂ} {d m : ℕ} (hm : 0 < m) (hz : IsPrimitiveRoot z d) :
    IsPrimitiveRoot (z ^ m) (d / Nat.gcd d m) := by
  have h : orderOf z = d := hz.eq_orderOf.symm
  rw [IsPrimitiveRoot.iff_orderOf, orderOf_pow' z hm.ne', h]

/-- bad at `n ≥ 1` is: the signed mask is `0` at a given root of unity of order `n` -/
theorem badAt_iff_aeval (e : ι → ℕ) (ε : ι → Bool) {n : ℕ} (hn : 0 < n) {z : ℂ}
    (hz : IsPrimitiveRoot z n) : BadAt e ε n ↔ Polynomial.aeval z (P e ε) = 0 :=
  ⟨fun h => SliceAux.aeval_eq_zero_of_badAt e ε hn h hz,
    fun h => Lift.TwoAux.cyclotomic_dvd_of_aeval_eq_zero _ hn hz h⟩

end EvenMulAux

/-- **Multiples.**  `m ≥ 1`, `d ≥ 1`.  With all exponents multiplied by `m`, a signing is bad at `d` exactly when,
with the exponents as they were, it is bad at `d / gcd d m`. -/
theorem badAt_mul_left_iff (e : ι → ℕ) (ε : ι → Bool) {m d : ℕ} (hm : 0 < m) (hd : 0 < d) :
    BadAt (fun k => m * e k) ε d ↔ BadAt e ε (d / Nat.gcd d m) := by
  have hz : IsPrimitiveRoot (WholeAux.eta d) d := WholeAux.eta_isPrimitiveRoot hd.ne'
  have hq : 0 < d / Nat.gcd d m :=
    Nat.div_pos (Nat.le_of_dvd hd (Nat.gcd_dvd_left d m)) (Nat.gcd_pos_of_pos_left m hd)
  rw [EvenMulAux.badAt_iff_aeval _ ε hd hz,
    EvenMulAux.badAt_iff_aeval e ε hq (EvenMulAux.isPrimitiveRoot_pow hm hz), EvenMulAux.aeval_P_mul]

end Pnq
