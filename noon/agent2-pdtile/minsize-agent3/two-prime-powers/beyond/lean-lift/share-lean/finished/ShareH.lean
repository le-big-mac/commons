/-
"Sharing never helps", file H: the sets that are not independent (the paper's Lemma 3, the part outside the
independent sets).  No property of the graph is used.
Prover's auxiliary lemmas: in `namespace Share.AuxH` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxH

/-- A subset of an independent set is independent. -/
theorem indep_mono {adj : ℕ → ℕ → Prop} {T Y : Finset ℕ} (h : T ⊆ Y) (hY : Indep adj Y) :
    Indep adj T :=
  fun p hp q hq => hY p (h hp) q (h hq)

/-- Membership in `svals`, spelled out. -/
theorem mem_svals {s : ℕ → Option Bool} {F : Finset (Finset ℕ)} {v : ℤ} :
    v ∈ svals s F ↔ ∃ T ∈ F, OddFlat s T ∧ sval s T = v := by
  unfold svals
  constructor
  · intro h
    obtain ⟨T, hT, hv⟩ := Finset.mem_image.1 h
    obtain ⟨hTF, hO⟩ := Finset.mem_filter.1 hT
    exact ⟨T, hTF, hO, hv⟩
  · rintro ⟨T, hT, hO, hv⟩
    exact Finset.mem_image.2 ⟨T, Finset.mem_filter.2 ⟨hT, hO⟩, hv⟩

