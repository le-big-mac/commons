/-
The order `1/√m` for the share of bad signings, first file: a bound for the middle binomial
coefficient, `C(s, ⌊s/2⌋)^2 · (s + 1) ≤ 4^s`.
(Statement fixed on 28 November 2026, before any Lean proof of it.)
-/
import Mathlib

namespace Pnq

/-- **The middle binomial coefficient.**  `C(s, ⌊s/2⌋)^2 · (s + 1) ≤ 4^s` for every `s`. -/
theorem choose_half_sq_mul_le (s : ℕ) : (s.choose (s / 2)) ^ 2 * (s + 1) ≤ 4 ^ s := by
  sorry

end Pnq
