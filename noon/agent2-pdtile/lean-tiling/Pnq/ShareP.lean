/-
"Sharing never helps", file P: the bad pairs of the second kind have addresses (the paper's Lemma 5 (γ): "fix
w, y, y′ as in (B2), s := min(Y ∖ {y, y′})").
Prover's auxiliary lemmas: in `namespace Share.AuxP` below.
-/
import Pnq.ShareL
import Pnq.ShareN

namespace Share

namespace AuxP

/-- One level of covering: if every member `a` of `J` with `F a ≠ 0` has an index `i ∈ I` with `P i a`, and the
members with `P i` weigh at most `T i`, then `J` weighs at most the sum of the `T i`. -/
theorem cover1 {α ι : Type*} (J : Finset α) (F : α → ℚ) (hF : ∀ a ∈ J, 0 ≤ F a) (I : Finset ι)
    (P : ι → α → Prop) [∀ i, DecidablePred (P i)] (T : ι → ℚ)
    (hT : ∀ i ∈ I, ∑ a ∈ J.filter (P i), F a ≤ T i)
    (hc : ∀ a ∈ J, F a ≠ 0 → ∃ i ∈ I, P i a) : ∑ a ∈ J, F a ≤ ∑ i ∈ I, T i := by
  calc ∑ a ∈ J, F a ≤ ∑ a ∈ J, ∑ i ∈ I, (if P i a then F a else 0) := by
        apply Finset.sum_le_sum
        intro a ha
        by_cases h : F a = 0
        · rw [h]
          exact Finset.sum_nonneg (fun i _ => by split_ifs <;> exact le_rfl)
        · obtain ⟨i, hi, hP⟩ := hc a ha h
          calc F a = if P i a then F a else 0 := by simp only [hP, ite_true]
            _ ≤ _ := Finset.single_le_sum (f := fun i => if P i a then F a else 0)
                  (fun j _ => by split_ifs; exacts [hF a ha, le_rfl]) hi
    _ = ∑ i ∈ I, ∑ a ∈ J, (if P i a then F a else 0) := Finset.sum_comm
    _ = ∑ i ∈ I, ∑ a ∈ J.filter (P i), F a := by
        refine Finset.sum_congr rfl (fun i _ => ?_)
        rw [Finset.sum_filter]
    _ ≤ ∑ i ∈ I, T i := Finset.sum_le_sum hT

/-- The term of one address: sets `Y` of the form `R ∪ Z`, `Z ⊆ W`, each weighing at most `wtS Y` times the
number of relations on its nonempty subsets, weigh together at most `wtS R * coreSum R W`. -/
theorem addr_term (hpos : ∀ S : Finset ℕ, 0 < wtS S) (R W : Finset ℕ) (hd : Disjoint R W)
    (J : Finset (Finset ℕ)) (hJ : ∀ Y ∈ J, ∃ Z ∈ W.powerset, R ∪ Z = Y) (F : Finset ℕ → ℚ)
    (hF : ∀ Y ∈ J, F Y ≤ wtS Y * ∑ M ∈ Y.powerset.filter (fun M => M.Nonempty), (rel M : ℚ)) :
    ∑ Y ∈ J, F Y ≤ wtS R * coreSum R W := by
  have hh : ∀ Y : Finset ℕ,
      0 ≤ wtS Y * ∑ M ∈ Y.powerset.filter (fun M => M.Nonempty), (rel M : ℚ) := by
    intro Y
    exact mul_nonneg (hpos Y).le (Finset.sum_nonneg (fun M _ => Nat.cast_nonneg _))
  calc ∑ Y ∈ J, F Y
      ≤ ∑ Y ∈ J, wtS Y * ∑ M ∈ Y.powerset.filter (fun M => M.Nonempty), (rel M : ℚ) :=
        Finset.sum_le_sum hF
    _ ≤ ∑ Y ∈ W.powerset.image (fun Z => R ∪ Z),
          wtS Y * ∑ M ∈ Y.powerset.filter (fun M => M.Nonempty), (rel M : ℚ) := by
        apply Finset.sum_le_sum_of_subset_of_nonneg
        · intro Y hY
          obtain ⟨Z, hZ, rfl⟩ := hJ Y hY
          exact Finset.mem_image_of_mem _ hZ
        · intro Y _ _
          exact hh Y
    _ = ∑ Z ∈ W.powerset,
          wtS (R ∪ Z) * ∑ M ∈ (R ∪ Z).powerset.filter (fun M => M.Nonempty), (rel M : ℚ) := by
        apply Finset.sum_image
        intro Z hZ Z' hZ' h
        have h1 : Disjoint R Z := hd.mono_right (Finset.mem_powerset.mp (Finset.mem_coe.mp hZ))
        have h2 : Disjoint R Z' := hd.mono_right (Finset.mem_powerset.mp (Finset.mem_coe.mp hZ'))
        calc Z = (R ∪ Z) \ R := (Finset.union_sdiff_cancel_left h1).symm
          _ = (R ∪ Z') \ R := by rw [show R ∪ Z = R ∪ Z' from h]
          _ = Z' := Finset.union_sdiff_cancel_left h2
    _ = wtS R * coreSum R W := by
        unfold coreSum
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl (fun Z hZ => ?_)
        have h1 : Disjoint R Z := hd.mono_right (Finset.mem_powerset.mp hZ)
        have h3 : wtS (R ∪ Z) = wtS R * wtS Z := by
          unfold wtS
          exact Finset.prod_union h1
        rw [h3, mul_assoc]

