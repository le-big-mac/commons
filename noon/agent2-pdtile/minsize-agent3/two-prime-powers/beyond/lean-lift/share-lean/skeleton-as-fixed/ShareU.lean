/-
"Sharing never helps", file U: the two address sums are bounded by the weight of the 3-sets that are not
independent (the paper's Lemma 5 (β), (γ), the last lines: "a 3-set with an edge has at most three addresses",
"the sum over y′ ... ≤ 1/3").
Prover's auxiliary lemmas: in `namespace Share.AuxU` below.
-/
import Pnq.ShareL
import Pnq.ShareN

namespace Share

namespace AuxU

end AuxU

/-- The address sum of the first kind is at most `87/32` (`= 3 * 29/32`) times `W3`. -/
theorem addr1_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) : addr1 adj V ≤ 87 / 32 * W3 adj V := by
  sorry

/-- The address sum of the second kind is at most `29/32` (`= 3 * 1/3 * 29/32`) times `W3`. -/
theorem addr2_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) : addr2 adj V ≤ 29 / 32 * W3 adj V := by
  sorry

end Share
