/-
"Sharing never helps", file T: two counts of relations (the paper's Lemma 5 (α): "a relation with given signs on
the other members determines its largest member", and the case of one further member).  No weights.
Prover's auxiliary lemmas: in `namespace Share.AuxT` below.
-/
import Pnq.ShareL

namespace Share

namespace AuxT

/-- The equation of a relation, in the form "twice the part is the whole". -/
theorem rel_cond_iff {M P : Finset ℕ} (hP : P ⊆ M) :
    (∑ p ∈ P, p = ∑ p ∈ M \ P, p) ↔ 2 * ∑ p ∈ P, p = ∑ p ∈ M, p := by
  have h : ∑ p ∈ M \ P, p + ∑ p ∈ P, p = ∑ p ∈ M, p := Finset.sum_sdiff hP
  omega

/-- Membership in the set that `rel M` counts. -/
theorem mem_rel_filter {M P : Finset ℕ} :
    P ∈ M.powerset.filter (fun P => ∑ p ∈ P, p = ∑ p ∈ M \ P, p) ↔
      P ⊆ M ∧ 2 * ∑ p ∈ P, p = ∑ p ∈ M, p := by
  rw [Finset.mem_filter, Finset.mem_powerset]
  constructor
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (rel_cond_iff h1).mp h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨h1, (rel_cond_iff h1).mpr h2⟩

/-- Two sets with equal sums whose two differences lie in a set of at most three odd numbers are equal. -/
theorem eq_of_sum_eq {R : Finset ℕ} (hRc : R.card ≤ 3) (hR : ∀ p ∈ R, Odd p) {P₁ P₂ : Finset ℕ}
    (h1 : P₁ \ P₂ ⊆ R) (h2 : P₂ \ P₁ ⊆ R) (hs : ∑ p ∈ P₁, p = ∑ p ∈ P₂, p) : P₁ = P₂ := by
  by_contra hne
  have hNR : (P₁ \ P₂) ∪ (P₂ \ P₁) ⊆ R := Finset.union_subset h1 h2
  have hNne : ((P₁ \ P₂) ∪ (P₂ \ P₁)).Nonempty := by
    rw [← Finset.ne_empty_iff_nonempty]
    intro h0
    rw [Finset.union_eq_empty] at h0
    exact hne (Finset.Subset.antisymm (Finset.sdiff_eq_empty_iff_subset.mp h0.1)
      (Finset.sdiff_eq_empty_iff_subset.mp h0.2))
  have hrel : rel ((P₁ \ P₂) ∪ (P₂ \ P₁)) = 0 :=
    rel_small (fun p hp => hR p (hNR hp)) hNne ((Finset.card_le_card hNR).trans hRc)
  have hmem : P₁ \ P₂ ∈ ((P₁ \ P₂) ∪ (P₂ \ P₁)).powerset.filter
      (fun P => ∑ p ∈ P, p = ∑ p ∈ ((P₁ \ P₂) ∪ (P₂ \ P₁)) \ P, p) := by
    rw [Finset.mem_filter, Finset.mem_powerset]
    refine ⟨Finset.subset_union_left, ?_⟩
    have hd : ((P₁ \ P₂) ∪ (P₂ \ P₁)) \ (P₁ \ P₂) = P₂ \ P₁ := by
      ext x
      simp only [Finset.mem_sdiff, Finset.mem_union]
      tauto
    rw [hd]
    have e1 : ∑ p ∈ P₁ ∩ P₂, p + ∑ p ∈ P₁ \ P₂, p = ∑ p ∈ P₁, p :=
      Finset.sum_inter_add_sum_sdiff P₁ P₂ (fun p => p)
    have e2 : ∑ p ∈ P₂ ∩ P₁, p + ∑ p ∈ P₂ \ P₁, p = ∑ p ∈ P₂, p :=
      Finset.sum_inter_add_sum_sdiff P₂ P₁ (fun p => p)
    rw [Finset.inter_comm] at e2
    omega
  unfold rel at hrel
  rw [Finset.card_eq_zero] at hrel
  rw [hrel] at hmem
  exact Finset.notMem_empty _ hmem

/-- Three different odd numbers and one more number carry at most two relations. -/
theorem rel_full_le {R : Finset ℕ} (hRc : R.card = 3) (hR : ∀ p ∈ R, Odd p) (o : ℕ) :
    rel (R ∪ {o}) ≤ 2 := by
  have hc : (Finset.univ : Finset Bool).card = 2 := rfl
  unfold rel
  rw [← hc]
  refine Finset.card_le_card_of_injOn (fun P => decide (o ∈ P)) (fun P _ => ?_) ?_
  · exact Finset.mem_coe.mpr (Finset.mem_univ _)
  · intro P₁ h₁ P₂ h₂ h
    rw [Finset.mem_coe, mem_rel_filter] at h₁ h₂
    have hiff : o ∈ P₁ ↔ o ∈ P₂ := by simpa using h
    have sub : ∀ {P Q : Finset ℕ}, P ⊆ R ∪ {o} → (o ∈ P → o ∈ Q) → P \ Q ⊆ R := by
      intro P Q hP hPQ x hx
      rw [Finset.mem_sdiff] at hx
      have hx' := hP hx.1
      rw [Finset.mem_union, Finset.mem_singleton] at hx'
      rcases hx' with hx' | rfl
      · exact hx'
      · exact absurd (hPQ hx.1) hx.2
    exact eq_of_sum_eq hRc.le hR (sub h₁.1 hiff.mp) (sub h₂.1 hiff.mpr) (by omega)

/-- A relation on `S ∪ {o}`, with `o` taken out of its part. -/
theorem rel_erase {S : Finset ℕ} {o : ℕ} (hoS : o ∉ S) {P : Finset ℕ}
    (h : 2 * ∑ p ∈ P, p = ∑ p ∈ S ∪ {o}, p) :
    (o ∈ P ∧ 2 * ∑ p ∈ P.erase o, p + o = ∑ p ∈ S, p) ∨
      (o ∉ P ∧ 2 * ∑ p ∈ P.erase o, p = ∑ p ∈ S, p + o) := by
  have hS : ∑ p ∈ S ∪ {o}, p = ∑ p ∈ S, p + o := by
    rw [Finset.sum_union (Finset.disjoint_singleton_right.mpr hoS), Finset.sum_singleton]
  by_cases ho : o ∈ P
  · left
    have e : ∑ p ∈ P.erase o, p + o = ∑ p ∈ P, p := Finset.sum_erase_add P (fun p => p) ho
    exact ⟨ho, by omega⟩
  · right
    rw [Finset.erase_eq_of_notMem ho]
    exact ⟨ho, by omega⟩

/-- The relations on the sets `S ∪ {o}`, `o` in a set of positive numbers outside `S`, are at most
`2 ^ #S` in number: the part without `o` determines `o` and its side. -/
theorem sum_rel_le (S Wm : Finset ℕ) (h0 : ∀ o ∈ Wm, 0 < o) (hd : ∀ o ∈ Wm, o ∉ S) :
    ∑ o ∈ Wm, rel (S ∪ {o}) ≤ 2 ^ S.card := by
  unfold rel
  rw [← Finset.card_sigma, ← Finset.card_powerset]
  refine Finset.card_le_card_of_injOn (fun x => x.2.erase x.1) ?_ ?_
  · rintro ⟨o, P⟩ hx
    rw [Finset.mem_coe, Finset.mem_sigma, mem_rel_filter] at hx
    dsimp only at hx
    rw [Finset.mem_coe, Finset.mem_powerset]
    intro x hx'
    rw [Finset.mem_erase] at hx'
    have hxS := hx.2.1 hx'.2
    rw [Finset.mem_union, Finset.mem_singleton] at hxS
    rcases hxS with hxS | hxS
    · exact hxS
    · exact absurd hxS hx'.1
  · rintro ⟨o, P⟩ hx ⟨o', P'⟩ hx' heq
    rw [Finset.mem_coe, Finset.mem_sigma, mem_rel_filter] at hx hx'
    dsimp only at hx hx'
    obtain ⟨ho, -, hP⟩ := hx
    obtain ⟨ho', -, hP'⟩ := hx'
    have p0 := h0 o ho
    have p0' := h0 o' ho'
    change P.erase o = P'.erase o' at heq
    rcases rel_erase (hd o ho) hP with ⟨m1, e1⟩ | ⟨m1, e1⟩ <;>
      rcases rel_erase (hd o' ho') hP' with ⟨m2, e2⟩ | ⟨m2, e2⟩ <;>
      rw [heq] at e1
    · obtain rfl : o = o' := by omega
      obtain rfl : P = P' := by
        rw [← Finset.insert_erase m1, heq, Finset.insert_erase m2]
      rfl
    · omega
    · omega
    · obtain rfl : o = o' := by omega
      obtain rfl : P = P' := by
        rw [← Finset.erase_eq_of_notMem m1, heq, Finset.erase_eq_of_notMem m2]
      rfl

/-- The subsets of `R`, each counted with the number of its subsets, are `3 ^ #R` in number. -/
theorem sum_two_pow_card (R : Finset ℕ) : ∑ D ∈ R.powerset, 2 ^ D.card = 3 ^ R.card := by
  have h := Finset.sum_pow_mul_eq_add_pow (2 : ℕ) 1 R
  simpa using h

end AuxT

/-- For three different odd numbers `R` and one more odd number `o`: the subsets of `R` together with `o` carry
at most two relations in all (only `R ∪ {o}` can carry any, and at most one up to the common sign). -/
theorem rel_root_one {R : Finset ℕ} (hRc : R.card = 3) (hR : ∀ p ∈ R, Odd p) {o : ℕ} (ho : Odd o)
    (hoR : o ∉ R) : ∑ D ∈ R.powerset, rel (D ∪ {o}) ≤ 2 := by
  have hs : ∑ D ∈ R.powerset, rel (D ∪ {o}) = rel (R ∪ {o}) := by
    refine Finset.sum_eq_single_of_mem R (Finset.mem_powerset.mpr (Finset.Subset.refl R)) ?_
    intro D hD hne
    rw [Finset.mem_powerset] at hD
    refine rel_small ?_ ⟨o, Finset.mem_union_right _ (Finset.mem_singleton_self o)⟩ ?_
    · intro p hp
      rw [Finset.mem_union, Finset.mem_singleton] at hp
      rcases hp with hp | rfl
      · exact hR p (hD hp)
      · exact ho
    · have h1 : D.card < R.card := Finset.card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨hD, hne⟩)
      have h2 := Finset.card_union_le D {o}
      rw [Finset.card_singleton] at h2
      omega
  rw [hs]
  exact AuxT.rel_full_le hRc hR o

