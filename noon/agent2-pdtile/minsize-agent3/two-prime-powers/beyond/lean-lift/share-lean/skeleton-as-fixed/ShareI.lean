/-
"Sharing never helps", file I: two probabilities in the family (the paper's Lemma 4, for one pair of sets).
Prover's auxiliary lemmas: in `namespace Share.AuxI` below.
-/
import Pnq.ShareA
import Pnq.ShareB
import Pnq.ShareL
import Pnq.ShareS

namespace Share

namespace AuxI

end AuxI

/-- In the family, the number of signings at which every member of `T` is flat is `2 ^ (elements) * wtS T`. -/
theorem fam_flat (V : Finset ℕ) (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) {T : Finset ℕ} (hT : T ⊆ V) :
    (((Finset.univ : Finset (FamE V → Bool)).filter
        (fun ε => ∀ p ∈ T, st (famA V) ε p ≠ none)).card : ℚ) =
      2 ^ Fintype.card (FamE V) * wtS T := by
  sorry

/-- In the family, the number of signings at which every member of `T ∪ T'` is flat and `T`, `T'` have equal
values is `2 ^ (elements) * wtS (T ∪ T') * rel (T ∆ T') / 2 ^ #(T ∆ T')`. -/
theorem fam_pair (V : Finset ℕ) (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) {T T' : Finset ℕ} (hT : T ⊆ V)
    (hT' : T' ⊆ V) :
    (((Finset.univ : Finset (FamE V → Bool)).filter
        (fun ε => (∀ p ∈ T ∪ T', st (famA V) ε p ≠ none) ∧
          sval (st (famA V) ε) T = sval (st (famA V) ε) T')).card : ℚ) =
      2 ^ Fintype.card (FamE V) * wtS (T ∪ T') * (rel (symmDiff T T') : ℚ) /
        2 ^ (symmDiff T T').card := by
  sorry

end Share
