/-
"Sharing never helps", file K: from pairs of sets to (union, symmetric difference) (the paper's Lemma 4, the
count of the splits).  No property of the numbers is used.
Prover's auxiliary lemmas: in `namespace Share.AuxK` below.
-/
import Pnq.ShareL

namespace Share

namespace AuxK

end AuxK

/-- The sum over the ordered pairs of different odd sets is at most half the sum over (union, difference):
a pair `M ⊆ Y` with `M` nonempty is the (union, symmetric difference) of at most `2 ^ (#M - 1)` ordered pairs
of odd sets. -/
theorem Xpairs_le (Q : Finset ℕ → Finset ℕ → Prop) [∀ Y M, Decidable (Q Y M)] (V : Finset ℕ) :
    Xpairs Q V ≤ XYM Q V / 2 := by
  sorry

end Share
