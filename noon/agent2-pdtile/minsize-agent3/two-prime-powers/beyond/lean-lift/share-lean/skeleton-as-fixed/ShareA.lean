/-
"Sharing never helps", file A: the bridge between the fixed definitions (`ShareDefs`) and the auxiliary ones
(`ShareAux`), and the sets of the family.  All of it is unfolding of definitions.
Prover's auxiliary lemmas: in `namespace Share.AuxA` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxA

end AuxA

/-- The state is `some true` exactly when all the signs are `+`. -/
theorem st_eq_some_true {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) :
    st A ε p = some true ↔ FlatPlus A ε p := by
  sorry

/-- For a nonempty set, the state is `some false` exactly when all the signs are `-`. -/
theorem st_eq_some_false {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool) {p : ℕ}
    (h : (A p).Nonempty) : st A ε p = some false ↔ FlatMinus A ε p := by
  sorry

/-- The state is not `none` exactly when `p` is flat. -/
theorem st_ne_none {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) :
    st A ε p ≠ none ↔ FlatPlus A ε p ∨ FlatMinus A ε p := by
  sorry

/-- The sharing graph is symmetric. -/
theorem share_symm {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) : ∀ p q, share A p q → share A q p := by
  sorry

/-- Independent in the sharing graph = the sets are pairwise disjoint. -/
theorem indep_share {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (T : Finset ℕ) :
    Indep (share A) T ↔ ∀ p ∈ T, ∀ q ∈ T, p ≠ q → Disjoint (A p) (A q) := by
  sorry

/-- The values of a system at a signing are the values, at its state, of the independent sets of its
sharing graph. -/
theorem vals_eq {E : Type*} [Fintype E] [DecidableEq E] (V : Finset ℕ) (A : ℕ → Finset E) (ε : E → Bool) :
    vals V A ε = svals (st A ε) (indepSets (share A) V) := by
  sorry

/-- The set of `p` in the family has `p - 1` elements. -/
theorem famA_card {V : Finset ℕ} {p : ℕ} (hp : p ∈ V) : (famA V p).card = p - 1 := by
  sorry

/-- The sets of the family are pairwise disjoint. -/
theorem famA_disjoint (V : Finset ℕ) {p q : ℕ} (h : p ≠ q) : Disjoint (famA V p) (famA V q) := by
  sorry

/-- In the family every subset of `V` is independent. -/
theorem fam_indepSets (V : Finset ℕ) : indepSets (share (famA V)) V = V.powerset := by
  sorry

end Share
