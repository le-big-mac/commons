/-
"Sharing never helps", file R (assembly 2, proved): in the family, the sum of `Psi` of ANY symmetric graph on `V`
is at most the family's count (the paper's (2.1) with Lemma 5: X(G) ≤ W_non(G)).
At every state, files G and H give  2 Psi + 2 #(odd flat sets that are not independent) ≤ 2 #(values) + #(bad pairs);
summed over the family's signings, the bad pairs are at most twice the sets that are not independent
(files J, K, O, P, U and `29/16 ≤ 2`), and the values sum to the family's count (file A).
Auxiliary lemmas: in `namespace Share.AuxR` below.
-/
import Pnq.ShareA
import Pnq.ShareG
import Pnq.ShareH
import Pnq.ShareJ
import Pnq.ShareK
import Pnq.ShareL
import Pnq.ShareO
import Pnq.ShareP
import Pnq.ShareU

namespace Share

namespace AuxR

/-- A bad pair is of the first or of the second kind. -/
theorem XYM_bad_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) :
    XYM (Bad adj V) V ≤ XYM (fun Y _ => ¬ Indep adj Y) V + XYM (Bad2 adj V) V := by
  unfold XYM
  rw [← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun Y _ => ?_
  rw [Finset.sum_filter, Finset.sum_filter, Finset.sum_filter, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun M _ => ?_
  have h0 : (0 : ℚ) ≤ wtS Y * (rel M : ℚ) := mul_nonneg (wtS_pos Y).le (Nat.cast_nonneg _)
  unfold Bad
  split_ifs with a b c <;> first | linarith | (exfalso; tauto)

/-- The 3-sets that are not independent are among the odd sets that are not independent. -/
theorem W3_le_Wnon (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) : W3 adj V ≤ Wnon adj V := by
  unfold W3 Wnon
  refine Finset.sum_le_sum_of_subset_of_nonneg ?_ (fun T _ _ => (wtS_pos T).le)
  intro T hT
  rw [Finset.mem_filter] at hT ⊢
  exact ⟨hT.1, ⟨by rw [hT.2.1]; decide, hT.2.2⟩⟩

theorem W3_nonneg (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) : 0 ≤ W3 adj V := by
  unfold W3
  exact Finset.sum_nonneg fun T _ => (wtS_pos T).le

end AuxR

/-- For every symmetric graph on a set `V` of odd numbers from 3 on: the family's sum of `Psi` is at most the
family's count. -/
theorem fam_Psi_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    ∑ ε : FamE V → Bool, Psi adj V (st (famA V) ε) ≤ count V (famA V) := by
  -- at every state
  have hper : ∀ s : ℕ → Option Bool,
      2 * Psi adj V s + 2 * (V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).card ≤
        2 * (svals s V.powerset).card + (badPairs adj V s).card := by
    intro s
    have h2 := two_Psi_le adj hs V s
    have h3 := nonindep_le adj V s
    have h4 := Finset.card_filter_add_card_filter_not (s := badPairs adj V s)
      (fun P => Indep adj P.1 ∧ Indep adj P.2)
    omega
  -- summed over the signings of the family
  have hsum : 2 * (∑ ε : FamE V → Bool, Psi adj V (st (famA V) ε)) +
      2 * (∑ ε : FamE V → Bool,
        (V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat (st (famA V) ε) T)).card) ≤
      2 * (∑ ε : FamE V → Bool, (svals (st (famA V) ε) V.powerset).card) +
        ∑ ε : FamE V → Bool, (badPairs adj V (st (famA V) ε)).card := by
    have h := Finset.sum_le_sum (s := (Finset.univ : Finset (FamE V → Bool)))
      (fun ε _ => hper (st (famA V) ε))
    simp only [Finset.sum_add_distrib, ← Finset.mul_sum] at h
    exact h
  -- the values sum to the family's count
  have hcount : ∑ ε : FamE V → Bool, (svals (st (famA V) ε) V.powerset).card = count V (famA V) := by
    unfold count
    refine Finset.sum_congr rfl fun ε _ => ?_
    rw [vals_eq, fam_indepSets]
  -- the estimate
  have hX : Xpairs (Bad adj V) V ≤ 2 * Wnon adj V := by
    have hK := Xpairs_le (Bad adj V) V
    have hU := AuxR.XYM_bad_le adj V
    have h1 := (XB1_cover adj V hV).trans (addr1_le adj V hV)
    have h2 := (XB2_cover adj V hV).trans (addr2_le adj V hV)
    have h3 := AuxR.W3_le_Wnon adj V
    have h0 := AuxR.W3_nonneg adj V
    linarith
  have hbad : (∑ ε : FamE V → Bool, ((badPairs adj V (st (famA V) ε)).card : ℚ)) ≤
      2 * ∑ ε : FamE V → Bool,
        ((V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat (st (famA V) ε) T)).card : ℚ) := by
    rw [fam_sum_bad adj V hV, fam_sum_nonindep adj V hV]
    have hc : (0 : ℚ) ≤ 2 ^ Fintype.card (FamE V) := by positivity
    have := mul_le_mul_of_nonneg_left hX hc
    linarith
  have hbadN : ∑ ε : FamE V → Bool, (badPairs adj V (st (famA V) ε)).card ≤
      2 * ∑ ε : FamE V → Bool,
        (V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat (st (famA V) ε) T)).card := by
    exact_mod_cast hbad
  omega

end Share
