/-
"Sharing never helps", file D: the greedy completion (the paper's 2.2, first paragraph).
Prover's auxiliary lemmas: in `namespace Share.AuxD` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxD

end AuxD

/-- The greedy completion contains the set it starts from. -/
theorem greedy_subset_left (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V T : Finset ℕ) :
    T ⊆ greedy adj V T := by
  sorry

/-- The greedy completion of a subset of `V` is a subset of `V`. -/
theorem greedy_subset (adj : ℕ → ℕ → Prop) [DecidableRel adj] {V T : Finset ℕ} (hT : T ⊆ V) :
    greedy adj V T ⊆ V := by
  sorry

/-- The rule of the greedy completion, without the recursion: a member `w` of `V` outside `T` is in the completion
exactly when it is adjacent to no member of the completion that lies in `T` or is smaller than `w`. -/
theorem greedy_spec (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V T : Finset ℕ) {w : ℕ} (hw : w ∈ V)
    (hwT : w ∉ T) :
    w ∈ greedy adj V T ↔ ∀ u ∈ greedy adj V T, (u ∈ T ∨ u < w) → ¬ adj w u := by
  sorry

/-- The greedy completion of an independent subset of `V` is a maximal independent subset of `V`. -/
theorem greedy_mem_mis (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) {V T : Finset ℕ}
    (hTV : T ⊆ V) (hT : Indep adj T) : greedy adj V T ∈ mis adj V := by
  sorry

/-- A maximal independent set is its own greedy completion. -/
theorem greedy_eq_self_of_mis (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) {V U : Finset ℕ}
    (hU : U ∈ mis adj V) : greedy adj V U = U := by
  sorry

end Share
