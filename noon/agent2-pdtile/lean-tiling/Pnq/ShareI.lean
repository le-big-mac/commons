/-
"Sharing never helps", file I: two probabilities in the family (the paper's Lemma 4, for one pair of sets).
Prover's auxiliary lemmas: in `namespace Share.AuxI` below.
-/
import Pnq.ShareA
import Pnq.ShareB
import Pnq.ShareL
import Pnq.ShareS

namespace Share

namespace AuxI

/-- The value of a set depends only on which of its members are in the state `some true`. -/
theorem sval_congr {s t : ℕ → Option Bool} {T : Finset ℕ}
    (h : ∀ p ∈ T, (s p = some true ↔ t p = some true)) : sval s T = sval t T := by
  unfold sval
  refine Finset.sum_congr rfl (fun p hp => ?_)
  by_cases hs : s p = some true
  · have ht : t p = some true := (h p hp).mp hs
    simp [hs, ht]
  · have ht : ¬ t p = some true := fun ht => hs ((h p hp).mpr ht)
    simp [hs, ht]

/-- `wt p = 2 / 2 ^ (p - 1)` for `p ≥ 2`, without division. -/
theorem wt_mul (p : ℕ) (hp : 2 ≤ p) : wt p * 2 ^ (p - 1) = 2 := by
  unfold wt
  have h : p - 1 = (p - 2) + 1 := by omega
  rw [h, pow_succ]
  have h2 : (2 : ℚ) ^ (p - 2) ≠ 0 := pow_ne_zero _ (by norm_num)
  field_simp

/-- `wtS Y = 2 ^ #Y / 2 ^ (∑ (p - 1))` for numbers from 2 on, without division. -/
theorem wtS_mul (Y : Finset ℕ) (hY : ∀ p ∈ Y, 2 ≤ p) :
    wtS Y * 2 ^ (∑ p ∈ Y, (p - 1)) = 2 ^ Y.card := by
  unfold wtS
  rw [← Finset.prod_pow_eq_pow_sum, ← Finset.prod_mul_distrib,
    Finset.prod_congr rfl (fun p hp => wt_mul p (hY p hp)), Finset.prod_const]

theorem rel_empty : rel ∅ = 1 := by
  unfold rel
  rw [Finset.powerset_empty, Finset.filter_singleton]
  simp

/-- In the family, the signings with a prescribed sign pattern on `Y ⊆ V`, times `2 ^ (∑ (p - 1))`, are all
the signings in number. -/
theorem block_card (V : Finset ℕ) (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) {Y : Finset ℕ} (hY : Y ⊆ V)
    (P : Finset ℕ) :
    (((Finset.univ : Finset (FamE V → Bool)).filter
        (fun ε => ∀ p ∈ Y, st (famA V) ε p = some (decide (p ∈ P)))).card : ℚ) *
      2 ^ (∑ p ∈ Y, (p - 1)) = 2 ^ Fintype.card (FamE V) := by
  have hd : ∀ p ∈ Y, ∀ q ∈ Y, p ≠ q → Disjoint (famA V p) (famA V q) :=
    fun p _ q _ h => famA_disjoint V h
  have hn : ∀ p ∈ Y, (famA V p).Nonempty := by
    intro p hp
    rw [← Finset.card_pos, famA_card (hY hp)]
    have := (hV p (hY hp)).2
    omega
  have h := flat_count (famA V) Y hd hn (fun p => decide (p ∈ P))
  have hs : ∑ p ∈ Y, (famA V p).card = ∑ p ∈ Y, (p - 1) :=
    Finset.sum_congr rfl (fun p hp => famA_card (hY hp))
  rw [hs] at h
  exact_mod_cast h

/-- The statement of `fam_pair` (proved here so that `fam_flat`, which comes first, can use it). -/
theorem fam_pair_aux (V : Finset ℕ) (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) {T T' : Finset ℕ} (hT : T ⊆ V)
    (hT' : T' ⊆ V) :
    (((Finset.univ : Finset (FamE V → Bool)).filter
        (fun ε => (∀ p ∈ T ∪ T', st (famA V) ε p ≠ none) ∧
          sval (st (famA V) ε) T = sval (st (famA V) ε) T')).card : ℚ) =
      2 ^ Fintype.card (FamE V) * wtS (T ∪ T') * (rel (symmDiff T T') : ℚ) /
        2 ^ (symmDiff T T').card := by
  classical
  have hY : T ∪ T' ⊆ V := Finset.union_subset hT hT'
  have hTY : T ⊆ T ∪ T' := Finset.subset_union_left
  have hT'Y : T' ⊆ T ∪ T' := Finset.subset_union_right
  generalize hYdef : T ∪ T' = Y at hY hTY hT'Y ⊢
  -- the sign patterns of file S
  have hsc := sign_count T T'
  rw [hYdef] at hsc
  generalize hPat : Y.powerset.filter (fun P => sval (fun p => some (decide (p ∈ P))) T =
        sval (fun p => some (decide (p ∈ P))) T') = Pat at hsc
  generalize hS : (Finset.univ : Finset (FamE V → Bool)).filter
        (fun ε => (∀ p ∈ Y, st (famA V) ε p ≠ none) ∧
          sval (st (famA V) ε) T = sval (st (famA V) ε) T') = S
  -- the pattern of a signing
  let f : (FamE V → Bool) → Finset ℕ := fun ε => Y.filter (fun p => st (famA V) ε p = some true)
  have hf : ∀ ε, ∀ p ∈ Y,
      ((fun p => some (decide (p ∈ f ε))) p = some true ↔ st (famA V) ε p = some true) := by
    intro ε p hp
    simp [f, hp]
  have hmaps : ∀ ε ∈ S, f ε ∈ Pat := by
    intro ε hε
    rw [← hS, Finset.mem_filter] at hε
    rw [← hPat, Finset.mem_filter, Finset.mem_powerset]
    refine ⟨Finset.filter_subset _ _, ?_⟩
    rw [sval_congr (fun p hp => hf ε p (hTY hp)), sval_congr (fun p hp => hf ε p (hT'Y hp))]
    exact hε.2.2
  have hfib : ∀ P ∈ Pat, S.filter (fun ε => f ε = P) =
      (Finset.univ : Finset (FamE V → Bool)).filter
        (fun ε => ∀ p ∈ Y, st (famA V) ε p = some (decide (p ∈ P))) := by
    intro P hP
    rw [← hPat, Finset.mem_filter, Finset.mem_powerset] at hP
    obtain ⟨hPY, hPv⟩ := hP
    ext ε
    simp only [← hS, Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · rintro ⟨⟨hflat, -⟩, rfl⟩ p hp
      by_cases h : st (famA V) ε p = some true
      · have hm : p ∈ f ε := Finset.mem_filter.mpr ⟨hp, h⟩
        simp [hm, h]
      · have hm : p ∉ f ε := fun hh => h (Finset.mem_filter.mp hh).2
        have h3 := hflat p hp
        simp only [hm, decide_false]
        cases hst : st (famA V) ε p with
        | none => exact absurd hst h3
        | some b =>
          cases b with
          | true => exact absurd hst h
          | false => rfl
    · intro hε
      have hc : ∀ p ∈ Y, (st (famA V) ε p = some true ↔
          (fun p => some (decide (p ∈ P))) p = some true) := by
        intro p hp
        rw [hε p hp]
      refine ⟨⟨fun p hp => by rw [hε p hp]; simp, ?_⟩, ?_⟩
      · rw [sval_congr (fun p hp => hc p (hTY hp)), sval_congr (fun p hp => hc p (hT'Y hp))]
        exact hPv
      · ext p
        simp only [f, Finset.mem_filter]
        constructor
        · rintro ⟨hp, h⟩
          rw [hε p hp] at h
          simpa using h
        · intro hp
          refine ⟨hPY hp, ?_⟩
          rw [hε p (hPY hp)]
          simp [hp]
  -- the count
  have hK : (2 : ℚ) ^ (∑ p ∈ Y, (p - 1)) ≠ 0 := pow_ne_zero _ (by norm_num)
  have hblock : ∀ P ∈ Pat, ((S.filter (fun ε => f ε = P)).card : ℚ) =
      2 ^ Fintype.card (FamE V) / 2 ^ (∑ p ∈ Y, (p - 1)) := by
    intro P hP
    rw [hfib P hP]
    exact (eq_div_iff hK).mpr (block_card V hV hY P)
  have hcard : (S.card : ℚ) = ∑ P ∈ Pat, ((S.filter (fun ε => f ε = P)).card : ℚ) := by
    rw [Finset.card_eq_sum_card_fiberwise hmaps]
    push_cast
    rfl
  have hPatcard : (Pat.card : ℚ) = 2 ^ (Y.card - (symmDiff T T').card) * (rel (symmDiff T T') : ℚ) := by
    exact_mod_cast hsc
  have hw : wtS Y = 2 ^ Y.card / 2 ^ (∑ p ∈ Y, (p - 1)) :=
    (eq_div_iff hK).mpr (wtS_mul Y (fun p hp => le_trans (by norm_num) (hV p (hY hp)).2))
  have hle : (symmDiff T T').card ≤ Y.card := by
    apply Finset.card_le_card
    intro x hx
    rw [← hYdef]
    rw [Finset.mem_symmDiff] at hx
    rw [Finset.mem_union]
    tauto
  have hpow : (2 : ℚ) ^ Y.card = 2 ^ (Y.card - (symmDiff T T').card) * 2 ^ (symmDiff T T').card := by
    rw [← pow_add, Nat.sub_add_cancel hle]
  have hM : (2 : ℚ) ^ (symmDiff T T').card ≠ 0 := pow_ne_zero _ (by norm_num)
  rw [hcard, Finset.sum_congr rfl hblock, Finset.sum_const, nsmul_eq_mul, hPatcard, hw, hpow]
  field_simp

end AuxI

/-- In the family, the number of signings at which every member of `T` is flat is `2 ^ (elements) * wtS T`. -/
theorem fam_flat (V : Finset ℕ) (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) {T : Finset ℕ} (hT : T ⊆ V) :
    (((Finset.univ : Finset (FamE V → Bool)).filter
        (fun ε => ∀ p ∈ T, st (famA V) ε p ≠ none)).card : ℚ) =
      2 ^ Fintype.card (FamE V) * wtS T := by
  have h := AuxI.fam_pair_aux V hV hT hT
  simp only [Finset.union_self, symmDiff_self, Finset.bot_eq_empty, AuxI.rel_empty, Finset.card_empty,
    pow_zero, Nat.cast_one, mul_one, div_one, and_true] at h
  exact h

/-- In the family, the number of signings at which every member of `T ∪ T'` is flat and `T`, `T'` have equal
values is `2 ^ (elements) * wtS (T ∪ T') * rel (T ∆ T') / 2 ^ #(T ∆ T')`. -/
theorem fam_pair (V : Finset ℕ) (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) {T T' : Finset ℕ} (hT : T ⊆ V)
    (hT' : T' ⊆ V) :
    (((Finset.univ : Finset (FamE V → Bool)).filter
        (fun ε => (∀ p ∈ T ∪ T', st (famA V) ε p ≠ none) ∧
          sval (st (famA V) ε) T = sval (st (famA V) ε) T')).card : ℚ) =
      2 ^ Fintype.card (FamE V) * wtS (T ∪ T') * (rel (symmDiff T T') : ℚ) /
        2 ^ (symmDiff T T').card := by
  exact AuxI.fam_pair_aux V hV hT hT'

end Share
