/-
"Sharing never helps", file P: the bad pairs of the second kind have addresses (the paper's Lemma 5 (γ): "fix
w, y, y′ as in (B2), s := min(Y ∖ {y, y′})").
Prover's auxiliary lemmas: in `namespace Share.AuxP` below.
-/
import Pnq.ShareL
import Pnq.ShareN

namespace Share

namespace AuxP

end AuxP

/-- The pairs `M ⊆ Y ⊆ V` of the second kind weigh at most the address sum of the second kind: such a pair with a
relation on `M` has `w`, `y`, `y'` as in `Bad2`, and with `s` the least member of `Y` other than `y`, `y'`, the
set `Y` is `{y, y', s} ∪ Z` for a set `Z` of members of `V` above `s` other than `y`, `y'`. -/
theorem XB2_cover (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    XYM (Bad2 adj V) V ≤ addr2 adj V := by
  sorry

end Share
