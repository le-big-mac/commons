/-
"Sharing never helps", file O: the bad pairs of the first kind have addresses (the paper's Lemma 5 (β): "choose an
edge {p, q} ⊆ Y, put s := min(Y ∖ {p, q}) and Y_0 := {p, q, s}").
Prover's auxiliary lemmas: in `namespace Share.AuxO` below.
-/
import Pnq.ShareL
import Pnq.ShareN

namespace Share

namespace AuxO

end AuxO

/-- The pairs `M ⊆ Y ⊆ V` with `Y` not independent weigh at most the address sum of the first kind: every such
`Y` that carries a relation is `T ∪ Z` for a 3-set `T ⊆ Y` that is not independent, a member `s` of `T`, and a
set `Z` of members of `V` above `s` outside `T`. -/
theorem XB1_cover (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    XYM (fun Y _ => ¬ Indep adj Y) V ≤ addr1 adj V := by
  sorry

end Share
