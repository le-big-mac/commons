/-
"Twice, less what is counted double" for several systems of values (30 November 2026): a sharper form of Theorem U
(`card_exists_exists_levelBad_le` of `Pnq/EvenUnion.lean`), in the same setting.  `ι` a finite type, each `k : ι` with
a position `pos k : ℕ`; `κ` any type of indices, and for each `c : κ` a system of values `val c : ι → V` in an additive
commutative group `V` (any group, any values).  Theorem U says: the signings for which some level `0, …, K` is bad for
the values of some `c` number at most twice those for which level `0` is bad for some `c`.  Here: they number at most
twice that, LESS the number of signings for which level `0` is bad for some `c` and level `1` is bad for some `c`,
PLUS the number of signings for which, for one and the same `c`, both classes modulo `2` have signed sum `0`.
(Statement fixed before any Lean proof of it.)
-/
import Pnq.EvenUnion

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι] {V : Type*} [AddCommGroup V]

/-! Lemmas for the proof of U⁻ (`card_exists_exists_levelBad_add_card_le`), in the namespace `Pnq.MinusAux`: the
sets `FU`, `BU`, `AU` of `Pnq.UnionAux`, and the induction of `UnionAux.card_AU_add_card_FU_le` started at level `1`
instead of level `0`, with the term `(BU 0 ∩ BU 1).card` carried along. -/

namespace MinusAux

/-- as many signings have level `1` bad for some `c` as have level `0` bad for some `c` -/
theorem card_BU_one {κ : Type*} (pos : ι → ℕ) (val : κ → ι → V) :
    (UnionAux.BU pos val 1).card = (UnionAux.BU pos val 0).card := by
  rw [UnionAux.card_BU_succ pos val 0, UnionAux.FU_zero_eq]

/-- `AU 1 = BU 0 ∪ BU 1` -/
theorem AU_one_eq {κ : Type*} (pos : ι → ℕ) (val : κ → ι → V) :
    UnionAux.AU pos val 1 = UnionAux.BU pos val 0 ∪ UnionAux.BU pos val 1 := by
  ext ε
  rw [UnionAux.mem_AU, Finset.mem_union, UnionAux.mem_BU, UnionAux.mem_BU]
  constructor
  · rintro ⟨c, j, hj, h⟩
    have hj' : j = 0 ∨ j = 1 := by omega
    rcases hj' with hj0 | hj1
    · rw [hj0] at h
      exact Or.inl ⟨c, h⟩
    · rw [hj1] at h
      exact Or.inr ⟨c, h⟩
  · rintro (⟨c, h⟩ | ⟨c, h⟩)
    · exact ⟨c, 0, Nat.zero_le 1, h⟩
    · exact ⟨c, 1, le_refl 1, h⟩

/-- inclusion and exclusion at the levels `0` and `1`: `|AU 1| + |BU 0 ∩ BU 1| = 2 |BU 0|` -/
theorem card_AU_one_add_card_inter {κ : Type*} (pos : ι → ℕ) (val : κ → ι → V) :
    (UnionAux.AU pos val 1).card + (UnionAux.BU pos val 0 ∩ UnionAux.BU pos val 1).card =
      2 * (UnionAux.BU pos val 0).card := by
  have h1 := Finset.card_union_add_card_inter (UnionAux.BU pos val 0) (UnionAux.BU pos val 1)
  have h2 := card_BU_one pos val
  rw [AU_one_eq]
  omega

/-- the stronger statement that goes through the induction on `K`, from level `1` on -/
theorem card_AU_succ_add_card_FU_add_card_inter_le {κ : Type*} (pos : ι → ℕ) (val : κ → ι → V) (K : ℕ) :
    (UnionAux.AU pos val (K + 1)).card + (UnionAux.FU pos val (K + 1)).card +
        (UnionAux.BU pos val 0 ∩ UnionAux.BU pos val 1).card ≤
      2 * (UnionAux.BU pos val 0).card + (UnionAux.FU pos val 1).card := by
  induction K with
  | zero =>
    have h := card_AU_one_add_card_inter pos val
    rw [Nat.zero_add]
    omega
  | succ K ih =>
    have h2 : (UnionAux.BU pos val (K + 1 + 1) \ UnionAux.FU pos val (K + 1 + 1)).card +
        (UnionAux.FU pos val (K + 1 + 1)).card = (UnionAux.FU pos val (K + 1)).card := by
      rw [Finset.card_sdiff_add_card_eq_card (UnionAux.FU_succ_subset_BU pos val (K + 1)),
        UnionAux.card_BU_succ]
    have h3 := (Finset.card_le_card (UnionAux.AU_succ_subset pos val (K + 1))).trans
      (Finset.card_union_le _ _)
    omega

