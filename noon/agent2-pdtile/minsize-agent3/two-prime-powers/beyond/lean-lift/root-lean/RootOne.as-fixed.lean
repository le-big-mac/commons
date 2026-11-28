/-
The order `1/√m` for the share of bad signings, third file: one divisor of `D*`.
For `d ∈ D*` (the divisors `d > 1` of `n` all of whose prime levels are live), with `d♭` its flat
pattern and `μ` as in `Pnq/SignDefs.lean`:  `(number of signings bad at d)^2 · m · 4^(μ(d♭) - 1) ≤
(μ(d♭) + 1) · 4^m`, that is, a share of at most `2 √(μ + 1) / (2^μ √m)`.
(Statement fixed on 28 November 2026, before any Lean proof of it.  `Dstar`, `flat` are from
`Pnq/SignAll.lean`.)
-/
import Mathlib
import Pnq.SignAll
import Pnq.RootBinom
import Pnq.RootPieces

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

/-- **One divisor of `D*`.**  For `d ∈ D*`: the square of the number of signings that are bad at `d`,
times `m`, times `4^(μ(d♭) - 1)`, is at most `(μ(d♭) + 1) · 4^m`. -/
theorem card_badSet_sq_mul_le {e : ι → ℕ} {n d : ℕ} (hd : d ∈ AllAux.Dstar e n) :
    (badSet e d).card ^ 2 * Fintype.card ι * 4 ^ (μ (AllAux.flat e d) - 1) ≤
      (μ (AllAux.flat e d) + 1) * 4 ^ Fintype.card ι := by
  sorry

end Pnq
