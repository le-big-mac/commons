/-
"Sharing never helps", file M: the count of relations (the paper's Lemma 5 (α), with cruder constants).
Prover's auxiliary lemmas: in `namespace Share.AuxM` below.
-/
import Pnq.ShareL
import Pnq.ShareT

namespace Share

namespace AuxM

end AuxM

/-- For three different odd numbers `R` and a set `W` of odd numbers from 5 on, disjoint from `R`: the relations
on the nonempty subsets `M` of `R ∪ W`, each weighted by the weight of `M \ R`, weigh at most `145/192`. -/
theorem relw_le {R W : Finset ℕ} (hRc : R.card = 3) (hR : ∀ p ∈ R, Odd p ∧ 3 ≤ p)
    (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) (hd : Disjoint R W) : relw R W ≤ 145 / 192 := by
  sorry

end Share