/-- U⁻ in the sets of `Pnq.UnionAux`, for every `K` -/
theorem card_AU_add_card_inter_le {κ : Type*} (pos : ι → ℕ) (val : κ → ι → V) (K : ℕ) :
    (UnionAux.AU pos val K).card + (UnionAux.BU pos val 0 ∩ UnionAux.BU pos val 1).card ≤
      2 * (UnionAux.BU pos val 0).card + (UnionAux.FU pos val 1).card := by
  cases K with
  | zero =>
    have h := Finset.card_le_card
      (Finset.inter_subset_left (s₁ := UnionAux.BU pos val 0) (s₂ := UnionAux.BU pos val 1))
    rw [UnionAux.AU_zero_eq]
    omega
  | succ K =>
    have h := card_AU_succ_add_card_FU_add_card_inter_le pos val K
    omega

/-- membership in `FU 1`: for some one `c`, the class `0` and the class `1` modulo `2` both have signed sum `0` -/
theorem mem_FU_one {κ : Type*} (pos : ι → ℕ) (val : κ → ι → V) (ε : ι → Bool) :
    ε ∈ UnionAux.FU pos val 1 ↔ ∃ c, csum pos (val c) ε 2 0 = 0 ∧ csum pos (val c) ε 2 1 = 0 := by
  rw [UnionAux.mem_FU]
  refine exists_congr fun c => ?_
  rw [TwiceAux.mem_F, pow_one]
  constructor
  · intro h
    exact ⟨h 0 (by omega), h 1 (by omega)⟩
  · rintro ⟨h0, h1⟩ r hr
    have hr' : r = 0 ∨ r = 1 := by omega
    rcases hr' with hr0 | hr1
    · rw [hr0]
      exact h0
    · rw [hr1]
      exact h1

/-- U⁻ for any four sets of signings with the four membership conditions of the statement (so that it does not
matter with which decidability instances the four filters of the statement are written) -/
theorem card_add_card_le_of_mem {κ : Type*} (pos : ι → ℕ) (val : κ → ι → V) (K : ℕ)
    (s1 s2 s3 s4 : Finset (ι → Bool))
    (h1 : ∀ ε, ε ∈ s1 ↔ ∃ c, ∃ j, j ≤ K ∧ levelBad pos (val c) ε j)
    (h2 : ∀ ε, ε ∈ s2 ↔ (∃ c, levelBad pos (val c) ε 0) ∧ ∃ c, levelBad pos (val c) ε 1)
    (h3 : ∀ ε, ε ∈ s3 ↔ ∃ c, levelBad pos (val c) ε 0)
    (h4 : ∀ ε, ε ∈ s4 ↔ ∃ c, csum pos (val c) ε 2 0 = 0 ∧ csum pos (val c) ε 2 1 = 0) :
    s1.card + s2.card ≤ 2 * s3.card + s4.card := by
  have e1 : s1 = UnionAux.AU pos val K := by
    ext ε
    rw [h1, UnionAux.mem_AU]
  have e2 : s2 = UnionAux.BU pos val 0 ∩ UnionAux.BU pos val 1 := by
    ext ε
    rw [h2, Finset.mem_inter, UnionAux.mem_BU, UnionAux.mem_BU]
  have e3 : s3 = UnionAux.BU pos val 0 := by
    ext ε
    rw [h3, UnionAux.mem_BU]
  have e4 : s4 = UnionAux.FU pos val 1 := by
    ext ε
    rw [h4, mem_FU_one]
  rw [e1, e2, e3, e4]
  exact card_AU_add_card_inter_le pos val K

end MinusAux

open Classical in
/-- **U⁻ (several systems of values, the sharper form).**  For every `K`: the number of signings `ε` such that level
`j` is bad for the values `val c`, for some index `c` and some `j ≤ K`, PLUS the number of signings for which level
`0` is bad for some `c` and level `1` is bad for some `c` (not necessarily the same), is at most twice the number of
signings for which level `0` is bad for some `c`, PLUS the number of signings for which, for some one `c`, the class
`0` and the class `1` modulo `2` both have signed sum `0`. -/
theorem card_exists_exists_levelBad_add_card_le {κ : Type*} (pos : ι → ℕ) (val : κ → ι → V) (K : ℕ) :
    (Finset.univ.filter fun ε : ι → Bool => ∃ c, ∃ j, j ≤ K ∧ levelBad pos (val c) ε j).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          (∃ c, levelBad pos (val c) ε 0) ∧ ∃ c, levelBad pos (val c) ε 1).card ≤
      2 * (Finset.univ.filter fun ε : ι → Bool => ∃ c, levelBad pos (val c) ε 0).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          ∃ c, csum pos (val c) ε 2 0 = 0 ∧ csum pos (val c) ε 2 1 = 0).card := by
  refine MinusAux.card_add_card_le_of_mem pos val K _ _ _ _ ?_ ?_ ?_ ?_
  · intro ε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  · intro ε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  · intro ε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  · intro ε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]

end Pnq
