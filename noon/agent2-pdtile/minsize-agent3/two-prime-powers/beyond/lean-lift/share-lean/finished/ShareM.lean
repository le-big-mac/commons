/-
"Sharing never helps", file M: the count of relations (the paper's Lemma 5 (α), with cruder constants).
Prover's auxiliary lemmas: in `namespace Share.AuxM` below.
-/
import Pnq.ShareL
import Pnq.ShareT

namespace Share

namespace AuxM

/-- A sum over the subsets of a disjoint union `R ∪ W` is a double sum, over the subsets `O` of `W` and the
subsets `D` of `R`. -/
theorem sum_powerset_union {β : Type*} [AddCommMonoid β] (R W : Finset ℕ) :
    Disjoint R W → ∀ g : Finset ℕ → β,
      ∑ M ∈ (R ∪ W).powerset, g M = ∑ O ∈ W.powerset, ∑ D ∈ R.powerset, g (D ∪ O) := by
  induction W using Finset.induction_on with
  | empty =>
    intro _ g
    simp
  | insert a W ha ih =>
    intro hd g
    rw [Finset.disjoint_insert_right] at hd
    have haRW : a ∉ R ∪ W := by
      rw [Finset.mem_union]
      exact fun h => h.elim hd.1 ha
    rw [Finset.union_insert, Finset.sum_powerset_insert haRW, Finset.sum_powerset_insert ha,
      ih hd.2 g, ih hd.2 (fun M => g (insert a M))]
    simp only [Finset.union_insert]

/-- The number of relations on the sets `D ∪ O`, `D ⊆ R`, as a rational number. -/
def F (R O : Finset ℕ) : ℚ := ∑ D ∈ R.powerset, (rel (D ∪ O) : ℚ)

theorem F_nonneg (R O : Finset ℕ) : 0 ≤ F R O :=
  Finset.sum_nonneg (fun _ _ => Nat.cast_nonneg _)

/-- Step (a) and (b): `relw` as a sum over the nonempty outer parts `O ⊆ W` (the part `O = ∅` is zero). -/
theorem relw_eq {R W : Finset ℕ} (hRc : R.card ≤ 3) (hR : ∀ p ∈ R, Odd p) (hd : Disjoint R W) :
    relw R W = ∑ O ∈ W.powerset, (if O.Nonempty then wtS O * F R O else 0) := by
  unfold relw
  rw [Finset.sum_filter, sum_powerset_union R W hd]
  refine Finset.sum_congr rfl (fun O hO => ?_)
  rw [Finset.mem_powerset] at hO
  by_cases hne : O.Nonempty
  · rw [ite_eq_left hne]
    unfold F
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun D hD => ?_)
    rw [Finset.mem_powerset] at hD
    have h1 : (D ∪ O).Nonempty := hne.mono Finset.subset_union_right
    have h2 : (D ∪ O) \ R = O := by
      ext x
      rw [Finset.mem_sdiff, Finset.mem_union]
      constructor
      · rintro ⟨h | h, hx⟩
        · exact absurd (hD h) hx
        · exact h
      · intro h
        exact ⟨Or.inr h, fun hx => Finset.disjoint_left.mp hd hx (hO h)⟩
    rw [ite_eq_left h1, h2, mul_comm]
  · rw [ite_eq_right hne]
    rw [Finset.not_nonempty_iff_eq_empty] at hne
    subst hne
    refine Finset.sum_eq_zero (fun D hD => ?_)
    rw [Finset.mem_powerset] at hD
    rw [Finset.union_empty]
    by_cases h1 : D.Nonempty
    · rw [ite_eq_left h1, rel_small (fun p hp => hR p (hD hp)) h1 ((Finset.card_le_card hD).trans hRc)]
      simp
    · rw [ite_eq_right h1]

