/-
"Sharing never helps", file F: the number of values of the independent sets is at most the sum of the local
counts (the paper's Lemma 1 (a), (c), in the form used here).
Prover's auxiliary lemmas: in `namespace Share.AuxF` below.
-/
import Pnq.ShareD
import Pnq.ShareE

namespace Share

namespace AuxF

/-- A nonempty finite set has a minimal member for an irreflexive transitive relation. -/
theorem exists_min {α : Type*} (r : α → α → Prop) (hirr : ∀ a, ¬ r a a)
    (htr : ∀ a b c, r a b → r b c → r a c) (C : Finset α) (hC : C.Nonempty) :
    ∃ a ∈ C, ∀ b ∈ C, ¬ r b a := by
  classical
  induction C using Finset.induction_on with
  | empty => exact absurd hC (by simp)
  | insert x C hx ih =>
    by_cases hCe : C.Nonempty
    · obtain ⟨a, haC, hmin⟩ := ih hCe
      by_cases hxa : r x a
      · refine ⟨x, Finset.mem_insert_self _ _, ?_⟩
        intro b hb hbx
        rcases Finset.mem_insert.mp hb with hbx' | hbC
        · rw [hbx'] at hbx
          exact hirr _ hbx
        · exact hmin b hbC (htr _ _ _ hbx hxa)
      · refine ⟨a, Finset.mem_insert_of_mem haC, ?_⟩
        intro b hb hba
        rcases Finset.mem_insert.mp hb with hbx' | hbC
        · rw [hbx'] at hba
          exact hxa hba
        · exact hmin b hbC hba
    · rw [Finset.not_nonempty_iff_eq_empty] at hCe
      refine ⟨x, Finset.mem_insert_self _ _, ?_⟩
      intro b hb hbx
      rcases Finset.mem_insert.mp hb with hbx' | hbC
      · rw [hbx'] at hbx
        exact hirr _ hbx
      · rw [hCe] at hbC
        exact absurd hbC (Finset.notMem_empty _)

/-- Every value of an odd flat independent set is, for some maximal independent set `U`, a value of a subset
of `U` that is not a value of an old subset of `U`. -/
theorem svals_indep_subset (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p)
    (V : Finset ℕ) (s : ℕ → Option Bool) :
    svals s (indepSets adj V) ⊆
      (mis adj V).biUnion (fun U => svals s U.powerset \ svals s (oldSets adj V U)) := by
  intro v hv
  unfold svals at hv
  rw [Finset.mem_image] at hv
  obtain ⟨T0, hT0, hT0v⟩ := hv
  rw [Finset.mem_filter] at hT0
  -- the odd flat independent sets of value `v`
  have hCne : ((indepSets adj V).filter (fun T => OddFlat s T ∧ sval s T = v)).Nonempty :=
    ⟨T0, Finset.mem_filter.mpr ⟨hT0.1, hT0.2, hT0v⟩⟩
  obtain ⟨T, hTC, hmin⟩ := exists_min (fun T T' => lexLT (greedy adj V T) (greedy adj V T'))
    (fun a => lexLT_irrefl _) (fun a b c h1 h2 => lexLT_trans h1 h2) _ hCne
  obtain ⟨hTind, hTodd, hTv⟩ := Finset.mem_filter.mp hTC
  unfold indepSets at hTind
  rw [Finset.mem_filter, Finset.mem_powerset] at hTind
  obtain ⟨hTV, hTI⟩ := hTind
  have hU : greedy adj V T ∈ mis adj V := greedy_mem_mis adj hs hTV hTI
  have hU' := hU
  unfold mis at hU'
  rw [Finset.mem_filter, Finset.mem_powerset] at hU'
  obtain ⟨hUV, hUI, -⟩ := hU'
  rw [Finset.mem_biUnion]
  refine ⟨greedy adj V T, hU, ?_⟩
  rw [Finset.mem_sdiff]
  constructor
  · unfold svals
    rw [Finset.mem_image]
    refine ⟨T, ?_, hTv⟩
    rw [Finset.mem_filter, Finset.mem_powerset]
    exact ⟨greedy_subset_left adj V T, hTodd⟩
  · intro hold
    unfold svals at hold
    rw [Finset.mem_image] at hold
    obtain ⟨T', hT', hT'v⟩ := hold
    rw [Finset.mem_filter] at hT'
    obtain ⟨hT'old, hT'odd⟩ := hT'
    unfold oldSets at hT'old
    rw [Finset.mem_filter, Finset.mem_powerset] at hT'old
    obtain ⟨hT'U, hT'ne⟩ := hT'old
    have hT'I : Indep adj T' := fun p hp q hq hpq => hUI p (hT'U hp) q (hT'U hq) hpq
    have hT'C : T' ∈ (indepSets adj V).filter (fun T => OddFlat s T ∧ sval s T = v) := by
      rw [Finset.mem_filter]
      refine ⟨?_, hT'odd, hT'v⟩
      unfold indepSets
      rw [Finset.mem_filter, Finset.mem_powerset]
      exact ⟨hT'U.trans hUV, hT'I⟩
    exact hmin T' hT'C (greedy_first adj hs hT'U hU (fun h => hT'ne h.symm))

end AuxF

/-- At every state, the number of different values of the odd flat independent subsets of `V` is at most
`Psi`, the sum over the maximal independent sets `U` of the number of values of subsets of `U` that are not
values of old subsets of `U`. -/
theorem svals_indep_card_le_Psi (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) (V : Finset ℕ)
    (s : ℕ → Option Bool) : (svals s (indepSets adj V)).card ≤ Psi adj V s := by
  calc (svals s (indepSets adj V)).card
      ≤ ((mis adj V).biUnion (fun U => svals s U.powerset \ svals s (oldSets adj V U))).card :=
        Finset.card_le_card (AuxF.svals_indep_subset adj hs V s)
    _ ≤ ∑ U ∈ mis adj V, (svals s U.powerset \ svals s (oldSets adj V U)).card :=
        Finset.card_biUnion_le
    _ = Psi adj V s := rfl

end Share