/-- The values of the independent sets are values of subsets of `V`. -/
theorem svals_indep_subset (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (s : ℕ → Option Bool) : svals s (indepSets adj V) ⊆ svals s V.powerset := by
  intro v hv
  obtain ⟨T, hT, hO, hv⟩ := mem_svals.1 hv
  have hT' : T ∈ V.powerset.filter (fun T => Indep adj T) := hT
  exact mem_svals.2 ⟨T, (Finset.mem_filter.1 hT').1, hO, hv⟩

/-- A choice of one representative for every value: an odd flat subset of `V` with that value, independent
whenever the value is a value of an independent set. -/
theorem exists_rep (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool) :
    ∃ ρ : ℤ → Finset ℕ,
      (∀ v ∈ svals s V.powerset, ρ v ⊆ V ∧ OddFlat s (ρ v) ∧ sval s (ρ v) = v) ∧
      (∀ v ∈ svals s (indepSets adj V), Indep adj (ρ v)) := by
  have h : ∀ v : ℤ, ∃ T : Finset ℕ,
      (v ∈ svals s V.powerset → T ⊆ V ∧ OddFlat s T ∧ sval s T = v) ∧
      (v ∈ svals s (indepSets adj V) → Indep adj T) := by
    intro v
    by_cases hI : v ∈ svals s (indepSets adj V)
    · obtain ⟨T, hT, hO, hv⟩ := mem_svals.1 hI
      have hT' : T ∈ V.powerset.filter (fun T => Indep adj T) := hT
      obtain ⟨hTV, hTi⟩ := Finset.mem_filter.1 hT'
      exact ⟨T, fun _ => ⟨Finset.mem_powerset.1 hTV, hO, hv⟩, fun _ => hTi⟩
    · by_cases hA : v ∈ svals s V.powerset
      · obtain ⟨T, hT, hO, hv⟩ := mem_svals.1 hA
        exact ⟨T, fun _ => ⟨Finset.mem_powerset.1 hT, hO, hv⟩, fun h => absurd h hI⟩
      · exact ⟨∅, fun h => absurd h hA, fun h => absurd h hI⟩
  choose ρ hρ using h
  exact ⟨ρ, fun v hv => (hρ v).1 hv, fun v hv => (hρ v).2 hv⟩

/-- Two different odd flat subsets of `V` with equal values, one of them not independent, form an ordered bad
pair with a member that is not independent. -/
theorem pair_mem (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool)
    {T T' : Finset ℕ} (hT : T ⊆ V) (hT' : T' ⊆ V) (hne : T ≠ T') (hO : OddFlat s T)
    (hO' : OddFlat s T') (hv : sval s T = sval s T') (hn : ¬ Indep adj T ∨ ¬ Indep adj T') :
    (T, T') ∈ (badPairs adj V s).filter (fun P => ¬ (Indep adj P.1 ∧ Indep adj P.2)) := by
  rw [Finset.mem_filter]
  refine ⟨?_, ?_⟩
  · unfold badPairs
    rw [Finset.mem_filter, Finset.mem_product, Finset.mem_powerset, Finset.mem_powerset]
    refine ⟨⟨hT, hT'⟩, hne, hO, hO', hv, Or.inl ?_⟩
    intro hY
    rcases hn with hn | hn
    · exact hn (indep_mono Finset.subset_union_left hY)
    · exact hn (indep_mono Finset.subset_union_right hY)
  · rintro ⟨h1, h2⟩
    rcases hn with hn | hn
    · exact hn h1
    · exact hn h2

/-- The sets that are not independent, apart from those that are their value's representative, are at most as
many as the values that are not values of independent sets. -/
theorem card_N_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool)
    (ρ : ℤ → Finset ℕ) (hρI : ∀ v ∈ svals s (indepSets adj V), Indep adj (ρ v)) :
    (V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).card ≤
      ((V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).filter
          (fun T => ρ (sval s T) ≠ T)).card +
        (svals s V.powerset \ svals s (indepSets adj V)).card := by
  have h1 := Finset.card_filter_add_card_filter_not
    (s := V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)) (fun T => ρ (sval s T) ≠ T)
  have h2 : ((V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).filter
      (fun T => ¬ ρ (sval s T) ≠ T)).card ≤
      (svals s V.powerset \ svals s (indepSets adj V)).card := by
    apply Finset.card_le_card_of_injOn (sval s)
    · intro T hT
      have hT' := Finset.mem_filter.1 (Finset.mem_coe.1 hT)
      obtain ⟨hTV, hTn, hTO⟩ := Finset.mem_filter.1 hT'.1
      have hTρ : ρ (sval s T) = T := not_not.1 hT'.2
      refine Finset.mem_coe.2 (Finset.mem_sdiff.2 ⟨mem_svals.2 ⟨T, hTV, hTO, rfl⟩, fun hI => hTn ?_⟩)
      have hi := hρI _ hI
      rwa [hTρ] at hi
    · intro T hT T' hT' hv
      have h := (Finset.mem_filter.1 (Finset.mem_coe.1 hT)).2
      have h' := (Finset.mem_filter.1 (Finset.mem_coe.1 hT')).2
      calc T = ρ (sval s T) := (not_not.1 h).symm
        _ = ρ (sval s T') := by rw [hv]
        _ = T' := not_not.1 h'
  omega

/-- Every set that is not independent and is not its value's representative gives two ordered bad pairs. -/
theorem two_D_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool)
    (ρ : ℤ → Finset ℕ)
    (hρA : ∀ v ∈ svals s V.powerset, ρ v ⊆ V ∧ OddFlat s (ρ v) ∧ sval s (ρ v) = v) :
    2 * ((V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).filter
        (fun T => ρ (sval s T) ≠ T)).card ≤
      ((badPairs adj V s).filter (fun P => ¬ (Indep adj P.1 ∧ Indep adj P.2))).card := by
  have key : ∀ T ∈ (V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).filter
      (fun T => ρ (sval s T) ≠ T),
      T ⊆ V ∧ ¬ Indep adj T ∧ OddFlat s T ∧ ρ (sval s T) ≠ T ∧ ρ (sval s T) ⊆ V ∧
        OddFlat s (ρ (sval s T)) ∧ sval s (ρ (sval s T)) = sval s T := by
    intro T hT
    obtain ⟨hT1, hTρ⟩ := Finset.mem_filter.1 hT
    obtain ⟨hTV, hTn, hTO⟩ := Finset.mem_filter.1 hT1
    obtain ⟨h1, h2, h3⟩ := hρA _ (mem_svals.2 ⟨T, hTV, hTO, rfl⟩)
    exact ⟨Finset.mem_powerset.1 hTV, hTn, hTO, hTρ, h1, h2, h3⟩
  generalize (V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).filter
      (fun T => ρ (sval s T) ≠ T) = D at key ⊢
  have hsub : D.image (fun T => (T, ρ (sval s T))) ∪ D.image (fun T => (ρ (sval s T), T)) ⊆
      (badPairs adj V s).filter (fun P => ¬ (Indep adj P.1 ∧ Indep adj P.2)) := by
    intro P hP
    rcases Finset.mem_union.1 hP with hP | hP
    · obtain ⟨T, hT, rfl⟩ := Finset.mem_image.1 hP
      obtain ⟨hTV, hTn, hTO, hTρ, h1, h2, h3⟩ := key T hT
      exact pair_mem adj V s hTV h1 (Ne.symm hTρ) hTO h2 h3.symm (Or.inl hTn)
    · obtain ⟨T, hT, rfl⟩ := Finset.mem_image.1 hP
      obtain ⟨hTV, hTn, hTO, hTρ, h1, h2, h3⟩ := key T hT
      exact pair_mem adj V s h1 hTV hTρ h2 hTO h3 (Or.inr hTn)
  have hdisj : Disjoint (D.image (fun T => (T, ρ (sval s T))))
      (D.image (fun T => (ρ (sval s T), T))) := by
    rw [Finset.disjoint_left]
    intro P hP hP'
    obtain ⟨T, hT, rfl⟩ := Finset.mem_image.1 hP
    obtain ⟨T', -, hEq⟩ := Finset.mem_image.1 hP'
    have e1 : ρ (sval s T') = T := congrArg Prod.fst hEq
    have e2 : T' = ρ (sval s T) := congrArg Prod.snd hEq
    obtain ⟨-, -, -, hTρ, -, -, h3⟩ := key T hT
    have e3 : sval s T' = sval s T := by rw [e2]; exact h3
    apply hTρ
    rw [← e3]
    exact e1
  have hc1 : (D.image (fun T => (T, ρ (sval s T)))).card = D.card :=
    Finset.card_image_of_injective _ (fun T T' h => congrArg Prod.fst h)
  have hc2 : (D.image (fun T => (ρ (sval s T), T))).card = D.card :=
    Finset.card_image_of_injective _ (fun T T' h => congrArg Prod.snd h)
  have hle := Finset.card_le_card hsub
  rw [Finset.card_union_of_disjoint hdisj, hc1, hc2] at hle
  omega

end AuxH

/-- At every state: twice (the number of values of the independent sets plus the number of odd flat sets that
are not independent) is at most twice the number of values of all sets plus the number of ordered bad coinciding
pairs with a member that is not independent. -/
theorem nonindep_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool) :
    2 * (svals s (indepSets adj V)).card +
        2 * (V.powerset.filter (fun T => ¬ Indep adj T ∧ OddFlat s T)).card ≤
      2 * (svals s V.powerset).card +
        ((badPairs adj V s).filter (fun P => ¬ (Indep adj P.1 ∧ Indep adj P.2))).card := by
  obtain ⟨ρ, hρA, hρI⟩ := AuxH.exists_rep adj V s
  have h1 := AuxH.card_N_le adj V s ρ hρI
  have h2 := AuxH.two_D_le adj V s ρ hρA
  have h3 := Finset.card_sdiff_add_card_eq_card (AuxH.svals_indep_subset adj V s)
  omega

end Share