/-- Step (d), the reindexing: a nonempty subset `O` of `W` is `insert o Om` for exactly one pair of a subset
`Om` of `W` and a member `o` of `W` larger than every member of `Om` (`o` is the largest member of `O`). -/
theorem sum_nonempty_eq_max {β : Type*} [AddCommMonoid β] (W : Finset ℕ) (G : Finset ℕ → β) :
    ∑ O ∈ W.powerset, (if O.Nonempty then G O else 0) =
      ∑ Om ∈ W.powerset, ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), G (insert o Om) := by
  rw [← Finset.sum_filter, Finset.sum_sigma']
  have hmax : ∀ O ∈ W.powerset.filter (fun O : Finset ℕ => O.Nonempty), O.sup id ∈ O := by
    intro O hO
    obtain ⟨m, hm, hmeq⟩ := Finset.exists_mem_eq_sup O (Finset.mem_filter.mp hO).2 id
    rw [hmeq]
    exact hm
  refine Finset.sum_nbij' (fun O => (⟨O.erase (O.sup id), O.sup id⟩ : Σ _ : Finset ℕ, ℕ))
    (fun x => insert x.2 x.1) ?_ ?_ ?_ ?_ ?_
  · intro O hO
    have hm := hmax O hO
    rw [Finset.mem_filter, Finset.mem_powerset] at hO
    simp only [Finset.mem_sigma, Finset.mem_powerset, Finset.mem_filter]
    refine ⟨(Finset.erase_subset _ _).trans hO.1, hO.1 hm, ?_⟩
    intro x hx
    rw [Finset.mem_erase] at hx
    exact lt_of_le_of_ne (Finset.le_sup (f := id) hx.2) hx.1
  · intro x hx
    simp only [Finset.mem_sigma, Finset.mem_powerset, Finset.mem_filter] at hx
    rw [Finset.mem_filter, Finset.mem_powerset]
    exact ⟨Finset.insert_subset hx.2.1 hx.1, Finset.insert_nonempty _ _⟩
  · intro O hO
    exact Finset.insert_erase (hmax O hO)
  · rintro ⟨Om, o⟩ hx
    simp only [Finset.mem_sigma, Finset.mem_powerset, Finset.mem_filter] at hx
    have hsup : (insert o Om).sup id = o := by
      rw [Finset.sup_insert]
      exact sup_eq_left.mpr (Finset.sup_le (fun x hx' => (hx.2.2 x hx').le))
    have hnot : o ∉ Om := fun h => lt_irrefl _ (hx.2.2 o h)
    simp only [hsup, Finset.erase_insert hnot]
  · intro O hO
    simp only [Finset.insert_erase (hmax O hO)]

/-- Step (c): the outer parts with one member weigh at most `1/3` in all. -/
theorem single_part {R : Finset ℕ} (hRc : R.card = 3) (hR : ∀ p ∈ R, Odd p) {S : Finset ℕ}
    (hS : ∀ p ∈ S, Odd p ∧ 5 ≤ p) (hd : ∀ p ∈ S, p ∉ R) :
    ∑ o ∈ S, wtS (insert o ∅) * F R (insert o ∅) ≤ 1 / 3 := by
  calc ∑ o ∈ S, wtS (insert o ∅) * F R (insert o ∅)
      ≤ ∑ o ∈ S, wt o * 2 := by
        refine Finset.sum_le_sum (fun o ho => ?_)
        have e : insert o (∅ : Finset ℕ) = {o} := by
          ext y
          simp
        rw [e]
        have e2 : wtS {o} = wt o := by simp [wtS]
        rw [e2]
        have h := rel_root_one hRc hR (hS o ho).1 (hd o ho)
        have h' : ((∑ D ∈ R.powerset, rel (D ∪ {o}) : ℕ) : ℚ) ≤ ((2 : ℕ) : ℚ) := Nat.cast_le.mpr h
        push_cast at h'
        change wt o * ∑ D ∈ R.powerset, (rel (D ∪ {o}) : ℚ) ≤ wt o * 2
        exact mul_le_mul_of_nonneg_left h' (wt_pos o).le
    _ = (∑ o ∈ S, wt o) * 2 := by rw [Finset.sum_mul]
    _ ≤ 1 / 6 * 2 := mul_le_mul_of_nonneg_right (sum_wt_le hS) (by norm_num)
    _ = 1 / 3 := by norm_num

theorem wt_le_of_ge {o : ℕ} (h : 7 ≤ o) : wt o ≤ 1 / 32 := by
  unfold wt
  have h2 : (32 : ℚ) ≤ 2 ^ (o - 2) := by
    calc (32 : ℚ) = 2 ^ 5 := by norm_num
      _ ≤ 2 ^ (o - 2) := pow_le_pow_right₀ (by norm_num) (by omega)
  exact one_div_le_one_div_of_le (by norm_num) h2

