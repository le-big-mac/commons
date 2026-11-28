/-
"Sharing never helps", file S: the number of sign patterns at which two sets have equal values (the paper's
Lemma 4: "the signs e on M with this property correspond one to one to the signs η with sum 0").
No system and no property of the numbers is used.
Prover's auxiliary lemmas: in `namespace Share.AuxS` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxS

end AuxS

/-- Give the members of `P` the sign `+` and all other numbers the sign `-`.  The subsets `P` of `T ∪ T'` at which
`T` and `T'` have equal values are `2 ^ (#(T ∪ T') - #(T ∆ T')) * rel (T ∆ T')` in number. -/
theorem sign_count (T T' : Finset ℕ) :
    ((T ∪ T').powerset.filter (fun P => sval (fun p => some (decide (p ∈ P))) T =
        sval (fun p => some (decide (p ∈ P))) T')).card =
      2 ^ ((T ∪ T').card - (symmDiff T T').card) * rel (symmDiff T T') := by
  sorry

end Share
