/-
"Sharing never helps", file L: the arithmetic (the constants of the paper's Lemma 5, as rational numbers), and
the absence of relations on at most three odd numbers.
Prover's auxiliary lemmas: in `namespace Share.AuxL` below.
-/
import Pnq.ShareAux

namespace Share

namespace AuxL

end AuxL

theorem wt_pos (p : ℕ) : 0 < wt p := by
  sorry

theorem wtS_pos (S : Finset ℕ) : 0 < wtS S := by
  sorry

/-- The weights of different odd numbers larger than an odd `w ≥ 3` sum to at most a third of the weight of
`w`. -/
theorem sum_wt_gt_le {w : ℕ} (hw : Odd w ∧ 3 ≤ w) {W : Finset ℕ} (hW : ∀ p ∈ W, Odd p ∧ w < p) :
    ∑ p ∈ W, wt p ≤ wt w / 3 := by
  sorry

/-- The weights of different odd numbers from 5 on sum to at most `1/6`. -/
theorem sum_wt_le {W : Finset ℕ} (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) : ∑ p ∈ W, wt p ≤ 1 / 6 := by
  sorry

theorem prod_one_add_wt_le {W : Finset ℕ} (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) :
    ∏ p ∈ W, (1 + wt p) ≤ 6 / 5 := by
  sorry

theorem prod_one_add_two_wt_le {W : Finset ℕ} (hW : ∀ p ∈ W, Odd p ∧ 5 ≤ p) :
    ∏ p ∈ W, (1 + 2 * wt p) ≤ 3 / 2 := by
  sorry

/-- An odd number of odd numbers has no relation. -/
theorem rel_odd_card {M : Finset ℕ} (hM : ∀ p ∈ M, Odd p) (hc : Odd M.card) : rel M = 0 := by
  sorry

/-- One, two or three different odd numbers have no relation. -/
theorem rel_small {M : Finset ℕ} (hM : ∀ p ∈ M, Odd p) (hne : M.Nonempty) (hc : M.card ≤ 3) :
    rel M = 0 := by
  sorry

end Share
