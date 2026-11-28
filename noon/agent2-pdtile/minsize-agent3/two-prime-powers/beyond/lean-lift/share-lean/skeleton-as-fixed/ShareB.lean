/-
"Sharing never helps", file B: the count of the signings with prescribed signs on pairwise disjoint sets
(the paper's Lemma 1 (b), for flat numbers).
Prover's auxiliary lemmas: in `namespace Share.AuxB` below.
-/
import Pnq.ShareA

namespace Share

namespace AuxB

end AuxB

/-- If the sets `A p`, `p ∈ Y`, are nonempty and pairwise disjoint, the signings at which every `p ∈ Y` is flat
with the prescribed sign `e p` are `2 ^ (number of elements) / 2 ^ (sum of the sizes of the sets)` in number. -/
theorem flat_count {E : Type*} [Fintype E] [DecidableEq E] (A : ℕ → Finset E) (Y : Finset ℕ)
    (hd : ∀ p ∈ Y, ∀ q ∈ Y, p ≠ q → Disjoint (A p) (A q)) (hn : ∀ p ∈ Y, (A p).Nonempty) (e : ℕ → Bool) :
    (Finset.univ.filter (fun ε : E → Bool => ∀ p ∈ Y, st A ε p = some (e p))).card *
      2 ^ (∑ p ∈ Y, (A p).card) = 2 ^ Fintype.card E := by
  sorry

end Share
