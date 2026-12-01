/-
"Twice, less what is counted double" for the whole of `Z_n` (30 November 2026): a sharper form of Corollary U
(`card_exists_badAt_le` of `Pnq/EvenWhole.lean`).  `n'` odd, `k` any natural number.  For elements with exponents
`e : ι → ℕ` and a signing `ε`, write `flipOdd e ε` for the signing with the signs negated on the elements with odd
exponent.  Corollary U says: the signings that are bad at some divisor of `2^k * n'` number at most twice those that
are bad at some divisor of `n'`.  Here: they number at most twice that, LESS the number of signings `ε` such that `ε`
is bad at some divisor of `n'` and `flipOdd e ε` is bad at some divisor of `n'`, PLUS the number of signings `ε` such
that `ε` and `flipOdd e ε` are both bad at one and the same divisor of `n'`.
(Statement fixed before any Lean proof of it.)
-/
import Pnq.EvenMinus
import Pnq.EvenWhole

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

/-- the signing with the signs negated on the elements whose exponent is odd -/
def flipOdd (e : ι → ℕ) (ε : ι → Bool) : ι → Bool :=
  fun k => if e k % 2 = 1 then !ε k else ε k

/-! Lemmas for the proof of Corollary U⁻ (`card_exists_badAt_add_card_le`), in the namespace
`Pnq.MinusWholeAux`. -/

namespace MinusWholeAux

/-- `flipOdd e` is the reflection of level `0` of part T, for the positions `e` -/
theorem flipOdd_eq_tau {κ : Type*} (e : κ → ℕ) (ε : κ → Bool) :
    flipOdd e ε = TwiceAux.tau e 0 ε := by
  funext k
  have h : e k % 2 = 1 ↔ 2 ^ 0 ≤ e k % 2 ^ (0 + 1) := by
    rw [pow_zero, zero_add, pow_one]
    omega
  unfold flipOdd TwiceAux.tau
  by_cases h1 : e k % 2 = 1
  · rw [ite_eq_left h1, ite_eq_left (h.mp h1)]
  · rw [ite_eq_right h1, ite_eq_right fun h2 => h1 (h.mpr h2)]

/-- level `1` of U, for the values of `c ≥ 1`, is bad for `ε` exactly when `flipOdd e ε` is bad
at `c` -/
theorem levelBad_one_iff (e : ι → ℕ) (ε : ι → Bool) {c : ℕ} (hc : 0 < c) :
    levelBad e (WholeAux.val e c) ε 1 ↔ BadAt e (flipOdd e ε) c := by
  rw [flipOdd_eq_tau, ← WholeAux.levelBad_zero_iff e (TwiceAux.tau e 0 ε) hc, ← TwiceAux.mem_F_zero]
  exact TwiceAux.levelBad_succ_iff e (WholeAux.val e c) ε 0

/-- if both classes modulo `2` have signed sum `0`, then level `0` is bad and level `1` is bad -/
theorem levelBad_of_csum_two {V : Type*} [AddCommGroup V] (pos : ι → ℕ) (val : ι → V)
    (ε : ι → Bool) (h0 : csum pos val ε 2 0 = 0) (h1 : csum pos val ε 2 1 = 0) :
    levelBad pos val ε 0 ∧ levelBad pos val ε 1 := by
  constructor
  · have h := TwiceAux.csum_split pos val ε 0 0 (Nat.two_pow_pos 0)
    simp only [pow_zero, zero_add, pow_one] at h
    rw [levelBad_zero, ← TwiceAux.csum_one pos val ε, h, h0, h1, add_zero]
  · refine (levelBad_succ pos val ε 0).mpr fun r hr => ?_
    have hr0 : r = 0 := by
      rw [pow_zero] at hr
      omega
    subst hr0
    simp only [pow_zero, zero_add, pow_one]
    rw [h0, h1]

end MinusWholeAux

open Classical in
/-- **Corollary U⁻ (the whole of `Z_n`, the sharper form).**  `n'` odd.  The number of signings that are bad at some
divisor of `2^k * n'`, PLUS the number of signings `ε` such that `ε` is bad at some divisor of `n'` and `flipOdd e ε`
is bad at some divisor of `n'` (not necessarily the same), is at most twice the number of signings that are bad at
some divisor of `n'`, PLUS the number of signings `ε` such that `ε` and `flipOdd e ε` are both bad at one divisor of
`n'`. -/
theorem card_exists_badAt_add_card_le (e : ι → ℕ) (k : ℕ) {n' : ℕ} (hn' : ¬ 2 ∣ n') :
    (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ 2 ^ k * n' ∧ BadAt e ε d).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          (∃ d, d ∣ n' ∧ BadAt e ε d) ∧ ∃ d, d ∣ n' ∧ BadAt e (flipOdd e ε) d).card ≤
      2 * (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n' ∧ BadAt e ε d).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          ∃ d, d ∣ n' ∧ BadAt e ε d ∧ BadAt e (flipOdd e ε) d).card := by
  have hn0 : 0 < n' := Nat.pos_of_ne_zero fun h => hn' (h ▸ dvd_zero 2)
  have hU := card_exists_exists_levelBad_add_card_le (κ := {c : ℕ // c ∣ n'}) e
    (fun c => WholeAux.val e c.val) k
  refine le_trans (Nat.add_le_add (Finset.card_le_card ?_) (Finset.card_le_card ?_))
    (le_trans hU (Nat.add_le_add (Nat.mul_le_mul_left 2 (Finset.card_le_card ?_))
      (Finset.card_le_card ?_)))
  · intro ε hε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hε ⊢
    obtain ⟨d, hd, hb⟩ := hε
    obtain ⟨j, c, hj, hc, rfl⟩ := WholeAux.exists_of_dvd hd
    refine ⟨⟨c, hc⟩, j, hj, ?_⟩
    cases j with
    | zero =>
      rw [pow_zero, one_mul] at hb
      exact (WholeAux.levelBad_zero_iff e ε (Nat.pos_of_dvd_of_pos hc hn0)).mpr hb
    | succ j => exact WholeAux.levelBad_succ_of_badAt e ε (fun h => hn' (h.trans hc)) j hb
  · intro ε hε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hε ⊢
    obtain ⟨⟨d, hd, hb⟩, d', hd', hb'⟩ := hε
    exact ⟨⟨⟨d, hd⟩, (WholeAux.levelBad_zero_iff e ε (Nat.pos_of_dvd_of_pos hd hn0)).mpr hb⟩,
      ⟨d', hd'⟩, (MinusWholeAux.levelBad_one_iff e ε (Nat.pos_of_dvd_of_pos hd' hn0)).mpr hb'⟩
  · intro ε hε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hε ⊢
    obtain ⟨c, hc⟩ := hε
    exact ⟨c.val, c.property,
      (WholeAux.levelBad_zero_iff e ε (Nat.pos_of_dvd_of_pos c.property hn0)).mp hc⟩
  · intro ε hε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hε ⊢
    obtain ⟨c, h0, h1⟩ := hε
    have hc0 : 0 < c.val := Nat.pos_of_dvd_of_pos c.property hn0
    obtain ⟨hl0, hl1⟩ := MinusWholeAux.levelBad_of_csum_two e (WholeAux.val e c.val) ε h0 h1
    exact ⟨c.val, c.property, (WholeAux.levelBad_zero_iff e ε hc0).mp hl0,
      (MinusWholeAux.levelBad_one_iff e ε hc0).mp hl1⟩

end Pnq
