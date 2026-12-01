/-
Where a signing is bad, and multiples of the exponents (30 November 2026): one statement about `BadAt` of
`Pnq/SignDefs.lean`.  For elements with exponents `e : ι → ℕ` and a signing `ε`, `BadAt e ε d` says that the
cyclotomic polynomial `Φ_d` divides the signed mask `∑ k, sg (ε k) X ^ e k`.  With all exponents multiplied by `m`,
a signing is bad at `d` exactly when, with the exponents as they were, it is bad at `d / gcd d m` (`m ≥ 1`, `d ≥ 1`).
(Statement fixed before any Lean proof of it.)
-/
import Pnq.SignDefs

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

/-- **Multiples.**  `m ≥ 1`, `d ≥ 1`.  With all exponents multiplied by `m`, a signing is bad at `d` exactly when,
with the exponents as they were, it is bad at `d / gcd d m`. -/
theorem badAt_mul_left_iff (e : ι → ℕ) (ε : ι → Bool) {m d : ℕ} (hm : 0 < m) (hd : 0 < d) :
    BadAt (fun k => m * e k) ε d ↔ BadAt e ε (d / Nat.gcd d m) := by
  sorry

end Pnq
