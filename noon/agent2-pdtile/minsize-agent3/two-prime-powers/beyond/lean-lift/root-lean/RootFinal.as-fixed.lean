/-
The order `1/√m` for the share of bad signings, last file.  `m` elements with exponents `e`; a
signing is bad at `d` if the cyclotomic polynomial `Φ_d` divides its signed mask (`BadAt`, from
`Pnq/SignDefs.lean`).  For an odd `n` the signings that are bad at some divisor of `n` number at most
`6 · 2^m / √m`, and for every `n ≥ 1` at most `12 · 2^m / √m`; stated without roots:
`(number)^2 · m ≤ 36 · 4^m` and `(number)^2 · m ≤ 144 · 4^m`.
(Statements fixed on 28 November 2026, before any Lean proof of them.  "Twice", from odd `n` to every
`n`, is `card_exists_badAt_le` of `Pnq/EvenWhole.lean`.)
-/
import Mathlib
import Pnq.RootOne
import Pnq.RootSum
import Pnq.EvenWhole

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

open Classical in
/-- **The order `1/√m`, odd modulus.**  For an odd `n`: the square of the number of signings that are
bad at some divisor of `n`, times the number `m` of elements, is at most `36 · 4^m`. -/
theorem card_exists_badAt_sq_mul_le_of_odd (e : ι → ℕ) {n : ℕ} (hn : ¬ 2 ∣ n) :
    (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n ∧ BadAt e ε d).card ^ 2 * Fintype.card ι ≤
      36 * 4 ^ Fintype.card ι := by
  sorry

open Classical in
/-- **The order `1/√m`, every modulus.**  For every `n ≥ 1`: the square of the number of signings
that are bad at some divisor of `n`, times the number `m` of elements, is at most `144 · 4^m`. -/
theorem card_exists_badAt_sq_mul_le (e : ι → ℕ) {n : ℕ} (hn : n ≠ 0) :
    (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n ∧ BadAt e ε d).card ^ 2 * Fintype.card ι ≤
      144 * 4 ^ Fintype.card ι := by
  sorry

end Pnq
