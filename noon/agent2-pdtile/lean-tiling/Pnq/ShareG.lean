/-
"Sharing never helps", file G: what `Psi` counts too much is paid by bad coinciding pairs of independent sets
(the paper's Lemma 3, the part inside the independent sets).
Prover's auxiliary lemmas: in `namespace Share.AuxG` below.
-/
import Pnq.ShareD
import Pnq.ShareE

namespace Share

namespace AuxG

/-- A subset of an independent set is independent. -/
theorem indep_mono {adj : ℕ → ℕ → Prop} {U T : Finset ℕ} (hU : Indep adj U) (hTU : T ⊆ U) :
    Indep adj T :=
  fun p hp q hq hpq => hU p (hTU hp) q (hTU hq) hpq

/-- A maximal independent subset of `V` is a subset of `V`. -/
theorem mis_subset {adj : ℕ → ℕ → Prop} [DecidableRel adj] {V U : Finset ℕ} (hU : U ∈ mis adj V) :
    U ⊆ V :=
  Finset.mem_powerset.mp (Finset.mem_filter.mp hU).1

/-- A maximal independent subset of `V` is independent. -/
theorem mis_indep {adj : ℕ → ℕ → Prop} [DecidableRel adj] {V U : Finset ℕ} (hU : U ∈ mis adj V) :
    Indep adj U :=
  (Finset.mem_filter.mp hU).2.1

/-- The value of an odd flat old subset of `U` is among the values of the old subsets of `U`. -/
theorem sval_mem_svals_old (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool)
    {U T : Finset ℕ} (hTU : T ⊆ U) (hg : greedy adj V T ≠ U) (hT : OddFlat s T) :
    sval s T ∈ svals s (oldSets adj V U) :=
  Finset.mem_image_of_mem _
    (Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hTU, hg⟩, hT⟩)

/-- An odd flat subset of `U` whose value is not a value of an old subset of `U` has greedy completion `U`. -/
theorem greedy_eq_of_new (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool)
    {U T : Finset ℕ} (hTU : T ⊆ U) (hT : OddFlat s T) (h1 : sval s T ∉ svals s (oldSets adj V U)) :
    greedy adj V T = U := by
  by_contra hg
  exact h1 (sval_mem_svals_old adj V s hTU hg hT)

/-- A new value at `U` is the value of an odd flat subset of `U`. -/
theorem exists_of_mem_new (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool)
    {U : Finset ℕ} {v : ℤ} (hv : v ∈ svals s U.powerset \ svals s (oldSets adj V U)) :
    ∃ T, T ⊆ U ∧ OddFlat s T ∧ sval s T = v ∧ sval s T ∉ svals s (oldSets adj V U) := by
  obtain ⟨hv1, hv2⟩ := Finset.mem_sdiff.mp hv
  obtain ⟨T, hT, rfl⟩ := Finset.mem_image.mp hv1
  obtain ⟨hTU, hTo⟩ := Finset.mem_filter.mp hT
  exact ⟨T, Finset.mem_powerset.mp hTU, hTo, rfl, hv2⟩

/-- A new value at a maximal independent set is a value of an independent subset of `V`. -/
theorem new_subset_indep (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool)
    {U : Finset ℕ} (hU : U ∈ mis adj V) :
    svals s U.powerset \ svals s (oldSets adj V U) ⊆ svals s (indepSets adj V) := by
  intro v hv
  obtain ⟨T, hTU, hT, rfl, -⟩ := exists_of_mem_new adj V s hv
  exact Finset.mem_image_of_mem _ (Finset.mem_filter.mpr
    ⟨Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr (hTU.trans (mis_subset hU)),
      indep_mono (mis_indep hU) hTU⟩, hT⟩)

/-- `Psi` counted by values: the sum, over the values `v` of the independent sets, of the number of maximal
independent sets in which `v` is new. -/
theorem Psi_eq (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool) :
    Psi adj V s = ∑ v ∈ svals s (indepSets adj V),
      ((mis adj V).filter (fun U => v ∈ svals s U.powerset \ svals s (oldSets adj V U))).card := by
  have h := Finset.sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow
    (fun (U : Finset ℕ) (v : ℤ) => v ∈ svals s U.powerset \ svals s (oldSets adj V U))
    (s := mis adj V) (t := svals s (indepSets adj V))
  unfold Finset.bipartiteAbove Finset.bipartiteBelow at h
  rw [← h]
  unfold Psi mu
  refine Finset.sum_congr rfl fun U hU => ?_
  congr 1
  ext v
  rw [Finset.mem_filter]
  exact ⟨fun hv => ⟨new_subset_indep adj V s hU hv, hv⟩, fun hv => hv.2⟩

/-- The arithmetic: `2m ≤ 2 + m(m-1)`. -/
theorem two_mul_le (m : ℕ) : 2 * m ≤ 2 + (m * m - m) := by
  rcases m with _ | _ | k
  · simp
  · simp
  · have h : (k + 1 + 1) * (k + 1 + 1) - (k + 1 + 1) = (k + 2) * (k + 1) := by
      apply Nat.sub_eq_of_eq_add
      ring
    rw [h]
    nlinarith

end AuxG

/-- Two odd flat sets with the same value that are new in two different maximal independent sets (the value is
not a value of an old subset there) form a bad pair, and both are independent. -/
theorem inside_pair_bad (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p)
    (V : Finset ℕ) (s : ℕ → Option Bool) {U U' T T' : Finset ℕ} (hU : U ∈ mis adj V) (hU' : U' ∈ mis adj V)
    (hne : U ≠ U') (hTU : T ⊆ U) (hT : OddFlat s T) (hTU' : T' ⊆ U') (hT' : OddFlat s T')
    (hv : sval s T = sval s T') (h1 : sval s T ∉ svals s (oldSets adj V U))
    (h2 : sval s T' ∉ svals s (oldSets adj V U')) :
    (T, T') ∈ (badPairs adj V s).filter (fun P => Indep adj P.1 ∧ Indep adj P.2) := by
  have hTV : T ⊆ V := hTU.trans (AuxG.mis_subset hU)
  have hTV' : T' ⊆ V := hTU'.trans (AuxG.mis_subset hU')
  have hIT : Indep adj T := AuxG.indep_mono (AuxG.mis_indep hU) hTU
  have hIT' : Indep adj T' := AuxG.indep_mono (AuxG.mis_indep hU') hTU'
  have hg : greedy adj V T = U := AuxG.greedy_eq_of_new adj V s hTU hT h1
  have hg' : greedy adj V T' = U' := AuxG.greedy_eq_of_new adj V s hTU' hT' h2
  have hn' : ¬ T' ⊆ U := by
    intro h
    apply h1
    rw [hv]
    exact AuxG.sval_mem_svals_old adj V s h (by rw [hg']; exact fun e => hne e.symm) hT'
  have hn : ¬ T ⊆ U' := by
    intro h
    apply h2
    rw [← hv]
    exact AuxG.sval_mem_svals_old adj V s h (by rw [hg]; exact hne) hT
  have hTT : T ≠ T' := by
    intro e
    apply hn
    rw [e]
    exact hTU'
  have hbad : Bad adj V (T ∪ T') (symmDiff T T') := by
    by_cases hI : Indep adj (T ∪ T')
    · right
      exact two_greedy_bad adj hs hTV hTV' hI (by rw [hg, hg']; exact hne) (by rw [hg]; exact hn')
        (by rw [hg']; exact hn)
    · left
      exact hI
  unfold badPairs
  exact Finset.mem_filter.mpr ⟨Finset.mem_filter.mpr
    ⟨Finset.mem_product.mpr ⟨Finset.mem_powerset.mpr hTV, Finset.mem_powerset.mpr hTV'⟩,
      hTT, hT, hT', hv, hbad⟩, hIT, hIT'⟩

/-- At every state: twice `Psi` is at most twice the number of values of the independent sets plus the number
of ordered bad coinciding pairs both of whose members are independent. -/
theorem two_Psi_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (hs : ∀ p q, adj p q → adj q p) (V : Finset ℕ)
    (s : ℕ → Option Bool) :
    2 * Psi adj V s ≤ 2 * (svals s (indepSets adj V)).card +
      ((badPairs adj V s).filter (fun P => Indep adj P.1 ∧ Indep adj P.2)).card := by
  -- the ordered pairs of different maximal independent sets with a common new value are images of bad pairs
  have hpairs : ∑ v ∈ svals s (indepSets adj V),
      (((mis adj V).filter
        (fun U => v ∈ svals s U.powerset \ svals s (oldSets adj V U))).offDiag).card ≤
      ((badPairs adj V s).filter (fun P => Indep adj P.1 ∧ Indep adj P.2)).card := by
    rw [← Finset.card_sigma]
    refine Finset.card_le_card_of_surjOn
      (fun P : Finset ℕ × Finset ℕ =>
        (⟨sval s P.1, (greedy adj V P.1, greedy adj V P.2)⟩ : (_ : ℤ) × (Finset ℕ × Finset ℕ))) ?_
    rintro ⟨v, U, U'⟩ hx
    obtain ⟨-, hx2⟩ := Finset.mem_sigma.mp (Finset.mem_coe.mp hx)
    obtain ⟨hxU, hxU', hne⟩ := Finset.mem_offDiag.mp hx2
    obtain ⟨hU, hvU⟩ := Finset.mem_filter.mp hxU
    obtain ⟨hU', hvU'⟩ := Finset.mem_filter.mp hxU'
    obtain ⟨T, hTU, hT, rfl, h1⟩ := AuxG.exists_of_mem_new adj V s hvU
    obtain ⟨T', hTU', hT', hv', h2⟩ := AuxG.exists_of_mem_new adj V s hvU'
    refine ⟨(T, T'), Finset.mem_coe.mpr
      (inside_pair_bad adj hs V s hU hU' hne hTU hT hTU' hT' hv'.symm h1 h2), ?_⟩
    have hg : greedy adj V T = U := AuxG.greedy_eq_of_new adj V s hTU hT h1
    have hg' : greedy adj V T' = U' := AuxG.greedy_eq_of_new adj V s hTU' hT' h2
    change (⟨sval s T, (greedy adj V T, greedy adj V T')⟩ : (_ : ℤ) × (Finset ℕ × Finset ℕ)) =
      ⟨sval s T, (U, U')⟩
    rw [hg, hg']
  calc 2 * Psi adj V s
      = ∑ v ∈ svals s (indepSets adj V), 2 * ((mis adj V).filter
          (fun U => v ∈ svals s U.powerset \ svals s (oldSets adj V U))).card := by
        rw [AuxG.Psi_eq, Finset.mul_sum]
    _ ≤ ∑ v ∈ svals s (indepSets adj V), (2 + (((mis adj V).filter
          (fun U => v ∈ svals s U.powerset \ svals s (oldSets adj V U))).offDiag).card) := by
        refine Finset.sum_le_sum fun v _ => ?_
        rw [Finset.offDiag_card]
        exact AuxG.two_mul_le _
    _ = 2 * (svals s (indepSets adj V)).card + ∑ v ∈ svals s (indepSets adj V),
          (((mis adj V).filter
            (fun U => v ∈ svals s U.powerset \ svals s (oldSets adj V U))).offDiag).card := by
        rw [Finset.sum_add_distrib, Finset.sum_const, smul_eq_mul, mul_comm]
    _ ≤ _ := Nat.add_le_add_left hpairs _

end Share
