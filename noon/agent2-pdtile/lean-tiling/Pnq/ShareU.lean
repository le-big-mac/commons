/-
"Sharing never helps", file U: the two address sums are bounded by the weight of the 3-sets that are not
independent (the paper's Lemma 5 (β), (γ), the last lines: "a 3-set with an edge has at most three addresses",
"the sum over y′ ... ≤ 1/3").
Prover's auxiliary lemmas: in `namespace Share.AuxU` below.
-/
import Pnq.ShareL
import Pnq.ShareN

namespace Share

namespace AuxU

/-- An odd number above a number that is at least 3 is at least 5. -/
theorem five_le {s p : ℕ} (hs : 3 ≤ s) (hp : Odd p) (hsp : s < p) : 5 ≤ p := by
  obtain ⟨k, rfl⟩ := hp
  omega

/-- The core bound at an address: the root `T` has three members of `V`, the further members lie in `V`
above some `s ≥ 3`. -/
theorem core_le {V : Finset ℕ} (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) {T W : Finset ℕ} (hT : T ⊆ V)
    (hc : T.card = 3) {s : ℕ} (hs : 3 ≤ s) (hW : W ⊆ above V s) (hd : Disjoint T W) :
    coreSum T W ≤ 29 / 32 := by
  refine coreSum_le hc (fun p hp => hV p (hT hp)) (fun p hp => ?_) hd
  have hp' := hW hp
  unfold above at hp'
  rw [Finset.mem_filter] at hp'
  exact ⟨(hV p hp'.1).1, five_le hs (hV p hp'.1).1 hp'.2⟩

