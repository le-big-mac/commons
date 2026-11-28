/-
"Sharing never helps", file E: the lex order and the graph lemma (the paper's Lemma 2).
Prover's auxiliary lemmas: in `namespace Share.AuxE` below.
-/
import Pnq.ShareD

namespace Share

namespace AuxE

/-- The lex order in its usual form: some `m` lies in `U` and not in `U'`, and the two sets agree below `m`. -/
theorem lexLT_iff (U U' : Finset ℕ) :
    lexLT U U' ↔ ∃ m ∈ U, m ∉ U' ∧ ∀ x < m, (x ∈ U ↔ x ∈ U') := by
  constructor
  · rintro ⟨m₀, hm₀, hm₀', h⟩
    have hex : ∃ k, k ∈ U ∧ k ∉ U' := ⟨m₀, hm₀, hm₀'⟩
    refine ⟨Nat.find hex, (Nat.find_spec hex).1, (Nat.find_spec hex).2, ?_⟩
    intro x hx
    constructor
    · intro hxU
      by_contra hxU'
      exact Nat.find_min hex hx ⟨hxU, hxU'⟩
    · intro hxU'
      by_contra hxU
      have h1 := h x hxU' hxU
      have h2 : Nat.find hex ≤ m₀ := Nat.find_min' hex ⟨hm₀, hm₀'⟩
      omega
  · rintro ⟨m, hm, hm', h⟩
    unfold lexLT
    refine ⟨m, hm, hm', ?_⟩
    intro x hxU' hxU
    by_contra hlt
    have hle : x ≤ m := Nat.le_of_not_lt hlt
    rcases Nat.lt_or_eq_of_le hle with hlt' | heq
    · exact hxU ((h x hlt').2 hxU')
    · exact hxU (by rw [heq]; exact hm)

/-- A maximal independent subset of `V` is a subset of `V`. -/
theorem mis_subset {adj : ℕ → ℕ → Prop} [DecidableRel adj] {V U : Finset ℕ} (hU : U ∈ mis adj V) :
    U ⊆ V := by
  unfold mis at hU
  exact Finset.mem_powerset.1 (Finset.mem_filter.1 hU).1

/-- A maximal independent subset of `V` is independent. -/
theorem mis_indep {adj : ℕ → ℕ → Prop} [DecidableRel adj] {V U : Finset ℕ} (hU : U ∈ mis adj V) :
    Indep adj U := by
  unfold mis at hU
  exact (Finset.mem_filter.1 hU).2.1

/-- Lemma 2 (ii) with the order: if `T ∪ T'` is independent, the completion of `T'` comes before the
completion of `T`, and `T'` does not lie in the completion of `T`, then the pair is bad of the second
kind. -/
theorem bad_of_lex (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p)
    {V T T' : Finset ℕ} (hT : T ⊆ V) (hT' : T' ⊆ V) (hI : Indep adj (T ∪ T'))
    (hlt : lexLT (greedy adj V T') (greedy adj V T)) (h1 : ¬ T' ⊆ greedy adj V T) :
    Bad2 adj V (T ∪ T') (symmDiff T T') := by
  have hIT : Indep adj T := by
    intro p hp q hq hpq
    exact hI p (Finset.mem_union_left _ hp) q (Finset.mem_union_left _ hq) hpq
  have hIT' : Indep adj T' := by
    intro p hp q hq hpq
    exact hI p (Finset.mem_union_right _ hp) q (Finset.mem_union_right _ hq) hpq
  have hUiI : Indep adj (greedy adj V T') := mis_indep (greedy_mem_mis adj hs hT' hIT')
  have hTUj : T ⊆ greedy adj V T := greedy_subset_left adj V T
  have hT'Ui : T' ⊆ greedy adj V T' := greedy_subset_left adj V T'
  -- `x` in `T'` outside the completion of `T`, and the `u` that refused it
  obtain ⟨x, hxT', hxUj⟩ := Finset.not_subset.1 h1
  have hxT : x ∉ T := fun h => hxUj (hTUj h)
  have hxV : x ∈ V := hT' hxT'
  have hx := greedy_spec adj V T hxV hxT
  have hx' : ¬ ∀ u ∈ greedy adj V T, (u ∈ T ∨ u < x) → ¬ adj x u := fun h => hxUj (hx.2 h)
  push Not at hx'
  obtain ⟨u, huUj, hu, hxu⟩ := hx'
  have hxu_ne : x ≠ u := fun h => hxUj (by rw [h]; exact huUj)
  have huT : u ∉ T := fun h =>
    hI x (Finset.mem_union_right _ hxT') u (Finset.mem_union_left _ h) hxu_ne hxu
  have huT' : u ∉ T' := fun h =>
    hI x (Finset.mem_union_right _ hxT') u (Finset.mem_union_right _ h) hxu_ne hxu
  have hux : u < x := by
    rcases hu with hu | hu
    · exact absurd hu huT
    · exact hu
  have huV : u ∈ V := greedy_subset adj hT huUj
  -- `v`, the least number in which the two completions differ, and the `t` that refused it
  rw [lexLT_iff] at hlt
  obtain ⟨v, hvUi, hvUj, hv⟩ := hlt
  have hvT : v ∉ T := fun h => hvUj (hTUj h)
  have hvV : v ∈ V := greedy_subset adj hT' hvUi
  have hvs := greedy_spec adj V T hvV hvT
  have hv' : ¬ ∀ t ∈ greedy adj V T, (t ∈ T ∨ t < v) → ¬ adj v t := fun h => hvUj (hvs.2 h)
  push Not at hv'
  obtain ⟨t, htUj, ht, hvt⟩ := hv'
  have hvt_ne : v ≠ t := fun h => hvUj (by rw [h]; exact htUj)
  have htUi : t ∉ greedy adj V T' := fun h => hUiI v hvUi t h hvt_ne hvt
  have htT : t ∈ T := by
    rcases ht with ht | ht
    · exact ht
    · exact absurd ((hv t ht).2 htUj) htUi
  have hvt_lt : v < t := by
    by_contra hcon
    have hlt' : t < v := by omega
    exact htUi ((hv t hlt').2 htUj)
  have htT' : t ∉ T' := fun h => htUi (hT'Ui h)
  have hvT' : v ∉ T' := fun h =>
    hI v (Finset.mem_union_right _ h) t (Finset.mem_union_left _ htT) hvt_ne hvt
  have hut : u ≠ t := fun h => huT (by rw [h]; exact htT)
  have hxt : x ≠ t := fun h => hxT (by rw [h]; exact htT)
  have hxM : x ∈ symmDiff T T' := Finset.mem_symmDiff.2 (Or.inr ⟨hxT', hxT⟩)
  have htM : t ∈ symmDiff T T' := Finset.mem_symmDiff.2 (Or.inl ⟨htT, htT'⟩)
  unfold Bad2
  rcases Nat.lt_or_gt_of_ne hut with h | h
  · refine ⟨u, huV, ?_, x, hxM, t, htM, hxt, hs x u hxu, hux, h⟩
    intro hmem
    rcases Finset.mem_union.1 hmem with hmem | hmem
    · exact huT hmem
    · exact huT' hmem
  · refine ⟨v, hvV, ?_, t, htM, x, hxM, fun h' => hxt h'.symm, hvt, hvt_lt, by omega⟩
    intro hmem
    rcases Finset.mem_union.1 hmem with hmem | hmem
    · exact hvT hmem
    · exact hvT' hmem

end AuxE

theorem lexLT_irrefl (U : Finset ℕ) : ¬ lexLT U U := by
  rintro ⟨m, hm, hm', _⟩
  exact hm' hm

theorem lexLT_trans {U₁ U₂ U₃ : Finset ℕ} (h₁ : lexLT U₁ U₂) (h₂ : lexLT U₂ U₃) : lexLT U₁ U₃ := by
  rw [AuxE.lexLT_iff] at h₁ h₂ ⊢
  obtain ⟨m, hm1, hm2, hm⟩ := h₁
  obtain ⟨n, hn2, hn3, hn⟩ := h₂
  rcases Nat.lt_trichotomy m n with hlt | heq | hgt
  · refine ⟨m, hm1, ?_, ?_⟩
    · intro hm3
      exact hm2 ((hn m hlt).2 hm3)
    · intro x hx
      exact (hm x hx).trans (hn x (by omega))
  · exact absurd (by rw [heq]; exact hn2) hm2
  · refine ⟨n, (hm n hgt).2 hn2, hn3, ?_⟩
    intro x hx
    exact (hm x (by omega)).trans (hn x hx)

theorem lexLT_total {U U' : Finset ℕ} (h : U ≠ U') : lexLT U U' ∨ lexLT U' U := by
  have hex : ∃ k, ¬ (k ∈ U ↔ k ∈ U') := by
    by_contra hcon
    exact h (Finset.ext fun k => by
      by_contra hk
      exact hcon ⟨k, hk⟩)
  have hmin : ∀ x, x < Nat.find hex → (x ∈ U ↔ x ∈ U') := by
    intro x hx
    by_contra hcon
    exact Nat.find_min hex hx hcon
  have hspec : ¬ (Nat.find hex ∈ U ↔ Nat.find hex ∈ U') := Nat.find_spec hex
  by_cases hmU : Nat.find hex ∈ U
  · left
    rw [AuxE.lexLT_iff]
    refine ⟨Nat.find hex, hmU, ?_, hmin⟩
    intro hmU'
    exact hspec ⟨fun _ => hmU', fun _ => hmU⟩
  · right
    rw [AuxE.lexLT_iff]
    have hmU' : Nat.find hex ∈ U' := by
      by_contra hmU'
      exact hspec ⟨fun h' => absurd h' hmU, fun h' => absurd h' hmU'⟩
    exact ⟨Nat.find hex, hmU', hmU, fun x hx => (hmin x hx).symm⟩

/-- Lemma 2 (i): the greedy completion of `T` comes, in the lex order, before every other maximal independent
set that contains `T`. -/
theorem greedy_first (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) {V T U : Finset ℕ}
    (hTU : T ⊆ U) (hU : U ∈ mis adj V) (hne : U ≠ greedy adj V T) : lexLT (greedy adj V T) U := by
  rcases lexLT_total hne with hlt | hlt
  · exfalso
    rw [AuxE.lexLT_iff] at hlt
    obtain ⟨m, hmU, hmG, hm⟩ := hlt
    have hmV : m ∈ V := AuxE.mis_subset hU hmU
    have hmT : m ∉ T := fun h => hmG (greedy_subset_left adj V T h)
    have hspec := greedy_spec adj V T hmV hmT
    have hno : ¬ ∀ u ∈ greedy adj V T, (u ∈ T ∨ u < m) → ¬ adj m u := fun h => hmG (hspec.2 h)
    push Not at hno
    obtain ⟨u, huG, hu, hadj⟩ := hno
    have huU : u ∈ U := by
      rcases hu with hu | hu
      · exact hTU hu
      · exact (hm u hu).2 huG
    have hne' : m ≠ u := fun h => hmG (by rw [h]; exact huG)
    exact AuxE.mis_indep hU m hmU u huU hne' hadj
  · exact hlt

/-- Lemma 2 (ii), without the order: if `T ∪ T'` is independent, the greedy completions of `T` and `T'` are
different, and neither set lies in the completion of the other, then some `w` of `V` outside `T ∪ T'` is adjacent
to a larger member of the symmetric difference and smaller than a second member of it. -/
theorem two_greedy_bad (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) {V T T' : Finset ℕ}
    (hT : T ⊆ V) (hT' : T' ⊆ V) (hI : Indep adj (T ∪ T'))
    (hne : greedy adj V T ≠ greedy adj V T') (h1 : ¬ T' ⊆ greedy adj V T) (h2 : ¬ T ⊆ greedy adj V T') :
    Bad2 adj V (T ∪ T') (symmDiff T T') := by
  rcases lexLT_total hne with hlt | hlt
  · have hI' : Indep adj (T' ∪ T) := by
      rw [Finset.union_comm T' T]
      exact hI
    have h := AuxE.bad_of_lex adj hs hT' hT hI' hlt h2
    rw [Finset.union_comm T' T, symmDiff_comm T' T] at h
    exact h
  · exact AuxE.bad_of_lex adj hs hT hT' hI hlt h1

end Share