/-- A relation is determined by its members and signs other than one member `o`: for sets `R`, `Om` and a set
`Wm` of positive numbers outside `R` and `Om`, the relations on the sets `D ∪ Om ∪ {o}` (`D ⊆ R`, `o ∈ Wm`) are
at most `3 ^ #R * 2 ^ #Om` in number. -/
theorem rel_largest (R Om Wm : Finset ℕ) (h0 : ∀ o ∈ Wm, 0 < o) (hd : ∀ o ∈ Wm, o ∉ R ∧ o ∉ Om) :
    ∑ o ∈ Wm, ∑ D ∈ R.powerset, rel (D ∪ Om ∪ {o}) ≤ 3 ^ R.card * 2 ^ Om.card := by
  rw [Finset.sum_comm]
  calc ∑ D ∈ R.powerset, ∑ o ∈ Wm, rel (D ∪ Om ∪ {o})
      ≤ ∑ D ∈ R.powerset, 2 ^ D.card * 2 ^ Om.card := by
        refine Finset.sum_le_sum (fun D hD => ?_)
        rw [Finset.mem_powerset] at hD
        have hdis : ∀ o ∈ Wm, o ∉ D ∪ Om := by
          intro o ho h
          rw [Finset.mem_union] at h
          rcases h with h | h
          · exact (hd o ho).1 (hD h)
          · exact (hd o ho).2 h
        calc ∑ o ∈ Wm, rel (D ∪ Om ∪ {o}) ≤ 2 ^ (D ∪ Om).card := AuxT.sum_rel_le (D ∪ Om) Wm h0 hdis
          _ ≤ 2 ^ (D.card + Om.card) :=
              Nat.pow_le_pow_right (by norm_num) (Finset.card_union_le D Om)
          _ = 2 ^ D.card * 2 ^ Om.card := pow_add 2 _ _
    _ = 3 ^ R.card * 2 ^ Om.card := by
        rw [← Finset.sum_mul, AuxT.sum_two_pow_card]

end Share
