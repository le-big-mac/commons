/-
"Sharing never helps", file E: the lex order and the graph lemma (the paper's Lemma 2).
Prover's auxiliary lemmas: in `namespace Share.AuxE` below.
-/
import Pnq.ShareD

namespace Share

namespace AuxE

end AuxE

theorem lexLT_irrefl (U : Finset ℕ) : ¬ lexLT U U := by
  sorry

theorem lexLT_trans {U₁ U₂ U₃ : Finset ℕ} (h₁ : lexLT U₁ U₂) (h₂ : lexLT U₂ U₃) : lexLT U₁ U₃ := by
  sorry

theorem lexLT_total {U U' : Finset ℕ} (h : U ≠ U') : lexLT U U' ∨ lexLT U' U := by
  sorry

/-- Lemma 2 (i): the greedy completion of `T` comes, in the lex order, before every other maximal independent
set that contains `T`. -/
theorem greedy_first (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) {V T U : Finset ℕ}
    (hTU : T ⊆ U) (hU : U ∈ mis adj V) (hne : U ≠ greedy adj V T) : lexLT (greedy adj V T) U := by
  sorry

/-- Lemma 2 (ii), without the order: if `T ∪ T'` is independent, the greedy completions of `T` and `T'` are
different, and neither set lies in the completion of the other, then some `w` of `V` outside `T ∪ T'` is adjacent
to a larger member of the symmetric difference and smaller than a second member of it. -/
theorem two_greedy_bad (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) {V T T' : Finset ℕ}
    (hT : T ⊆ V) (hT' : T' ⊆ V) (hI : Indep adj (T ∪ T'))
    (hne : greedy adj V T ≠ greedy adj V T') (h1 : ¬ T' ⊆ greedy adj V T) (h2 : ¬ T ⊆ greedy adj V T') :
    Bad2 adj V (T ∪ T') (symmDiff T T') := by
  sorry

end Share
