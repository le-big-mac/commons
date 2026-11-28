/-
"Sharing never helps", file T: two counts of relations (the paper's Lemma 5 (α): "a relation with given signs on
the other members determines its largest member", and the case of one further member).  No weights.
Prover's auxiliary lemmas: in `namespace Share.AuxT` below.
-/
import Pnq.ShareL

namespace Share

namespace AuxT

end AuxT

/-- For three different odd numbers `R` and one more odd number `o`: the subsets of `R` together with `o` carry
at most two relations in all (only `R ∪ {o}` can carry any, and at most one up to the common sign). -/
theorem rel_root_one {R : Finset ℕ} (hRc : R.card = 3) (hR : ∀ p ∈ R, Odd p) {o : ℕ} (ho : Odd o)
    (hoR : o ∉ R) : ∑ D ∈ R.powerset, rel (D ∪ {o}) ≤ 2 := by
  sorry

/-- A relation is determined by its members and signs other than one member `o`: for sets `R`, `Om` and a set
`Wm` of positive numbers outside `R` and `Om`, the relations on the sets `D ∪ Om ∪ {o}` (`D ⊆ R`, `o ∈ Wm`) are
at most `3 ^ #R * 2 ^ #Om` in number. -/
theorem rel_largest (R Om Wm : Finset ℕ) (h0 : ∀ o ∈ Wm, 0 < o) (hd : ∀ o ∈ Wm, o ∉ R ∧ o ∉ Om) :
    ∑ o ∈ Wm, ∑ D ∈ R.powerset, rel (D ∪ Om ∪ {o}) ≤ 3 ^ R.card * 2 ^ Om.card := by
  sorry

end Share
