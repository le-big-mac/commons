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

/-- **The weighted sum.**  For a finite set `T` of odd numbers greater than `1`, the sum of
`(μ t + 5) / 2^(μ t + 1)` over `t ∈ T` is at most `5`. -/
theorem sum_weight_le (T : Finset ℕ) (hT : ∀ t ∈ T, ¬ 2 ∣ t ∧ 1 < t) :
    ∑ t ∈ T, ((μ t : ℚ) + 5) / 2 ^ (μ t + 1) ≤ 5 := by
  sorry

end Pnq
