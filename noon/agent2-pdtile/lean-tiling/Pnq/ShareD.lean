/-
"Sharing never helps", file D: the greedy completion (the paper's 2.2, first paragraph).
Prover's auxiliary lemmas: in `namespace Share.AuxD` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxD

/-- One step of the greedy completion: put `w` into `S` unless `w` is adjacent to a member of `S`. -/
def step (adj : ℕ → ℕ → Prop) [DecidableRel adj] (S : Finset ℕ) (w : ℕ) : Finset ℕ :=
  if ∃ u ∈ S, adj w u then S else insert w S

/-- The greedy steps along a list, from the start set `S`. -/
def fold (adj : ℕ → ℕ → Prop) [DecidableRel adj] (l : List ℕ) (S : Finset ℕ) : Finset ℕ :=
  l.foldl (step adj) S

theorem greedy_eq (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V T : Finset ℕ) :
    greedy adj V T = fold adj (V.sort (· ≤ ·)) T := rfl

theorem fold_cons (adj : ℕ → ℕ → Prop) [DecidableRel adj] (a : ℕ) (l : List ℕ) (S : Finset ℕ) :
    fold adj (a :: l) S = fold adj l (step adj S a) := rfl

theorem step_pos (adj : ℕ → ℕ → Prop) [DecidableRel adj] (S : Finset ℕ) (w : ℕ)
    (h : ∃ u ∈ S, adj w u) : step adj S w = S := by
  unfold step; exact ite_eq_left h

theorem step_neg (adj : ℕ → ℕ → Prop) [DecidableRel adj] (S : Finset ℕ) (w : ℕ)
    (h : ¬ ∃ u ∈ S, adj w u) : step adj S w = insert w S := by
  unfold step; exact ite_eq_right h

theorem subset_step (adj : ℕ → ℕ → Prop) [DecidableRel adj] (S : Finset ℕ) (w : ℕ) :
    S ⊆ step adj S w := by
  by_cases h : ∃ u ∈ S, adj w u
  · rw [step_pos adj S w h]
  · rw [step_neg adj S w h]; exact Finset.subset_insert _ _

theorem step_subset (adj : ℕ → ℕ → Prop) [DecidableRel adj] (S : Finset ℕ) (w : ℕ) :
    step adj S w ⊆ insert w S := by
  by_cases h : ∃ u ∈ S, adj w u
  · rw [step_pos adj S w h]; exact Finset.subset_insert _ _
  · rw [step_neg adj S w h]

/-- (a) The start set lies in the result. -/
theorem subset_fold (adj : ℕ → ℕ → Prop) [DecidableRel adj] (l : List ℕ) :
    ∀ S : Finset ℕ, S ⊆ fold adj l S := by
  induction l with
  | nil => intro S; exact Finset.Subset.refl _
  | cons a l ih => intro S; exact (subset_step adj S a).trans (ih _)

/-- (b) A member of the result is in the start set or in the list. -/
theorem mem_fold (adj : ℕ → ℕ → Prop) [DecidableRel adj] (l : List ℕ) :
    ∀ (S : Finset ℕ) (x : ℕ), x ∈ fold adj l S → x ∈ S ∨ x ∈ l := by
  induction l with
  | nil => intro S x hx; exact Or.inl hx
  | cons a l ih =>
    intro S x hx
    rw [fold_cons] at hx
    rcases ih _ x hx with h | h
    · rcases Finset.mem_insert.mp (step_subset adj S a h) with h1 | h1
      · right; rw [h1]; exact List.mem_cons_self
      · left; exact h1
    · right; exact List.mem_cons_of_mem _ h

/-- (c) The rule without the recursion, for a strictly increasing list. -/
theorem fold_spec (adj : ℕ → ℕ → Prop) [DecidableRel adj] (l : List ℕ) :
    l.Pairwise (· < ·) → ∀ (S : Finset ℕ) (w : ℕ), w ∈ l → w ∉ S →
      (w ∈ fold adj l S ↔ ∀ u ∈ fold adj l S, (u ∈ S ∨ u < w) → ¬ adj w u) := by
  induction l with
  | nil => intro _ S w hw; exact absurd hw List.not_mem_nil
  | cons a l ih =>
    intro hl S w hw hwS
    rw [List.pairwise_cons] at hl
    obtain ⟨ha, hl⟩ := hl
    rw [fold_cons]
    rcases List.mem_cons.mp hw with hwa | hw'
    · -- `w` is the head of the list
      subst hwa
      by_cases h : ∃ u ∈ S, adj w u
      · rw [step_pos adj S w h]
        obtain ⟨u, hu, hadj⟩ := h
        constructor
        · intro hmem
          rcases mem_fold adj l S w hmem with h1 | h1
          · exact absurd h1 hwS
          · exact absurd (ha w h1) (lt_irrefl _)
        · intro hall
          exact absurd hadj (hall u (subset_fold adj l S hu) (Or.inl hu))
      · rw [step_neg adj S w h]
        constructor
        · intro _ u hu hcond hadj
          rcases mem_fold adj l _ u hu with h1 | h1
          · rcases Finset.mem_insert.mp h1 with h2 | h2
            · subst h2
              rcases hcond with h3 | h3
              · exact hwS h3
              · exact lt_irrefl _ h3
            · exact h ⟨u, h2, hadj⟩
          · rcases hcond with h3 | h3
            · exact h ⟨u, h3, hadj⟩
            · exact lt_asymm h3 (ha u h1)
        · intro _
          exact subset_fold adj l _ (Finset.mem_insert_self _ _)
    · -- `w` comes later in the list
      have haw : a < w := ha w hw'
      have hwS' : w ∉ step adj S a := by
        intro h
        rcases Finset.mem_insert.mp (step_subset adj S a h) with h1 | h1
        · exact absurd h1 (ne_of_gt haw)
        · exact hwS h1
      rw [ih hl (step adj S a) w hw' hwS']
      constructor
      · intro hall u hu hcond
        apply hall u hu
        rcases hcond with h1 | h1
        · exact Or.inl (subset_step adj S a h1)
        · exact Or.inr h1
      · intro hall u hu hcond
        apply hall u hu
        rcases hcond with h1 | h1
        · rcases Finset.mem_insert.mp (step_subset adj S a h1) with h2 | h2
          · right; rw [h2]; exact haw
          · exact Or.inl h2
        · exact Or.inr h1

/-- The sorted list of a finite set of numbers is strictly increasing. -/
theorem sort_pairwise_lt (V : Finset ℕ) : (V.sort (· ≤ ·)).Pairwise (· < ·) := by
  have h1 : (V.sort (· ≤ ·)).Pairwise (· ≤ ·) := Finset.pairwise_sort V (· ≤ ·)
  have h2 : (V.sort (· ≤ ·)).Pairwise (· ≠ ·) := Finset.sort_nodup V (· ≤ ·)
  exact (h1.and h2).imp (fun h => lt_of_le_of_ne h.1 h.2)

theorem mem_sort_iff (V : Finset ℕ) (x : ℕ) : x ∈ V.sort (· ≤ ·) ↔ x ∈ V := by
  rw [Finset.mem_sort]

end AuxD

/-- The greedy completion contains the set it starts from. -/
theorem greedy_subset_left (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V T : Finset ℕ) :
    T ⊆ greedy adj V T := by
  rw [AuxD.greedy_eq]
  exact AuxD.subset_fold adj _ T

/-- The greedy completion of a subset of `V` is a subset of `V`. -/
theorem greedy_subset (adj : ℕ → ℕ → Prop) [DecidableRel adj] {V T : Finset ℕ} (hT : T ⊆ V) :
    greedy adj V T ⊆ V := by
  rw [AuxD.greedy_eq]
  intro x hx
  rcases AuxD.mem_fold adj _ T x hx with h | h
  · exact hT h
  · exact (AuxD.mem_sort_iff V x).mp h

/-- The rule of the greedy completion, without the recursion: a member `w` of `V` outside `T` is in the completion
exactly when it is adjacent to no member of the completion that lies in `T` or is smaller than `w`. -/
theorem greedy_spec (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V T : Finset ℕ) {w : ℕ} (hw : w ∈ V)
    (hwT : w ∉ T) :
    w ∈ greedy adj V T ↔ ∀ u ∈ greedy adj V T, (u ∈ T ∨ u < w) → ¬ adj w u := by
  rw [AuxD.greedy_eq]
  exact AuxD.fold_spec adj _ (AuxD.sort_pairwise_lt V) T w ((AuxD.mem_sort_iff V w).mpr hw) hwT

/-- The greedy completion of an independent subset of `V` is a maximal independent subset of `V`. -/
theorem greedy_mem_mis (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) {V T : Finset ℕ}
    (hTV : T ⊆ V) (hT : Indep adj T) : greedy adj V T ∈ mis adj V := by
  have hsub : greedy adj V T ⊆ V := greedy_subset adj hTV
  have hleft : T ⊆ greedy adj V T := greedy_subset_left adj V T
  rw [mis, Finset.mem_filter, Finset.mem_powerset]
  refine ⟨hsub, ?_, ?_⟩
  · intro p hp q hq hpq hadj
    by_cases hpT : p ∈ T
    · by_cases hqT : q ∈ T
      · exact hT p hpT q hqT hpq hadj
      · exact (greedy_spec adj V T (hsub hq) hqT).mp hq p hp (Or.inl hpT) (hs p q hadj)
    · have hp' := (greedy_spec adj V T (hsub hp) hpT).mp hp
      by_cases hqT : q ∈ T
      · exact hp' q hq (Or.inl hqT) hadj
      · rcases lt_or_gt_of_ne hpq with hlt | hgt
        · exact (greedy_spec adj V T (hsub hq) hqT).mp hq p hp (Or.inr hlt) (hs p q hadj)
        · exact hp' q hq (Or.inr hgt) hadj
  · intro w hw hwg
    have hwT : w ∉ T := fun h => hwg (hleft h)
    by_contra hno
    apply hwg
    rw [greedy_spec adj V T hw hwT]
    intro u hu _ hadj
    exact hno ⟨u, hu, hadj⟩

/-- A maximal independent set is its own greedy completion. -/
theorem greedy_eq_self_of_mis (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) {V U : Finset ℕ}
    (hU : U ∈ mis adj V) : greedy adj V U = U := by
  rw [mis, Finset.mem_filter, Finset.mem_powerset] at hU
  obtain ⟨hUV, _, hmax⟩ := hU
  apply Finset.Subset.antisymm
  · intro w hw
    by_contra hwU
    have hwV : w ∈ V := greedy_subset adj hUV hw
    obtain ⟨u, hu, hadj⟩ := hmax w hwV hwU
    exact (greedy_spec adj V U hwV hwU).mp hw u (greedy_subset_left adj V U hu) (Or.inl hu) hadj
  · exact greedy_subset_left adj V U

end Share
