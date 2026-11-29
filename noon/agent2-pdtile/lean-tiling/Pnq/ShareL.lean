/-
"Sharing never helps", file L: the arithmetic (the constants of the paper's Lemma 5, as rational numbers), and
the absence of relations on at most three odd numbers.
Prover's auxiliary lemmas: in `namespace Share.AuxL` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxL

theorem wt_pos' (p : ℕ) : 0 < wt p := by
  unfold wt
  positivity

/-- Two steps up divide the weight by four. -/
theorem wt_step {w : ℕ} (hw : 2 ≤ w) (n : ℕ) : wt (w + 2 * n + 2) = wt w * (1 / 4) ^ (n + 1) := by
  unfold wt
  have e : w + 2 * n + 2 - 2 = (w - 2) + 2 * (n + 1) := by omega
  rw [e, pow_add, pow_mul]
  norm_num
  field_simp
  rw [← mul_pow]
  norm_num

/-- The weights of different odd numbers in `(w, w + 2 n]` sum to at most `wt w / 3 * (1 - 4^-n)`. -/
theorem sum_wt_bounded {w : ℕ} (hw : Odd w ∧ 3 ≤ w) (n : ℕ) :
    ∀ W : Finset ℕ, (∀ p ∈ W, Odd p ∧ w < p ∧ p ≤ w + 2 * n) →
      ∑ p ∈ W, wt p ≤ wt w / 3 * (1 - (1 / 4) ^ n) := by
  induction n with
  | zero =>
    intro W hW
    have hW0 : W = ∅ := by
      apply Finset.eq_empty_of_forall_notMem
      intro p hp
      have := hW p hp
      omega
    subst hW0
    simp
  | succ n ih =>
    intro W hW
    have h1 : ∀ p ∈ W.erase (w + 2 * n + 2), Odd p ∧ w < p ∧ p ≤ w + 2 * n := by
      intro p hp
      rw [Finset.mem_erase] at hp
      obtain ⟨hne, hp⟩ := hp
      obtain ⟨ho, hlt, hle⟩ := hW p hp
      refine ⟨ho, hlt, ?_⟩
      obtain ⟨a, ha⟩ := ho
      obtain ⟨b, hb⟩ := hw.1
      omega
    have h2 := ih _ h1
    have h3 : ∑ p ∈ W, wt p ≤ ∑ p ∈ insert (w + 2 * n + 2) (W.erase (w + 2 * n + 2)), wt p := by
      apply Finset.sum_le_sum_of_subset_of_nonneg
      · intro p hp
        rw [Finset.mem_insert, Finset.mem_erase]
        by_cases h : p = w + 2 * n + 2
        · exact Or.inl h
        · exact Or.inr ⟨h, hp⟩
      · intro p _ _
        exact (wt_pos' p).le
    rw [Finset.sum_insert (Finset.notMem_erase _ _)] at h3
    rw [wt_step (by omega) n] at h3
    have h5 : wt w / 3 * (1 - (1 / 4) ^ n) + wt w * (1 / 4) ^ (n + 1) =
        wt w / 3 * (1 - (1 / 4) ^ (n + 1)) := by ring
    linarith

/-- For nonnegative `x i` with sum at most 1: `∏ (1 + x i) * (1 - ∑ x i) ≤ 1`. -/
theorem prod_one_add_mul_le (s : Finset ℕ) (x : ℕ → ℚ) (hx : ∀ i ∈ s, 0 ≤ x i)
    (hs : ∑ i ∈ s, x i ≤ 1) : (∏ i ∈ s, (1 + x i)) * (1 - ∑ i ∈ s, x i) ≤ 1 := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.prod_insert ha, Finset.sum_insert ha]
    rw [Finset.sum_insert ha] at hs
    have hxa : 0 ≤ x a := hx a (Finset.mem_insert_self a s)
    have hxs : ∀ i ∈ s, 0 ≤ x i := fun i hi => hx i (Finset.mem_insert_of_mem hi)
    have hS : 0 ≤ ∑ i ∈ s, x i := Finset.sum_nonneg hxs
    have hP : 0 ≤ ∏ i ∈ s, (1 + x i) :=
      Finset.prod_nonneg (fun i hi => by have := hxs i hi; linarith)
    have ih' := ih hxs (by linarith)
    have key : (1 + x a) * (∏ i ∈ s, (1 + x i)) * (1 - (x a + ∑ i ∈ s, x i)) =
        (∏ i ∈ s, (1 + x i)) * (1 - ∑ i ∈ s, x i) -
          (∏ i ∈ s, (1 + x i)) * (x a * x a + x a * ∑ i ∈ s, x i) := by ring
    have h0 : 0 ≤ (∏ i ∈ s, (1 + x i)) * (x a * x a + x a * ∑ i ∈ s, x i) :=
      mul_nonneg hP (add_nonneg (mul_nonneg hxa hxa) (mul_nonneg hxa hS))
    linarith

/-- Two different odd numbers have no relation. -/
theorem rel_pair {a b : ℕ} (hab : a ≠ b) (ha : Odd a) (hb : Odd b) : rel {a, b} = 0 := by
  unfold rel
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro P hP hEq
  rw [Finset.mem_powerset] at hP
  have hsum : ∑ p ∈ ({a, b} : Finset ℕ) \ P, p + ∑ p ∈ P, p = ∑ p ∈ ({a, b} : Finset ℕ), p :=
    Finset.sum_sdiff hP
  rw [Finset.sum_pair hab] at hsum
  have hP2 : ∑ p ∈ P, p = (if a ∈ P then a else 0) + (if b ∈ P then b else 0) := by
    have hPf : P = ({a, b} : Finset ℕ).filter (fun p => p ∈ P) := by
      ext x
      simp only [Finset.mem_filter]
      exact ⟨fun h => ⟨hP h, h⟩, fun h => h.2⟩
    conv_lhs => rw [hPf]
    rw [Finset.sum_filter, Finset.sum_pair hab]
  obtain ⟨k, hk⟩ := ha
  obtain ⟨l, hl⟩ := hb
  split_ifs at hP2 <;> omega

end AuxL

theorem wt_pos (p : ℕ) : 0 < wt p := by
  unfold wt
  positivity

theorem wtS_pos (S : Finset ℕ) : 0 < wtS S := by
  unfold wtS
  exact Finset.prod_pos (fun p _ => wt_pos p)

/-- The weights of different odd numbers larger than an odd `w ≥ 3` sum to at most a third of the weight of
`w`. -/
theorem sum_wt_gt_le {w : ℕ} (hw : Odd w ∧ 3 ≤ w) {W : Finset ℕ} (hW : ∀ p ∈ W, Odd p ∧ w < p) :
    ∑ p ∈ W, wt p ≤ wt w / 3 := by
  have h := AuxL.sum_wt_bounded hw (W.sup id) W (fun p hp => ⟨(hW p hp).1, (hW p hp).2, by
    have := Finset.le_sup (f := id) hp
    simp only [id] at this
    omega⟩)
  have h1 : (0 : ℚ) ≤ (1 / 4) ^ (W.sup id) := by positivity
  have h2 := wt_pos w
  have h3 : 0 ≤ wt w / 3 * (1 / 4) ^ (W.sup id) := mul_nonneg (by linarith) h1
  have h4 : wt w / 3 * (1 - (1 / 4) ^ (W.sup id)) = wt w / 3 - wt w / 3 * (1 / 4) ^ (W.sup id) := by
    ring
  linarith

/-- The weights of different odd numbers from 5 on sum to at most `1/6`. -/
theorem sum_wt_le {W : Finset ℕ} (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) : ∑ p ∈ W, wt p ≤ 1 / 6 := by
  have h := sum_wt_gt_le (w := 3) ⟨⟨1, rfl⟩, le_refl 3⟩ (W := W)
    (fun p hp => ⟨(hW p hp).1, by have := (hW p hp).2; omega⟩)
  have h3 : wt 3 = 1 / 2 := by
    unfold wt
    norm_num
  rw [h3] at h
  linarith

theorem prod_one_add_wt_le {W : Finset ℕ} (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) :
    ∏ p ∈ W, (1 + wt p) ≤ 6 / 5 := by
  have hs := sum_wt_le hW
  have h := AuxL.prod_one_add_mul_le W wt (fun p _ => (wt_pos p).le) (by linarith)
  have hP : 0 ≤ ∏ p ∈ W, (1 + wt p) :=
    Finset.prod_nonneg (fun p _ => by have := wt_pos p; linarith)
  nlinarith [mul_nonneg hP (sub_nonneg.mpr hs)]

theorem prod_one_add_two_wt_le {W : Finset ℕ} (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) :
    ∏ p ∈ W, (1 + 2 * wt p) ≤ 3 / 2 := by
  have hs := sum_wt_le hW
  have hs2 : ∑ p ∈ W, 2 * wt p = 2 * ∑ p ∈ W, wt p := by rw [Finset.mul_sum]
  have h : (∏ p ∈ W, (1 + 2 * wt p)) * (1 - ∑ p ∈ W, 2 * wt p) ≤ 1 :=
    AuxL.prod_one_add_mul_le W (fun p => 2 * wt p)
      (fun p _ => by have := wt_pos p; linarith) (by rw [hs2]; linarith)
  rw [hs2] at h
  have hP : 0 ≤ ∏ p ∈ W, (1 + 2 * wt p) :=
    Finset.prod_nonneg (fun p _ => by have := wt_pos p; linarith)
  nlinarith [mul_nonneg hP (sub_nonneg.mpr hs)]

/-- An odd number of odd numbers has no relation. -/
theorem rel_odd_card {M : Finset ℕ} (hM : ∀ p ∈ M, Odd p) (hc : Odd M.card) : rel M = 0 := by
  unfold rel
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro P hP hEq
  rw [Finset.mem_powerset] at hP
  have hsum : ∑ p ∈ M \ P, p + ∑ p ∈ P, p = ∑ p ∈ M, p := Finset.sum_sdiff hP
  have hodd : Odd (∑ p ∈ M, p) := by
    rw [Finset.odd_sum_iff_odd_card_odd]
    have hf : M.filter (fun p => Odd p) = M := Finset.filter_true_of_mem hM
    rw [hf]
    exact hc
  obtain ⟨k, hk⟩ := hodd
  omega

/-- One, two or three different odd numbers have no relation. -/
theorem rel_small {M : Finset ℕ} (hM : ∀ p ∈ M, Odd p) (hne : M.Nonempty) (hc : M.card ≤ 3) :
    rel M = 0 := by
  have h13 : M.card = 1 ∨ M.card = 2 ∨ M.card = 3 := by
    have := Finset.card_pos.mpr hne
    omega
  rcases h13 with h | h | h
  · exact rel_odd_card hM (by rw [h]; exact ⟨0, rfl⟩)
  · obtain ⟨a, b, hab, rfl⟩ := Finset.card_eq_two.mp h
    exact AuxL.rel_pair hab (hM a (by simp)) (hM b (by simp))
  · exact rel_odd_card hM (by rw [h]; exact ⟨1, rfl⟩)

end Share
