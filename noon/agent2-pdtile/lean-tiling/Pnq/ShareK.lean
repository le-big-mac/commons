/-
"Sharing never helps", file K: from pairs of sets to (union, symmetric difference) (the paper's Lemma 4, the
count of the splits).  No property of the numbers is used.
Prover's auxiliary lemmas: in `namespace Share.AuxK` below.
-/
import Pnq.ShareL

namespace Share

namespace AuxK

/-- The weight of a set is not negative (proved here from the definitions, so that this file does not rest on
file L). -/
theorem wtS_nonneg (S : Finset ℕ) : 0 ≤ wtS S := by
  unfold wtS
  apply Finset.prod_nonneg
  intro p _
  unfold wt
  positivity

/-- Two sets that agree away from `x` and whose sizes have the same parity are equal. -/
theorem eq_of_erase_eq {A B : Finset ℕ} {x : ℕ} (h : A.erase x = B.erase x)
    (hp : A.card % 2 = B.card % 2) : A = B := by
  by_cases hA : x ∈ A <;> by_cases hB : x ∈ B
  · calc A = insert x (A.erase x) := (Finset.insert_erase hA).symm
      _ = insert x (B.erase x) := by rw [h]
      _ = B := Finset.insert_erase hB
  · exfalso
    have h1 := Finset.card_erase_add_one hA
    have h2 : (B.erase x).card = B.card := by rw [Finset.erase_eq_of_notMem hB]
    rw [h] at h1
    omega
  · exfalso
    have h1 := Finset.card_erase_add_one hB
    have h2 : (A.erase x).card = A.card := by rw [Finset.erase_eq_of_notMem hA]
    rw [h] at h2
    omega
  · calc A = A.erase x := (Finset.erase_eq_of_notMem hA).symm
      _ = B.erase x := h
      _ = B := Finset.erase_eq_of_notMem hB

