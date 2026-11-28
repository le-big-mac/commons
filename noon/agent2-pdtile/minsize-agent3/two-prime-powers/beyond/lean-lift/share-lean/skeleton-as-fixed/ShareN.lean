/-
"Sharing never helps", file N: the core sum (the paper's Lemma 5 (β), the sum over the supersets).
Prover's auxiliary lemmas: in `namespace Share.AuxN` below.
-/
import Pnq.ShareL
import Pnq.ShareM

namespace Share

namespace AuxN

end AuxN

/-- For three different odd numbers `R` and a set `W` of odd numbers from 5 on, disjoint from `R`:
the sum over `Z ⊆ W` of the weight of `Z` times the number of relations on nonempty subsets of `R ∪ Z` is at
most `29/32` (`= 6/5 * 145/192`). -/
theorem coreSum_le {R W : Finset ℕ} (hRc : R.card = 3) (hR : ∀ p ∈ R, Odd p ∧ 3 ≤ p)
    (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) (hd : Disjoint R W) : coreSum R W ≤ 29 / 32 := by
  sorry

end Share
