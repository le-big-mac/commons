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

/-- **Exponents modulo `d`.**  If the exponents `e` and `e'` agree modulo `d`, element by element, then a signing is
bad at `d` for the one exactly when it is bad at `d` for the other. -/
theorem badAt_congr {e e' : ι → ℕ} {d : ℕ} (h : ∀ k, e k % d = e' k % d) (ε : ι → Bool) :
    BadAt e ε d ↔ BadAt e' ε d := by
  sorry

/-- **Shift.**  Adding one number `c` to all exponents does not change whether a signing is bad at `d`. -/
theorem badAt_add_left_iff (e : ι → ℕ) (ε : ι → Bool) (c d : ℕ) :
    BadAt (fun k => c + e k) ε d ↔ BadAt e ε d := by
  sorry

end Pnq
