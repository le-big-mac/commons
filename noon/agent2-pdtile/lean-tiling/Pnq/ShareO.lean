/-
"Sharing never helps", file O: the bad pairs of the first kind have addresses (the paper's Lemma 5 (β): "choose an
edge {p, q} ⊆ Y, put s := min(Y ∖ {p, q}) and Y_0 := {p, q, s}").
Prover's auxiliary lemmas: in `namespace Share.AuxO` below.
-/
import Pnq.ShareL
import Pnq.ShareN

namespace Share

namespace AuxO

/-- The weight of `Y` times the number of relations on the nonempty subsets of `Y`. -/
def hY (Y : Finset ℕ) : ℚ := wtS Y * ∑ M ∈ Y.powerset.filter (fun M => M.Nonempty), (rel M : ℚ)

theorem hY_nonneg (Y : Finset ℕ) : 0 ≤ hY Y := by
  unfold hY
  exact mul_nonneg (wtS_pos Y).le (Finset.sum_nonneg fun M _ => Nat.cast_nonneg _)

/-- At most three odd numbers carry no relation at all. -/
theorem hY_eq_zero {Y : Finset ℕ} (ho : ∀ p ∈ Y, Odd p) (hc : Y.card ≤ 3) : hY Y = 0 := by
  unfold hY
  rw [Finset.sum_eq_zero, mul_zero]
  intro M hM
  rw [Finset.mem_filter, Finset.mem_powerset] at hM
  have h0 : rel M = 0 :=
    rel_small (fun p hp => ho p (hM.1 hp)) hM.2 ((Finset.card_le_card hM.1).trans hc)
  rw [h0, Nat.cast_zero]

/-- The left side as a sum of `hY` over the subsets of `V` that are not independent. -/
theorem XYM_eq (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) :
    XYM (fun Y _ => ¬ Indep adj Y) V =
      ∑ Y ∈ V.powerset.filter (fun Y => ¬ Indep adj Y), hY Y := by
  rw [Finset.sum_filter]
  unfold XYM
  refine Finset.sum_congr rfl fun Y _ => ?_
  by_cases hI : Indep adj Y
  · simp [hI]
  · simp [hI, hY, Finset.mul_sum]

/-- The right side as a sum of `hY (T ∪ Z)` over the addresses `(T, s)` and the sets `Z`. -/
theorem addr1_eq (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) :
    addr1 adj V = ∑ T ∈ V.powerset.filter (fun T => T.card = 3 ∧ ¬ Indep adj T), ∑ s ∈ T,
      ∑ Z ∈ (above V s \ T).powerset, hY (T ∪ Z) := by
  unfold addr1 coreSum
  refine Finset.sum_congr rfl fun T _ => Finset.sum_congr rfl fun s _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun Z hZ => ?_
  rw [Finset.mem_powerset] at hZ
  have hd : Disjoint T Z := by
    rw [Finset.disjoint_left]
    intro x hxT hxZ
    exact (Finset.mem_sdiff.mp (hZ hxZ)).2 hxT
  have hw : wtS (T ∪ Z) = wtS T * wtS Z := by
    unfold wtS
    exact Finset.prod_union hd
  unfold hY
  rw [hw]
  ring

/-- Every subset of `V` with at least four members that is not independent has an address: an edge
`{p, q}`, the least member `s` of the rest, `T = {p, q, s}` and `Z = Y \ T`. -/
theorem cover (adj : ℕ → ℕ → Prop) [DecidableRel adj] {V Y : Finset ℕ} (hYV : Y ⊆ V)
    (hI : ¬ Indep adj Y) (hc : 4 ≤ Y.card) :
    ∃ T ∈ V.powerset.filter (fun T => T.card = 3 ∧ ¬ Indep adj T), ∃ s ∈ T,
      ∃ Z ∈ (above V s \ T).powerset, T ∪ Z = Y := by
  unfold Indep at hI
  push Not at hI
  obtain ⟨p, hp, q, hq, hpq, hadj⟩ := hI
  have hne : (Y \ {p, q}).Nonempty := by
    rw [← Finset.card_pos]
    have h1 : ({p, q} : Finset ℕ).card ≤ 2 := Finset.card_le_two
    have h2 := Finset.le_card_sdiff ({p, q} : Finset ℕ) Y
    omega
  have hsmem := Finset.min'_mem _ hne
  have hsle : ∀ z ∈ Y \ {p, q}, (Y \ {p, q}).min' hne ≤ z := fun z hz => Finset.min'_le _ z hz
  generalize (Y \ {p, q}).min' hne = s at hsmem hsle
  rw [Finset.mem_sdiff, Finset.mem_insert, Finset.mem_singleton, not_or] at hsmem
  obtain ⟨hsY, hsp, hsq⟩ := hsmem
  have hTY : ({p, q, s} : Finset ℕ) ⊆ Y := by
    intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl | rfl <;> assumption
  refine ⟨{p, q, s}, ?_, s, by simp, Y \ {p, q, s}, ?_, Finset.union_sdiff_of_subset hTY⟩
  · rw [Finset.mem_filter, Finset.mem_powerset]
    refine ⟨hTY.trans hYV, ?_, ?_⟩
    · rw [Finset.card_insert_of_notMem, Finset.card_insert_of_notMem, Finset.card_singleton]
      · rw [Finset.mem_singleton]
        exact fun h => hsq h.symm
      · rw [Finset.mem_insert, Finset.mem_singleton, not_or]
        exact ⟨hpq, fun h => hsp h.symm⟩
    · intro hT
      exact hT p (by simp) q (by simp) hpq hadj
  · rw [Finset.mem_powerset]
    intro z hz
    rw [Finset.mem_sdiff] at hz ⊢
    refine ⟨?_, hz.2⟩
    unfold above
    rw [Finset.mem_filter]
    refine ⟨hYV hz.1, ?_⟩
    have hz2 := hz.2
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hz2
    have hzmem : z ∈ Y \ {p, q} := by
      rw [Finset.mem_sdiff, Finset.mem_insert, Finset.mem_singleton, not_or]
      exact ⟨hz.1, hz2.1, hz2.2.1⟩
    exact lt_of_le_of_ne (hsle z hzmem) (Ne.symm hz2.2.2)

/-- A sum of nonnegative terms over `S` is at most the sum over an index set whose image covers the
members of `S` with a term different from `0`. -/
theorem sum_le_of_cover {ι κ : Type*} (S : Finset ι) (I : Finset κ) (f : ι → ℚ)
    (φ : κ → ι) (hf : ∀ y, 0 ≤ f y) (hc : ∀ y ∈ S, f y ≠ 0 → ∃ i ∈ I, φ i = y) :
    ∑ y ∈ S, f y ≤ ∑ i ∈ I, f (φ i) := by
  classical
  calc ∑ y ∈ S, f y = ∑ y ∈ S.filter (fun y => f y ≠ 0), f y :=
        (Finset.sum_filter_ne_zero S).symm
    _ ≤ ∑ y ∈ I.image φ, f y := by
        refine Finset.sum_le_sum_of_subset_of_nonneg ?_ fun y _ _ => hf y
        intro y hy
        rw [Finset.mem_filter] at hy
        rw [Finset.mem_image]
        exact hc y hy.1 hy.2
    _ ≤ ∑ i ∈ I, f (φ i) := Finset.sum_image_le_of_nonneg fun y _ => hf y

theorem main (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    XYM (fun Y _ => ¬ Indep adj Y) V ≤ addr1 adj V := by
  rw [XYM_eq, addr1_eq]
  have hsig : ∑ T ∈ V.powerset.filter (fun T => T.card = 3 ∧ ¬ Indep adj T), ∑ s ∈ T,
      ∑ Z ∈ (above V s \ T).powerset, hY (T ∪ Z) =
      ∑ x ∈ (V.powerset.filter (fun T => T.card = 3 ∧ ¬ Indep adj T)).sigma
        (fun T => T.sigma (fun s => (above V s \ T).powerset)), hY (x.1 ∪ x.2.2) := by
    rw [Finset.sum_sigma]
    refine Finset.sum_congr rfl fun T _ => ?_
    rw [Finset.sum_sigma]
  rw [hsig]
  refine sum_le_of_cover _ _ hY (fun x : (_ : Finset ℕ) × (_ : ℕ) × Finset ℕ => x.1 ∪ x.2.2)
    hY_nonneg ?_
  intro Y hYm hne
  rw [Finset.mem_filter, Finset.mem_powerset] at hYm
  have hc : 4 ≤ Y.card := by
    by_contra hlt
    exact hne (hY_eq_zero (fun p hp => (hV p (hYm.1 hp)).1) (by omega))
  obtain ⟨T, hT, s, hs, Z, hZ, hTZ⟩ := cover adj hYm.1 hYm.2 hc
  exact ⟨⟨T, s, Z⟩, by simp only [Finset.mem_sigma]; exact ⟨hT, hs, hZ⟩, hTZ⟩

end AuxO

/-- The pairs `M ⊆ Y ⊆ V` with `Y` not independent weigh at most the address sum of the first kind: every such
`Y` that carries a relation is `T ∪ Z` for a 3-set `T ⊆ Y` that is not independent, a member `s` of `T`, and a
set `Z` of members of `V` above `s` outside `T`. -/
theorem XB1_cover (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) :
    XYM (fun Y _ => ¬ Indep adj Y) V ≤ addr1 adj V := by
  exact AuxO.main adj V hV

end Share
