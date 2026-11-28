/-
"Sharing never helps", file C: the transfer (the paper's Lemma 1 (b)).  On a set `U` on which the sets of two
systems are pairwise disjoint and of equal sizes, the states on `U` have the same law in both systems.
Prover's auxiliary lemmas: in `namespace Share.AuxC` below.
-/
import Pnq.ShareA

namespace Share

namespace AuxC

end AuxC

/-- Transfer: for a function `φ` of the state that depends only on the state on `U`, the mean of `φ` is the same in
two systems whose sets are pairwise disjoint on `U` and of equal sizes there. -/
theorem transfer {E : Type*} [Fintype E] [DecidableEq E] {E' : Type*} [Fintype E'] [DecidableEq E']
    (A : ℕ → Finset E) (A' : ℕ → Finset E') (U : Finset ℕ)
    (hA : ∀ p ∈ U, ∀ q ∈ U, p ≠ q → Disjoint (A p) (A q))
    (hA' : ∀ p ∈ U, ∀ q ∈ U, p ≠ q → Disjoint (A' p) (A' q))
    (hc : ∀ p ∈ U, (A p).card = (A' p).card)
    (φ : (ℕ → Option Bool) → ℕ) (hφ : ∀ s t : ℕ → Option Bool, (∀ p ∈ U, s p = t p) → φ s = φ t) :
    (∑ ε : E → Bool, φ (st A ε)) * 2 ^ Fintype.card E' =
      (∑ ε : E' → Bool, φ (st A' ε)) * 2 ^ Fintype.card E := by
  sorry

end Share