/-- Step (d), the bound: for a nonempty `Om ⊆ W`, the outer parts `insert o Om` with `o` above `Om`. -/
theorem many_part {R W Om : Finset ℕ} (hRc : R.card = 3)
    (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) (hd : Disjoint R W) (hOm : Om ⊆ W) (hne : Om.Nonempty) :
    ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), wtS (insert o Om) * F R (insert o Om) ≤
      27 / 32 * ∏ x ∈ Om, (2 * wt x) := by
  have hmem : ∀ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), o ∈ W ∧ ∀ x ∈ Om, x < o :=
    fun o ho => Finset.mem_filter.mp ho
  have hnot : ∀ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), o ∉ Om :=
    fun o ho h => lt_irrefl _ ((hmem o ho).2 o h)
  have hcount := rel_largest R Om (W.filter (fun o => ∀ x ∈ Om, x < o))
    (fun o ho => by have := (hW o (hmem o ho).1).2; omega)
    (fun o ho => ⟨fun h => Finset.disjoint_left.mp hd h (hmem o ho).1, hnot o ho⟩)
  rw [hRc] at hcount
  have hcount' : ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), F R (insert o Om) ≤
      27 * 2 ^ Om.card := by
    have h' : ((∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o),
        ∑ D ∈ R.powerset, rel (D ∪ Om ∪ {o}) : ℕ) : ℚ) ≤ ((3 ^ 3 * 2 ^ Om.card : ℕ) : ℚ) :=
      Nat.cast_le.mpr hcount
    push_cast at h'
    have e : ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), F R (insert o Om) =
        ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), ∑ D ∈ R.powerset, (rel (D ∪ Om ∪ {o}) : ℚ) := by
      refine Finset.sum_congr rfl (fun o _ => ?_)
      unfold F
      refine Finset.sum_congr rfl (fun D _ => ?_)
      have e' : D ∪ insert o Om = D ∪ Om ∪ {o} := by
        ext y
        simp only [Finset.mem_union, Finset.mem_insert, Finset.mem_singleton]
        tauto
      rw [e']
    rw [e]
    refine le_of_le_of_eq h' ?_
    norm_num
  have hprod : ∏ x ∈ Om, (2 * wt x) = 2 ^ Om.card * wtS Om := by
    unfold wtS
    rw [Finset.prod_mul_distrib, Finset.prod_const]
  calc ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), wtS (insert o Om) * F R (insert o Om)
      ≤ ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), 1 / 32 * wtS Om * F R (insert o Om) := by
        refine Finset.sum_le_sum (fun o ho => ?_)
        obtain ⟨x, hx⟩ := hne
        have h5 := (hW x (hOm hx)).2
        have h3 := (hmem o ho).2 x hx
        have h7 : 7 ≤ o := by
          obtain ⟨k, hk⟩ := (hW o (hmem o ho).1).1
          omega
        have e : wtS (insert o Om) = wt o * wtS Om := Finset.prod_insert (hnot o ho)
        rw [e]
        exact mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_right (wt_le_of_ge h7) (wtS_pos Om).le) (F_nonneg R _)
    _ = 1 / 32 * wtS Om * ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), F R (insert o Om) := by
        rw [Finset.mul_sum]
    _ ≤ 1 / 32 * wtS Om * (27 * 2 ^ Om.card) :=
        mul_le_mul_of_nonneg_left hcount' (mul_nonneg (by norm_num) (wtS_pos Om).le)
    _ = 27 / 32 * ∏ x ∈ Om, (2 * wt x) := by
        rw [hprod]
        ring

end AuxM

/-- For three different odd numbers `R` and a set `W` of odd numbers from 5 on, disjoint from `R`: the relations
on the nonempty subsets `M` of `R ∪ W`, each weighted by the weight of `M \ R`, weigh at most `145/192`. -/
theorem relw_le {R W : Finset ℕ} (hRc : R.card = 3) (hR : ∀ p ∈ R, Odd p ∧ 3 ≤ p)
    (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) (hd : Disjoint R W) : relw R W ≤ 145 / 192 := by
  have hRo : ∀ p ∈ R, Odd p := fun p hp => (hR p hp).1
  rw [AuxM.relw_eq hRc.le hRo hd, AuxM.sum_nonempty_eq_max W (fun O => wtS O * AuxM.F R O)]
  have key : ∀ Om ∈ W.powerset,
      ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o), wtS (insert o Om) * AuxM.F R (insert o Om) ≤
        27 / 32 * ∏ x ∈ Om, (2 * wt x) + (if Om = ∅ then (1 / 3 - 27 / 32 : ℚ) else 0) := by
    intro Om hOm
    rw [Finset.mem_powerset] at hOm
    by_cases h0 : Om = ∅
    · subst h0
      rw [ite_eq_left rfl, Finset.prod_empty]
      have h := AuxM.single_part hRc hRo (S := W.filter (fun o => ∀ x ∈ (∅ : Finset ℕ), x < o))
        (fun p hp => hW p (Finset.mem_of_mem_filter p hp))
        (fun p hp h => Finset.disjoint_left.mp hd h (Finset.mem_of_mem_filter p hp))
      linarith
    · rw [ite_eq_right h0, add_zero]
      exact AuxM.many_part hRc hW hd hOm (Finset.ne_empty_iff_nonempty.mp h0)
  calc ∑ Om ∈ W.powerset, ∑ o ∈ W.filter (fun o => ∀ x ∈ Om, x < o),
        wtS (insert o Om) * AuxM.F R (insert o Om)
      ≤ ∑ Om ∈ W.powerset,
          (27 / 32 * ∏ x ∈ Om, (2 * wt x) + (if Om = ∅ then (1 / 3 - 27 / 32 : ℚ) else 0)) :=
        Finset.sum_le_sum key
    _ = 27 / 32 * ∏ x ∈ W, (1 + 2 * wt x) + (1 / 3 - 27 / 32) := by
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.prod_one_add,
          Finset.sum_ite_eq', ite_eq_left (Finset.empty_mem_powerset W)]
    _ ≤ 27 / 32 * (3 / 2) + (1 / 3 - 27 / 32) := by
        have := prod_one_add_two_wt_le hW
        linarith
    _ = 145 / 192 := by norm_num

end Share