/-- The weight of a set of three different numbers. -/
theorem wtS_triple {a b c : ℕ} (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    wtS {a, b, c} = wt a * wt b * wt c := by
  unfold wtS
  rw [Finset.prod_insert (by simp [hab, hac]), Finset.prod_insert (by simp [hbc]),
    Finset.prod_singleton, mul_assoc]

/-- One address `(w, y, s, y')` of the second kind: its term is at most `29/32` times the three weights. -/
theorem term2_le {V : Finset ℕ} (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) {y y' s : ℕ} (hy : y ∈ V)
    (hy' : y' ∈ V) (hs : s ∈ V) (hyy' : y ≠ y') (hys : y ≠ s) (hy's : y' ≠ s) :
    wtS {y, y', s} * coreSum {y, y', s} (above V s \ {y, y'}) ≤ wt y * wt s * (29 / 32) * wt y' := by
  have hc : ({y, y', s} : Finset ℕ).card = 3 :=
    Finset.card_eq_three.mpr ⟨y, y', s, hyy', hys, hy's, rfl⟩
  have hsub : ({y, y', s} : Finset ℕ) ⊆ V := by
    intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl | rfl <;> assumption
  have hd : Disjoint ({y, y', s} : Finset ℕ) (above V s \ {y, y'}) := by
    rw [Finset.disjoint_left]
    intro x hx hx'
    simp only [above, Finset.mem_sdiff, Finset.mem_filter, Finset.mem_insert,
      Finset.mem_singleton] at hx hx'
    rcases hx with rfl | rfl | rfl
    · exact hx'.2 (Or.inl rfl)
    · exact hx'.2 (Or.inr rfl)
    · exact lt_irrefl _ hx'.1.2
  have h := core_le hV hsub hc (hV s hs).2 Finset.sdiff_subset hd
  rw [wtS_triple hyy' hys hy's]
  calc wt y * wt y' * wt s * coreSum {y, y', s} (above V s \ {y, y'})
      ≤ wt y * wt y' * wt s * (29 / 32) :=
        mul_le_mul_of_nonneg_left h (mul_pos (mul_pos (wt_pos y) (wt_pos y')) (wt_pos s)).le
    _ = wt y * wt s * (29 / 32) * wt y' := by ring

/-- The sum over `y'` at `(w, y, s)`: at most `29/32 * 1/3` times the weights of `w`, `y`, `s`. -/
theorem inner2_le {V : Finset ℕ} (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) {w y s : ℕ} (hw : w ∈ V)
    (hy : y ∈ V) (hs : s ∈ V) (hys : y ≠ s) :
    ∑ y' ∈ V.filter (fun x => w < x ∧ x ≠ y ∧ x ≠ s),
        wtS {y, y', s} * coreSum {y, y', s} (above V s \ {y, y'}) ≤
      29 / 96 * (wt w * wt y * wt s) := by
  calc ∑ y' ∈ V.filter (fun x => w < x ∧ x ≠ y ∧ x ≠ s),
        wtS {y, y', s} * coreSum {y, y', s} (above V s \ {y, y'})
      ≤ ∑ y' ∈ V.filter (fun x => w < x ∧ x ≠ y ∧ x ≠ s), wt y * wt s * (29 / 32) * wt y' := by
        refine Finset.sum_le_sum (fun y' hy' => ?_)
        rw [Finset.mem_filter] at hy'
        exact term2_le hV hy hy'.1 hs (Ne.symm hy'.2.2.1) hys hy'.2.2.2
    _ = wt y * wt s * (29 / 32) * ∑ y' ∈ V.filter (fun x => w < x ∧ x ≠ y ∧ x ≠ s), wt y' := by
        rw [Finset.mul_sum]
    _ ≤ wt y * wt s * (29 / 32) * (wt w / 3) := by
        refine mul_le_mul_of_nonneg_left (sum_wt_gt_le (hV w hw) (fun p hp => ?_)) ?_
        · rw [Finset.mem_filter] at hp
          exact ⟨(hV p hp.1).1, hp.2.1⟩
        · exact (mul_pos (mul_pos (wt_pos y) (wt_pos s)) (by norm_num)).le
    _ = 29 / 96 * (wt w * wt y * wt s) := by ring

/-- The map from the triples `((w, y), s)` to the pairs (3-set, member): `((w, y), s) ↦ ({w, y, s}, s)`. -/
def addrMap (z : Σ _ : (Σ _ : ℕ, ℕ), ℕ) : Σ _ : Finset ℕ, ℕ := ⟨{z.1.1, z.1.2, z.2}, z.2⟩

/-- The triples `(w, y, s)` with `w < y` adjacent and `s` different from both weigh at most three times
`W3`: `(w, y, s) ↦ ({w, y, s}, s)` is injective into the pairs (3-set that is not independent, member). -/
theorem triple_sum_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) :
    ∑ w ∈ V, ∑ y ∈ V.filter (fun y => w < y ∧ adj w y), ∑ s ∈ V.filter (fun s => s ≠ w ∧ s ≠ y),
      wtS {w, y, s} ≤ 3 * W3 adj V := by
  have hR : 3 * W3 adj V =
      ∑ x ∈ (V.powerset.filter (fun T => T.card = 3 ∧ ¬ Indep adj T)).sigma (fun T => T),
        wtS x.1 := by
    rw [Finset.sum_sigma]
    unfold W3
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl (fun T hT => ?_)
    dsimp only
    rw [Finset.sum_const, (Finset.mem_filter.mp hT).2.1, nsmul_eq_mul]
    push_cast
    ring
  have hL : (∑ w ∈ V, ∑ y ∈ V.filter (fun y => w < y ∧ adj w y),
      ∑ s ∈ V.filter (fun s => s ≠ w ∧ s ≠ y), wtS {w, y, s}) =
      ∑ z ∈ (V.sigma (fun w => V.filter (fun y => w < y ∧ adj w y))).sigma
        (fun x => V.filter (fun s => s ≠ x.1 ∧ s ≠ x.2)), wtS (addrMap z).1 := by
    rw [Finset.sum_sigma, Finset.sum_sigma]
    rfl
  have hinj : Set.InjOn addrMap
      ↑((V.sigma (fun w => V.filter (fun y => w < y ∧ adj w y))).sigma
        (fun x => V.filter (fun s => s ≠ x.1 ∧ s ≠ x.2))) := by
    rintro ⟨⟨w, y⟩, s⟩ hz ⟨⟨w', y'⟩, s'⟩ hz' h
    simp only [Finset.mem_coe, Finset.mem_sigma, Finset.mem_filter] at hz hz'
    obtain ⟨⟨-, -, hwy, -⟩, -, hsw, hsy⟩ := hz
    obtain ⟨⟨-, -, hwy', -⟩, -, hsw', hsy'⟩ := hz'
    simp only [addrMap, Sigma.mk.injEq, heq_eq_eq] at h
    obtain ⟨hset, rfl⟩ := h
    have h1 : w ∈ ({w', y', s} : Finset ℕ) := hset ▸ (by simp)
    have h2 : y ∈ ({w', y', s} : Finset ℕ) := hset ▸ (by simp)
    have h3 : w' ∈ ({w, y, s} : Finset ℕ) := hset ▸ (by simp)
    have h4 : y' ∈ ({w, y, s} : Finset ℕ) := hset ▸ (by simp)
    simp only [Finset.mem_insert, Finset.mem_singleton] at h1 h2 h3 h4
    have e1 : w = w' := by omega
    have e2 : y = y' := by omega
    subst e1
    subst e2
    rfl
  have hsub : ((V.sigma (fun w => V.filter (fun y => w < y ∧ adj w y))).sigma
        (fun x => V.filter (fun s => s ≠ x.1 ∧ s ≠ x.2))).image addrMap ⊆
      (V.powerset.filter (fun T => T.card = 3 ∧ ¬ Indep adj T)).sigma (fun T => T) := by
    intro x hx
    obtain ⟨⟨⟨w, y⟩, s⟩, hz, rfl⟩ := Finset.mem_image.mp hx
    simp only [Finset.mem_sigma, Finset.mem_filter] at hz
    obtain ⟨⟨hw, hy, hwy, hadj⟩, hs, hsw, hsy⟩ := hz
    simp only [addrMap, Finset.mem_sigma, Finset.mem_filter, Finset.mem_powerset]
    refine ⟨⟨?_, ?_, ?_⟩, by simp⟩
    · intro x hx
      simp only [Finset.mem_insert, Finset.mem_singleton] at hx
      rcases hx with rfl | rfl | rfl <;> assumption
    · exact Finset.card_eq_three.mpr ⟨w, y, s, hwy.ne, Ne.symm hsw, Ne.symm hsy, rfl⟩
    · intro hI
      exact hI w (by simp) y (by simp) hwy.ne hadj
  rw [hR, hL]
  exact (Finset.sum_image (f := fun x : (Σ _ : Finset ℕ, ℕ) => wtS x.1) hinj).symm.le.trans
    (Finset.sum_le_sum_of_subset_of_nonneg hsub (fun x _ _ => (wtS_pos x.1).le))

end AuxU

/-- The address sum of the first kind is at most `87/32` (`= 3 * 29/32`) times `W3`. -/
theorem addr1_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) : addr1 adj V ≤ 87 / 32 * W3 adj V := by
  unfold addr1 W3
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum (fun T hT => ?_)
  rw [Finset.mem_filter, Finset.mem_powerset] at hT
  obtain ⟨hTV, hc, -⟩ := hT
  calc ∑ s ∈ T, wtS T * coreSum T (above V s \ T)
      ≤ ∑ _s ∈ T, wtS T * (29 / 32) := by
        refine Finset.sum_le_sum (fun s hs => ?_)
        exact mul_le_mul_of_nonneg_left
          (AuxU.core_le hV hTV hc (hV s (hTV hs)).2 Finset.sdiff_subset Finset.disjoint_sdiff)
          (wtS_pos T).le
    _ = 87 / 32 * wtS T := by
        rw [Finset.sum_const, hc, nsmul_eq_mul]
        push_cast
        ring

/-- The address sum of the second kind is at most `29/32` (`= 3 * 1/3 * 29/32`) times `W3`. -/
theorem addr2_le (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ)
    (hV : ∀ p ∈ V, Odd p ∧ 3 ≤ p) : addr2 adj V ≤ 29 / 32 * W3 adj V := by
  have h1 : addr2 adj V ≤ ∑ w ∈ V, ∑ y ∈ V.filter (fun y => w < y ∧ adj w y),
      ∑ s ∈ V.filter (fun s => s ≠ w ∧ s ≠ y), 29 / 96 * wtS {w, y, s} := by
    unfold addr2
    refine Finset.sum_le_sum (fun w hw => Finset.sum_le_sum (fun y hy =>
      Finset.sum_le_sum (fun s hs => ?_)))
    rw [Finset.mem_filter] at hy hs
    rw [AuxU.wtS_triple hy.2.1.ne (Ne.symm hs.2.1) (Ne.symm hs.2.2)]
    exact AuxU.inner2_le hV hw hy.1 hs.1 (Ne.symm hs.2.2)
  have h2 := AuxU.triple_sum_le adj V
  calc addr2 adj V
      ≤ ∑ w ∈ V, ∑ y ∈ V.filter (fun y => w < y ∧ adj w y),
          ∑ s ∈ V.filter (fun s => s ≠ w ∧ s ≠ y), 29 / 96 * wtS {w, y, s} := h1
    _ = 29 / 96 * ∑ w ∈ V, ∑ y ∈ V.filter (fun y => w < y ∧ adj w y),
          ∑ s ∈ V.filter (fun s => s ≠ w ∧ s ≠ y), wtS {w, y, s} := by
        simp only [Finset.mul_sum]
    _ ≤ 29 / 96 * (3 * W3 adj V) := mul_le_mul_of_nonneg_left h2 (by norm_num)
    _ = 29 / 32 * W3 adj V := by ring

end Share
