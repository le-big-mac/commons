/-
"Sharing never helps", file J: the family's sums over all signings of the number of odd flat sets that are not
independent, and of the number of bad coinciding pairs (the paper's W_non and Lemma 4, summed).
Prover's auxiliary lemmas: in `namespace Share.AuxJ` below.
-/
import Pnq.ShareA
import Pnq.ShareI

namespace Share

namespace AuxJ

/-- The number of odd flat sets that are not independent, as a sum of indicators of flatness over the odd
sets that are not independent. -/
theorem card_nonindep (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool) :
    ((V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).card : ℚ) =
      ∑ T ∈ V.powerset.filter (fun T => Odd T.card ∧ ¬ Indep adj T),
        (if ∀ p ∈ T, s p ≠ none then (1 : ℚ) else 0) := by
  rw [Finset.sum_boole, Finset.filter_filter]
  congr 2
  apply Finset.filter_congr
  intro T _
  unfold OddFlat
  tauto

/-- The number of ordered bad coinciding pairs, as a sum of indicators ("all members of the union flat, equal
values") over the pairs of different odd sets that form a bad pair. -/
theorem card_badPairs (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool) :
    ((badPairs adj V s).card : ℚ) =
      ∑ P ∈ (V.powerset ×ˢ V.powerset).filter (fun P => P.1 ≠ P.2 ∧ Odd P.1.card ∧ Odd P.2.card ∧
          Bad adj V (P.1 ∪ P.2) (symmDiff P.1 P.2)),
        (if (∀ p ∈ P.1 ∪ P.2, s p ≠ none) ∧ sval s P.1 = sval s P.2 then (1 : ℚ) else 0) := by
  rw [Finset.sum_boole, Finset.filter_filter, badPairs]
  congr 2
  apply Finset.filter_congr
  intro P _
  unfold OddFlat
  constructor
  · rintro ⟨h1, ⟨h2, h3⟩, ⟨h4, h5⟩, h6, h7⟩
    refine ⟨⟨h1, h2, h4, h7⟩, ?_, h6⟩
    intro p hp
    rcases Finset.mem_union.mp hp with hp | hp
    · exact h3 p hp
    · exact h5 p hp
  · rintro ⟨⟨h1, h2, h4, h7⟩, h3, h6⟩
    exact ⟨h1, ⟨h2, fun p hp => h3 p (Finset.mem_union_left _ hp)⟩,
      ⟨h4, fun p hp => h3 p (Finset.mem_union_right _ hp)⟩, h6, h7⟩

end AuxJ

/-- The family's sum of the number of odd flat sets that are not independent is `2 ^ (elements) * Wnon`. -/
theorem fam_sum_nonindep (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    (∑ ε : FamE V → Bool,
        ((V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat (st (famA V) ε) T)).card : ℚ)) =
      2 ^ Fintype.card (FamE V) * Wnon adj V := by
  simp_rw [AuxJ.card_nonindep]
  rw [Finset.sum_comm, Wnon, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro T hT
  have hTV : T ⊆ V := Finset.mem_powerset.mp (Finset.mem_filter.mp hT).1
  rw [Finset.sum_boole]
  exact fam_flat V hV hTV

/-- The family's sum of the number of ordered bad coinciding pairs is `2 ^ (elements) * Xpairs`. -/
theorem fam_sum_bad (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    (∑ ε : FamE V → Bool, ((badPairs adj V (st (famA V) ε)).card : ℚ)) =
      2 ^ Fintype.card (FamE V) * Xpairs (Bad adj V) V := by
  simp_rw [AuxJ.card_badPairs]
  rw [Finset.sum_comm, Xpairs, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro P hP
  have hP' := Finset.mem_product.mp (Finset.mem_filter.mp hP).1
  have h1 : P.1 ⊆ V := Finset.mem_powerset.mp hP'.1
  have h2 : P.2 ⊆ V := Finset.mem_powerset.mp hP'.2
  rw [Finset.sum_boole, fam_pair V hV h1 h2]
  ring

end Share
