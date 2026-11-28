/-
"Sharing never helps", file F: the number of values of the independent sets is at most the sum of the local
counts (the paper's Lemma 1 (a), (c), in the form used here).
Prover's auxiliary lemmas: in `namespace Share.AuxF` below.
-/
import Pnq.ShareD
import Pnq.ShareE

namespace Share

namespace AuxF

end AuxF

/-- At every state, the number of different values of the odd flat independent subsets of `V` is at most
`Psi`, the sum over the maximal independent sets `U` of the number of values of subsets of `U` that are not
values of old subsets of `U`. -/
theorem svals_indep_card_le_Psi (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) (V : Finset ℕ)
    (s : ℕ → Option Bool) : (svals s (indepSets adj V)).card ≤ Psi adj V s := by
  sorry

end Share