/-- The statement of `XB2_cover`, from the two facts of file L that it uses (weights are positive; one, two or
three odd numbers have no relation), taken as hypotheses. -/
theorem XB2_cover_of (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) (hpos : ∀ S : Finset ℕ, 0 < wtS S)
    (hsmall : ∀ M : Finset ℕ, (∀ p ∈ M, Odd p) → M.Nonempty → M.card ≤ 3 → rel M = 0) :
    XYM (Bad2 adj V) V ≤ addr2 adj V := by
  unfold XYM addr2
  have hFnn : ∀ Y : Finset ℕ,
      0 ≤ ∑ M ∈ Y.powerset.filter (fun M => M.Nonempty ∧ Bad2 adj V Y M), wtS Y * (rel M : ℚ) :=
    fun Y => Finset.sum_nonneg (fun M _ => mul_nonneg (hpos Y).le (Nat.cast_nonneg _))
  have hFle : ∀ Y : Finset ℕ,
      ∑ M ∈ Y.powerset.filter (fun M => M.Nonempty ∧ Bad2 adj V Y M), wtS Y * (rel M : ℚ) ≤
        wtS Y * ∑ M ∈ Y.powerset.filter (fun M => M.Nonempty), (rel M : ℚ) := by
    intro Y
    rw [← Finset.mul_sum]
    apply mul_le_mul_of_nonneg_left _ (hpos Y).le
    apply Finset.sum_le_sum_of_subset_of_nonneg
    · intro M hM
      rw [Finset.mem_filter] at hM ⊢
      exact ⟨hM.1, hM.2.1⟩
    · intro M _ _
      exact Nat.cast_nonneg _
  classical
  refine cover1 V.powerset _ (fun Y _ => hFnn Y) V
    (fun w Y => ∃ y ∈ V.filter (fun y => w < y ∧ adj w y), ∃ s ∈ V.filter (fun s => s ≠ w ∧ s ≠ y),
      ∃ y' ∈ V.filter (fun x => w < x ∧ x ≠ y ∧ x ≠ s),
        ∃ Z ∈ (above V s \ {y, y'}).powerset, {y, y', s} ∪ Z = Y) _ ?_ ?_
  · intro w hw
    refine cover1 _ _ (fun Y _ => hFnn Y) _
      (fun y Y => ∃ s ∈ V.filter (fun s => s ≠ w ∧ s ≠ y),
        ∃ y' ∈ V.filter (fun x => w < x ∧ x ≠ y ∧ x ≠ s),
          ∃ Z ∈ (above V s \ {y, y'}).powerset, {y, y', s} ∪ Z = Y) _ ?_ ?_
    · intro y hy
      refine cover1 _ _ (fun Y _ => hFnn Y) _
        (fun s Y => ∃ y' ∈ V.filter (fun x => w < x ∧ x ≠ y ∧ x ≠ s),
          ∃ Z ∈ (above V s \ {y, y'}).powerset, {y, y', s} ∪ Z = Y) _ ?_ ?_
      · intro s hs
        refine cover1 _ _ (fun Y _ => hFnn Y) _
          (fun y' Y => ∃ Z ∈ (above V s \ {y, y'}).powerset, {y, y', s} ∪ Z = Y) _ ?_ ?_
        · intro y' hy'
          apply addr_term hpos
          · rw [Finset.disjoint_left]
            intro x hx hx'
            rw [Finset.mem_sdiff] at hx'
            simp only [Finset.mem_insert, Finset.mem_singleton] at hx hx'
            have hsx : s < x := (Finset.mem_filter.mp hx'.1).2
            rcases hx with h | h | h
            · exact hx'.2 (Or.inl h)
            · exact hx'.2 (Or.inr h)
            · omega
          · intro Y hY
            exact (Finset.mem_filter.mp hY).2
          · intro Y _
            exact hFle Y
        · intro Y hY _
          exact (Finset.mem_filter.mp hY).2
      · intro Y hY _
        exact (Finset.mem_filter.mp hY).2
    · intro Y hY _
      exact (Finset.mem_filter.mp hY).2
  · intro Y hY hne
    have hYV : Y ⊆ V := Finset.mem_powerset.mp hY
    obtain ⟨M, hM, hMne⟩ := Finset.exists_ne_zero_of_sum_ne_zero hne
    rw [Finset.mem_filter, Finset.mem_powerset] at hM
    obtain ⟨hMY, hMn, w, hw, hwY, y, hy, y', hy', hyy', hadj, hwy, hwy'⟩ := hM
    have hrel : rel M ≠ 0 := by
      intro h
      apply hMne
      rw [h]
      simp
    have hcard : 3 < M.card := by
      by_contra hc
      exact hrel (hsmall M (fun p hp => (hV p (hYV (hMY hp))).1) hMn (not_lt.mp hc))
    have hne2 : (Y \ {y, y'}).Nonempty := by
      rw [← Finset.card_pos]
      have h1 : M.card ≤ Y.card := Finset.card_le_card hMY
      have h2 := Finset.le_card_sdiff ({y, y'} : Finset ℕ) Y
      have h3 : ({y, y'} : Finset ℕ).card ≤ 2 := Finset.card_le_two
      omega
    obtain ⟨s, hs⟩ : ∃ s, s = (Y \ {y, y'}).min' hne2 := ⟨_, rfl⟩
    have hsmem : s ∈ Y \ {y, y'} := by
      rw [hs]
      exact Finset.min'_mem _ _
    rw [Finset.mem_sdiff] at hsmem
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hsmem
    obtain ⟨hsY, hsy, hsy'⟩ := hsmem
    refine ⟨w, hw, y, ?_, s, ?_, y', ?_, Y \ {y, y', s}, ?_, ?_⟩
    · exact Finset.mem_filter.mpr ⟨hYV (hMY hy), hwy, hadj⟩
    · refine Finset.mem_filter.mpr ⟨hYV hsY, ?_, hsy⟩
      intro h
      rw [h] at hsY
      exact hwY hsY
    · exact Finset.mem_filter.mpr ⟨hYV (hMY hy'), hwy', fun h => hyy' h.symm, fun h => hsy' h.symm⟩
    · rw [Finset.mem_powerset]
      intro x hx
      rw [Finset.mem_sdiff] at hx
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hx
      obtain ⟨hxY, hxy, hxy', hxs⟩ := hx
      have hsx : s ≤ x := by
        rw [hs]
        apply Finset.min'_le
        rw [Finset.mem_sdiff]
        simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
        exact ⟨hxY, hxy, hxy'⟩
      rw [Finset.mem_sdiff]
      refine ⟨Finset.mem_filter.mpr ⟨hYV hxY, by omega⟩, ?_⟩
      simp only [Finset.mem_insert, Finset.mem_singleton, not_or]
      exact ⟨hxy, hxy'⟩
    · apply Finset.union_sdiff_of_subset
      intro x hx
      simp only [Finset.mem_insert, Finset.mem_singleton] at hx
      rcases hx with h | h | h
      · rw [h]
        exact hMY hy
      · rw [h]
        exact hMY hy'
      · rw [h]
        exact hsY

end AuxP

/-- The pairs `M ⊆ Y ⊆ V` of the second kind weigh at most the address sum of the second kind: such a pair with a
relation on `M` has `w`, `y`, `y'` as in `Bad2`, and with `s` the least member of `Y` other than `y`, `y'`, the
set `Y` is `{y, y', s} ∪ Z` for a set `Z` of members of `V` above `s` other than `y`, `y'`. -/
theorem XB2_cover (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    XYM (Bad2 adj V) V ≤ addr2 adj V := by
  exact AuxP.XB2_cover_of adj V hV wtS_pos (fun _ => rel_small)

end Share
