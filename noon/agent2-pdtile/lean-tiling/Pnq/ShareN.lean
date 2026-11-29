/-
"Sharing never helps", file N: the core sum (the paper's Lemma 5 (β), the sum over the supersets).
Prover's auxiliary lemmas: in `namespace Share.AuxN` below.
-/
import Pnq.ShareL
import Pnq.ShareM

namespace Share

namespace AuxN

/-- The weights of the sets `Z` with `N ⊆ Z ⊆ W` sum to the weight of `N` times the product of `1 + wt p`
over the members `p` of `W` outside `N`. -/
theorem sum_wtS_between {N W : Finset ℕ} (hN : N ⊆ W) :
    ∑ Z ∈ W.powerset.filter (fun Z => N ⊆ Z), wtS Z = wtS N * ∏ p ∈ W \ N, (1 + wt p) := by
  rw [Finset.prod_one_add, Finset.mul_sum]
  symm
  refine Finset.sum_bij' (fun t _ => N ∪ t) (fun Z _ => Z \ N) ?_ ?_ ?_ ?_ ?_
  · intro t ht
    rw [Finset.mem_powerset] at ht
    rw [Finset.mem_filter, Finset.mem_powerset]
    exact ⟨Finset.union_subset hN (ht.trans Finset.sdiff_subset), Finset.subset_union_left⟩
  · intro Z hZ
    rw [Finset.mem_filter, Finset.mem_powerset] at hZ
    rw [Finset.mem_powerset]
    exact Finset.sdiff_subset_sdiff hZ.1 (Finset.Subset.refl _)
  · intro t ht
    rw [Finset.mem_powerset] at ht
    have hdis : Disjoint t N := Finset.disjoint_of_subset_left ht Finset.sdiff_disjoint
    ext x
    have hx : x ∈ t → x ∉ N := fun h1 h2 => Finset.disjoint_left.mp hdis h1 h2
    simp only [Finset.mem_sdiff, Finset.mem_union]
    tauto
  · intro Z hZ
    rw [Finset.mem_filter] at hZ
    exact Finset.union_sdiff_of_subset hZ.2
  · intro t ht
    rw [Finset.mem_powerset] at ht
    have hdis : Disjoint N t := (Finset.disjoint_of_subset_left ht Finset.sdiff_disjoint).symm
    unfold wtS
    rw [Finset.prod_union hdis]

/-- The core sum with the two sums exchanged: over the nonempty `M ⊆ R ∪ W`, the number of relations on `M`
times the weight of the sets `Z` with `M \ R ⊆ Z ⊆ W`. -/
theorem coreSum_eq (R W : Finset ℕ) :
    coreSum R W = ∑ M ∈ (R ∪ W).powerset.filter (fun M => M.Nonempty),
      (rel M : ℚ) * ∑ Z ∈ W.powerset.filter (fun Z => M \ R ⊆ Z), wtS Z := by
  unfold coreSum
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm' (s' := fun M => W.powerset.filter (fun Z => M \ R ⊆ Z))
    (t' := (R ∪ W).powerset.filter (fun M => M.Nonempty))]
  · exact Finset.sum_congr rfl fun M _ => Finset.sum_congr rfl fun Z _ => mul_comm _ _
  · intro Z M
    simp only [Finset.mem_powerset, Finset.mem_filter]
    constructor
    · rintro ⟨hZ, hM, hne⟩
      exact ⟨⟨hZ, sdiff_le_iff.mpr hM⟩, ⟨hM.trans (Finset.union_subset_union_right hZ), hne⟩⟩
    · rintro ⟨⟨hZ, hMR⟩, _, hne⟩
      exact ⟨hZ, sdiff_le_iff.mp hMR, hne⟩

/-- The core sum is at most `6/5` times the weighted number of relations. -/
theorem coreSum_le_relw {R W : Finset ℕ} (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) :
    coreSum R W ≤ 6 / 5 * relw R W := by
  rw [coreSum_eq]
  unfold relw
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun M hM => ?_
  rw [Finset.mem_filter, Finset.mem_powerset] at hM
  have hN : M \ R ⊆ W := sdiff_le_iff.mpr hM.1
  rw [sum_wtS_between hN]
  have hp : ∏ p ∈ W \ (M \ R), (1 + wt p) ≤ 6 / 5 :=
    prod_one_add_wt_le fun p hp => hW p (Finset.sdiff_subset hp)
  have hr : (0 : ℚ) ≤ (rel M : ℚ) := Nat.cast_nonneg _
  have hw : 0 ≤ wtS (M \ R) := (wtS_pos _).le
  calc (rel M : ℚ) * (wtS (M \ R) * ∏ p ∈ W \ (M \ R), (1 + wt p))
      ≤ (rel M : ℚ) * (wtS (M \ R) * (6 / 5)) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hp hw) hr
    _ = 6 / 5 * ((rel M : ℚ) * wtS (M \ R)) := by ring

end AuxN

/-- For three different odd numbers `R` and a set `W` of odd numbers from 5 on, disjoint from `R`:
the sum over `Z ⊆ W` of the weight of `Z` times the number of relations on nonempty subsets of `R ∪ Z` is at
most `29/32` (`= 6/5 * 145/192`). -/
theorem coreSum_le {R W : Finset ℕ} (hRc : R.card = 3) (hR : ∀ p ∈ R, Odd p ∧ 3 ≤ p)
    (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) (hd : Disjoint R W) : coreSum R W ≤ 29 / 32 := by
  have h1 : coreSum R W ≤ 6 / 5 * relw R W := AuxN.coreSum_le_relw hW
  have h2 : relw R W ≤ 145 / 192 := relw_le hRc hR hW hd
  linarith

end Share
