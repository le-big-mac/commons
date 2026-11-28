/-
"Sharing never helps", file S: the number of sign patterns at which two sets have equal values (the paper's
Lemma 4: "the signs e on M with this property correspond one to one to the signs η with sum 0").
No system and no property of the numbers is used.
Prover's auxiliary lemmas: in `namespace Share.AuxS` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxS

/-- The value of `T` at the pattern "`+` on `P`, `-` elsewhere" as a plain signed sum. -/
theorem sval_pattern (P T : Finset ℕ) :
    sval (fun p => some (decide (p ∈ P))) T = ∑ p ∈ T, if p ∈ P then (p : ℤ) else -(p : ℤ) := by
  unfold sval
  refine Finset.sum_congr rfl (fun p _ => ?_)
  by_cases h : p ∈ P <;> simp [h]

/-- The condition of `rel` (an equation between two sums of natural numbers) as a signed sum over `M`
that vanishes. -/
theorem rel_cond_iff {M Q : Finset ℕ} (hQ : Q ⊆ M) :
    (∑ p ∈ Q, p = ∑ p ∈ M \ Q, p) ↔
      ∑ p ∈ M, (if p ∈ Q then (p : ℤ) else -(p : ℤ)) = 0 := by
  rw [Finset.sum_ite, Finset.filter_mem_eq_inter, Finset.filter_notMem_eq_sdiff,
    Finset.inter_eq_right.mpr hQ, Finset.sum_neg_distrib]
  constructor
  · intro h
    have h' : ((∑ p ∈ Q, p : ℕ) : ℤ) = ((∑ p ∈ M \ Q, p : ℕ) : ℤ) := by rw [h]
    push_cast at h'
    linarith
  · intro h
    have h' : ((∑ p ∈ Q, p : ℕ) : ℤ) = ((∑ p ∈ M \ Q, p : ℕ) : ℤ) := by
      push_cast
      linarith
    exact_mod_cast h'

/-- The heart of the count: `T` and `T'` have equal values at the pattern `P` if and only if the signed sum
over `T ∆ T'` vanishes, where the members of `T \ T'` keep their signs and those of `T' \ T` change them. -/
theorem key (T T' P : Finset ℕ) :
    sval (fun p => some (decide (p ∈ P))) T = sval (fun p => some (decide (p ∈ P))) T' ↔
      ∑ p ∈ symmDiff T T',
        (if p ∈ (P ∩ (T \ T')) ∪ ((T' \ T) \ P) then (p : ℤ) else -(p : ℤ)) = 0 := by
  rw [sval_pattern, sval_pattern]
  have h1 := Finset.sum_inter_add_sum_sdiff T T' (fun p => if p ∈ P then (p : ℤ) else -(p : ℤ))
  have h2 := Finset.sum_inter_add_sum_sdiff T' T (fun p => if p ∈ P then (p : ℤ) else -(p : ℤ))
  rw [Finset.inter_comm] at h2
  have h3 : ∑ p ∈ symmDiff T T',
        (if p ∈ (P ∩ (T \ T')) ∪ ((T' \ T) \ P) then (p : ℤ) else -(p : ℤ)) =
      ∑ p ∈ T \ T', (if p ∈ P then (p : ℤ) else -(p : ℤ)) -
        ∑ p ∈ T' \ T, (if p ∈ P then (p : ℤ) else -(p : ℤ)) := by
    rw [Finset.symmDiff_def, Finset.sum_union disjoint_sdiff_sdiff, sub_eq_add_neg,
      ← Finset.sum_neg_distrib]
    congr 1
    · refine Finset.sum_congr rfl (fun p hp => ?_)
      have hiff : p ∈ (P ∩ (T \ T')) ∪ ((T' \ T) \ P) ↔ p ∈ P := by
        simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff] at hp ⊢
        tauto
      simp only [hiff]
    · refine Finset.sum_congr rfl (fun p hp => ?_)
      have hiff : p ∈ (P ∩ (T \ T')) ∪ ((T' \ T) \ P) ↔ p ∉ P := by
        simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff] at hp ⊢
        tauto
      by_cases h : p ∈ P <;> simp [hiff, h]
  rw [h3]
  constructor <;> intro h <;> linarith

