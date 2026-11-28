/-
"Sharing never helps", file J: the family's sums over all signings of the number of odd flat sets that are not
independent, and of the number of bad coinciding pairs (the paper's W_non and Lemma 4, summed).
Prover's auxiliary lemmas: in `namespace Share.AuxJ` below.
-/
import Pnq.ShareA
import Pnq.ShareI

namespace Share

namespace AuxJ

end AuxJ

/-- The family's sum of the number of odd flat sets that are not independent is `2 ^ (elements) * Wnon`. -/
theorem fam_sum_nonindep (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    (∑ ε : FamE V → Bool,
        ((V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat (st (famA V) ε) T)).card : ℚ)) =
      2 ^ Fintype.card (FamE V) * Wnon adj V := by
  sorry

/-- The family's sum of the number of ordered bad coinciding pairs is `2 ^ (elements) * Xpairs`. -/
theorem fam_sum_bad (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    (∑ ε : FamE V → Bool, ((badPairs adj V (st (famA V) ε)).card : ℚ)) =
      2 ^ Fintype.card (FamE V) * Xpairs (Bad adj V) V := by
  sorry

end Share
