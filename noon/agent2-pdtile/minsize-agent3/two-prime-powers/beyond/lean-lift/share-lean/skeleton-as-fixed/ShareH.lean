/-
"Sharing never helps", file H: the sets that are not independent (the paper's Lemma 3, the part outside the
independent sets).  No property of the graph is used.
Prover's auxiliary lemmas: in `namespace Share.AuxH` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxH

end AuxH

/-- At every state: twice (the number of values of the independent sets plus the number of odd flat sets that
are not independent) is at most twice the number of values of all sets plus the number of ordered bad coinciding
pairs with a member that is not independent. -/
theorem nonindep_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool) :
    2 * (svals s (indepSets adj V)).card +
        2 * (V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).card ≤
      2 * (svals s V.powerset).card +
        ((badPairs adj V s).filter (fun P => ¬ (Indep adj P.1 ∧ Indep adj P.2))).card := by
  sorry

end Share