/-- The image of a pattern lies in `T ∆ T'`. -/
theorem fwd_subset (T T' P : Finset ℕ) : (P ∩ (T \ T')) ∪ ((T' \ T) \ P) ⊆ symmDiff T T' := by
  intro x hx
  simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff, Finset.mem_symmDiff] at hx ⊢
  tauto

/-- The pattern built from a subset of `T ∩ T'` and a subset of `T ∆ T'` lies in `T ∪ T'`. -/
theorem back_subset {T T' X Q : Finset ℕ} (hX : X ⊆ T ∩ T') (hQ : Q ⊆ symmDiff T T') :
    X ∪ (Q ∩ (T \ T')) ∪ ((T' \ T) \ Q) ⊆ T ∪ T' := by
  intro x hx
  have h1 := @hX x
  have h2 := @hQ x
  simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff, Finset.mem_symmDiff] at hx h1 h2 ⊢
  tauto

/-- Back after forth gives the pattern again. -/
theorem back_fwd {T T' P : Finset ℕ} (hP : P ⊆ T ∪ T') :
    (P ∩ (T ∩ T')) ∪ (((P ∩ (T \ T')) ∪ ((T' \ T) \ P)) ∩ (T \ T')) ∪
      ((T' \ T) \ ((P ∩ (T \ T')) ∪ ((T' \ T) \ P))) = P := by
  ext x
  have h := @hP x
  simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff] at h ⊢
  tauto

/-- Forth after back, first component. -/
theorem fwd_back_fst {T T' X Q : Finset ℕ} (hX : X ⊆ T ∩ T') (hQ : Q ⊆ symmDiff T T') :
    (X ∪ (Q ∩ (T \ T')) ∪ ((T' \ T) \ Q)) ∩ (T ∩ T') = X := by
  ext x
  have h1 := @hX x
  have h2 := @hQ x
  simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff, Finset.mem_symmDiff] at h1 h2 ⊢
  tauto

/-- Forth after back, second component. -/
theorem fwd_back_snd {T T' X Q : Finset ℕ} (hX : X ⊆ T ∩ T') (hQ : Q ⊆ symmDiff T T') :
    ((X ∪ (Q ∩ (T \ T')) ∪ ((T' \ T) \ Q)) ∩ (T \ T')) ∪
      ((T' \ T) \ (X ∪ (Q ∩ (T \ T')) ∪ ((T' \ T) \ Q))) = Q := by
  ext x
  have h1 := @hX x
  have h2 := @hQ x
  simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff, Finset.mem_symmDiff] at h1 h2 ⊢
  tauto

/-- `T ∪ T'` is the disjoint union of `T ∆ T'` and `T ∩ T'`. -/
theorem card_union_sub (T T' : Finset ℕ) :
    (T ∪ T').card - (symmDiff T T').card = (T ∩ T').card := by
  have h : symmDiff T T' ∪ (T ∩ T') = T ∪ T' := by
    ext x
    simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_symmDiff]
    tauto
  have hd : Disjoint (symmDiff T T') (T ∩ T') := by
    rw [Finset.disjoint_left]
    intro x hx
    simp only [Finset.mem_inter, Finset.mem_symmDiff] at hx ⊢
    tauto
  rw [← h, Finset.card_union_of_disjoint hd]
  omega

end AuxS

/-- Give the members of `P` the sign `+` and all other numbers the sign `-`.  The subsets `P` of `T ∪ T'` at which
`T` and `T'` have equal values are `2 ^ (#(T ∪ T') - #(T ∆ T')) * rel (T ∆ T')` in number. -/
theorem sign_count (T T' : Finset ℕ) :
    ((T ∪ T').powerset.filter (fun P => sval (fun p => some (decide (p ∈ P))) T =
        sval (fun p => some (decide (p ∈ P))) T')).card =
      2 ^ ((T ∪ T').card - (symmDiff T T').card) * rel (symmDiff T T') := by
  rw [AuxS.card_union_sub, ← Finset.card_powerset, rel, ← Finset.card_product]
  refine Finset.card_nbij' (fun P => (P ∩ (T ∩ T'), (P ∩ (T \ T')) ∪ ((T' \ T) \ P)))
    (fun X => X.1 ∪ (X.2 ∩ (T \ T')) ∪ ((T' \ T) \ X.2)) ?_ ?_ ?_ ?_
  · intro P hP
    rw [Finset.mem_coe, Finset.mem_filter, Finset.mem_powerset] at hP
    rw [Finset.mem_coe, Finset.mem_product, Finset.mem_powerset, Finset.mem_filter,
      Finset.mem_powerset]
    exact ⟨Finset.inter_subset_right, AuxS.fwd_subset T T' P,
      (AuxS.rel_cond_iff (AuxS.fwd_subset T T' P)).mpr ((AuxS.key T T' P).mp hP.2)⟩
  · intro X hX
    rw [Finset.mem_coe, Finset.mem_product, Finset.mem_powerset, Finset.mem_filter,
      Finset.mem_powerset] at hX
    rw [Finset.mem_coe, Finset.mem_filter, Finset.mem_powerset]
    refine ⟨AuxS.back_subset hX.1 hX.2.1, ?_⟩
    rw [AuxS.key, AuxS.fwd_back_snd hX.1 hX.2.1]
    exact (AuxS.rel_cond_iff hX.2.1).mp hX.2.2
  · intro P hP
    rw [Finset.mem_coe, Finset.mem_filter, Finset.mem_powerset] at hP
    exact AuxS.back_fwd hP.1
  · intro X hX
    rw [Finset.mem_coe, Finset.mem_product, Finset.mem_powerset, Finset.mem_filter,
      Finset.mem_powerset] at hX
    exact Prod.ext (AuxS.fwd_back_fst hX.1 hX.2.1) (AuxS.fwd_back_snd hX.1 hX.2.1)

end Share