/-- A pair with union `Y` and symmetric difference `M`: the first set is given by `T \ T'`. -/
theorem fst_eq {T T' Y M : Finset ℕ} (hY : T ∪ T' = Y) (hM : symmDiff T T' = M) :
    T = (T \ T') ∪ (Y \ M) := by
  subst hY hM
  ext a
  simp only [Finset.mem_union, Finset.mem_sdiff, Finset.mem_symmDiff]
  tauto

/-- A pair with union `Y` and symmetric difference `M`: the second set is given by `T \ T'`. -/
theorem snd_eq {T T' Y M : Finset ℕ} (hY : T ∪ T' = Y) (hM : symmDiff T T' = M) :
    T' = (M \ (T \ T')) ∪ (Y \ M) := by
  subst hY hM
  ext a
  simp only [Finset.mem_union, Finset.mem_sdiff, Finset.mem_symmDiff]
  tauto

/-- The size of the first set of a pair with union `Y` and symmetric difference `M`. -/
theorem card_fst {T T' Y M : Finset ℕ} (hY : T ∪ T' = Y) (hM : symmDiff T T' = M) :
    T.card = (T \ T').card + (Y \ M).card := by
  have hd : Disjoint (T \ T') (Y \ M) := by
    subst hY hM
    rw [Finset.disjoint_left]
    intro a
    simp only [Finset.mem_union, Finset.mem_sdiff, Finset.mem_symmDiff]
    tauto
  calc T.card = ((T \ T') ∪ (Y \ M)).card := congrArg Finset.card (fst_eq hY hM)
    _ = (T \ T').card + (Y \ M).card := Finset.card_union_of_disjoint hd

/-- The count of the splits: a set of ordered pairs with odd first member, all with the union `Y` and the
symmetric difference `M`, `M` nonempty, has at most `2 ^ (#M - 1)` members. -/
theorem fibre_card_le {Y M : Finset ℕ} (hne : M.Nonempty) (F : Finset (Finset ℕ × Finset ℕ))
    (hF : ∀ P ∈ F, Odd P.1.card ∧ P.1 ∪ P.2 = Y ∧ symmDiff P.1 P.2 = M) :
    F.card ≤ 2 ^ (M.card - 1) := by
  obtain ⟨x, hx⟩ := hne
  have h : F.card ≤ ((M.erase x).powerset).card := by
    apply Finset.card_le_card_of_injOn (fun P : Finset ℕ × Finset ℕ => (P.1 \ P.2).erase x)
    · intro P hP
      obtain ⟨-, -, hM⟩ := hF P hP
      apply Finset.mem_coe.mpr
      apply Finset.mem_powerset.mpr
      apply Finset.erase_subset_erase
      rw [← hM]
      intro a ha
      rw [Finset.mem_symmDiff]
      rw [Finset.mem_sdiff] at ha
      exact Or.inl ha
    · intro P hP P' hP' he
      obtain ⟨ho, hY, hM⟩ := hF P hP
      obtain ⟨ho', hY', hM'⟩ := hF P' hP'
      have hc := card_fst hY hM
      have hc' := card_fst hY' hM'
      have hD : P.1 \ P.2 = P'.1 \ P'.2 := by
        apply eq_of_erase_eq he
        obtain ⟨k, hk⟩ := ho
        obtain ⟨k', hk'⟩ := ho'
        omega
      have h1 : P.1 = P'.1 := by
        calc P.1 = (P.1 \ P.2) ∪ (Y \ M) := fst_eq hY hM
          _ = (P'.1 \ P'.2) ∪ (Y \ M) := by rw [hD]
          _ = P'.1 := (fst_eq hY' hM').symm
      have h2 : P.2 = P'.2 := by
        calc P.2 = (M \ (P.1 \ P.2)) ∪ (Y \ M) := snd_eq hY hM
          _ = (M \ (P'.1 \ P'.2)) ∪ (Y \ M) := by rw [hD]
          _ = P'.2 := (snd_eq hY' hM').symm
      exact Prod.ext h1 h2
  rwa [Finset.card_powerset, Finset.card_erase_of_mem hx] at h

/-- The map from a pair of sets to (union, symmetric difference). -/
def um (P : Finset ℕ × Finset ℕ) : (_ : Finset ℕ) × Finset ℕ := ⟨P.1 ∪ P.2, symmDiff P.1 P.2⟩

theorem um_eq_iff (P : Finset ℕ × Finset ℕ) (Y M : Finset ℕ) :
    um P = ⟨Y, M⟩ ↔ P.1 ∪ P.2 = Y ∧ symmDiff P.1 P.2 = M := by
  unfold um
  constructor
  · intro h
    injection h with h1 h2
    exact ⟨h1, h2⟩
  · rintro ⟨h1, h2⟩
    rw [h1, h2]

end AuxK

/-- The sum over the ordered pairs of different odd sets is at most half the sum over (union, difference):
a pair `M ⊆ Y` with `M` nonempty is the (union, symmetric difference) of at most `2 ^ (#M - 1)` ordered pairs
of odd sets. -/
theorem Xpairs_le (Q : Finset ℕ → Finset ℕ → Prop) [∀ Y M, Decidable (Q Y M)] (V : Finset ℕ) :
    Xpairs Q V ≤ XYM Q V / 2 := by
  have hXYM : XYM Q V =
      ∑ x ∈ V.powerset.sigma (fun Y => Y.powerset.filter (fun M => M.Nonempty ∧ Q Y M)),
        wtS x.1 * (rel x.2 : ℚ) := by
    unfold XYM
    rw [Finset.sum_sigma']
  have hmaps : ∀ P ∈ (V.powerset ×ˢ V.powerset).filter (fun P : Finset ℕ × Finset ℕ =>
        P.1 ≠ P.2 ∧ Odd P.1.card ∧ Odd P.2.card ∧ Q (P.1 ∪ P.2) (symmDiff P.1 P.2)),
      AuxK.um P ∈ V.powerset.sigma (fun Y => Y.powerset.filter (fun M => M.Nonempty ∧ Q Y M)) := by
    intro P hP
    rw [Finset.mem_filter, Finset.mem_product, Finset.mem_powerset, Finset.mem_powerset] at hP
    obtain ⟨⟨h1, h2⟩, hne, -, -, hQ⟩ := hP
    unfold AuxK.um
    rw [Finset.mem_sigma, Finset.mem_powerset, Finset.mem_filter, Finset.mem_powerset]
    refine ⟨Finset.union_subset h1 h2, ?_, ?_, hQ⟩
    · intro a ha
      rw [Finset.mem_symmDiff] at ha
      rw [Finset.mem_union]
      tauto
    · apply Finset.nonempty_of_ne_empty
      intro h0
      exact hne (symmDiff_eq_bot.mp h0)
  have hX : Xpairs Q V =
      ∑ x ∈ V.powerset.sigma (fun Y => Y.powerset.filter (fun M => M.Nonempty ∧ Q Y M)),
        ∑ P ∈ ((V.powerset ×ˢ V.powerset).filter (fun P : Finset ℕ × Finset ℕ =>
          P.1 ≠ P.2 ∧ Odd P.1.card ∧ Odd P.2.card ∧ Q (P.1 ∪ P.2) (symmDiff P.1 P.2))).filter
            (fun P => AuxK.um P = x),
          wtS (P.1 ∪ P.2) * (rel (symmDiff P.1 P.2) : ℚ) / 2 ^ (symmDiff P.1 P.2).card := by
    rw [Finset.sum_fiberwise_of_maps_to hmaps]
    rfl
  rw [hX, hXYM, Finset.sum_div]
  apply Finset.sum_le_sum
  rintro ⟨Y, M⟩ hx
  rw [Finset.mem_sigma, Finset.mem_filter] at hx
  have hne : M.Nonempty := hx.2.2.1
  have hcard : (((V.powerset ×ˢ V.powerset).filter (fun P : Finset ℕ × Finset ℕ =>
          P.1 ≠ P.2 ∧ Odd P.1.card ∧ Odd P.2.card ∧ Q (P.1 ∪ P.2) (symmDiff P.1 P.2))).filter
            (fun P => AuxK.um P = ⟨Y, M⟩)).card ≤ 2 ^ (M.card - 1) := by
    apply AuxK.fibre_card_le (Y := Y) hne
    intro P hP
    rw [Finset.mem_filter, Finset.mem_filter] at hP
    obtain ⟨⟨-, -, ho, -, -⟩, he⟩ := hP
    rw [AuxK.um_eq_iff] at he
    exact ⟨ho, he.1, he.2⟩
  have hc0 : 0 ≤ wtS Y * (rel M : ℚ) / 2 ^ M.card :=
    div_nonneg (mul_nonneg (AuxK.wtS_nonneg Y) (Nat.cast_nonneg _)) (by positivity)
  calc ∑ P ∈ ((V.powerset ×ˢ V.powerset).filter (fun P : Finset ℕ × Finset ℕ =>
          P.1 ≠ P.2 ∧ Odd P.1.card ∧ Odd P.2.card ∧ Q (P.1 ∪ P.2) (symmDiff P.1 P.2))).filter
            (fun P => AuxK.um P = ⟨Y, M⟩),
          wtS (P.1 ∪ P.2) * (rel (symmDiff P.1 P.2) : ℚ) / 2 ^ (symmDiff P.1 P.2).card
      = ∑ P ∈ ((V.powerset ×ˢ V.powerset).filter (fun P : Finset ℕ × Finset ℕ =>
          P.1 ≠ P.2 ∧ Odd P.1.card ∧ Odd P.2.card ∧ Q (P.1 ∪ P.2) (symmDiff P.1 P.2))).filter
            (fun P => AuxK.um P = ⟨Y, M⟩), wtS Y * (rel M : ℚ) / 2 ^ M.card := by
        apply Finset.sum_congr rfl
        intro P hP
        rw [Finset.mem_filter, AuxK.um_eq_iff] at hP
        rw [hP.2.1, hP.2.2]
    _ = ((((V.powerset ×ˢ V.powerset).filter (fun P : Finset ℕ × Finset ℕ =>
          P.1 ≠ P.2 ∧ Odd P.1.card ∧ Odd P.2.card ∧ Q (P.1 ∪ P.2) (symmDiff P.1 P.2))).filter
            (fun P => AuxK.um P = ⟨Y, M⟩)).card : ℚ) * (wtS Y * (rel M : ℚ) / 2 ^ M.card) := by
        rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ (2 : ℚ) ^ (M.card - 1) * (wtS Y * (rel M : ℚ) / 2 ^ M.card) := by
        apply mul_le_mul_of_nonneg_right _ hc0
        exact_mod_cast hcard
    _ = wtS Y * (rel M : ℚ) / 2 := by
        obtain ⟨k, hk⟩ : ∃ k, M.card = k + 1 :=
          ⟨M.card - 1, by have := Finset.card_pos.mpr hne; omega⟩
        rw [hk, Nat.add_sub_cancel, pow_succ]
        field_simp

end Share
