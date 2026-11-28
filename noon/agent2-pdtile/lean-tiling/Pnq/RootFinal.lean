/-
The order `1/√m` for the share of bad signings, last file.  `m` elements with exponents `e`; a
signing is bad at `d` if the cyclotomic polynomial `Φ_d` divides its signed mask (`BadAt`, from
`Pnq/SignDefs.lean`).  For an odd `n` the signings that are bad at some divisor of `n` number at most
`6 · 2^m / √m`, and for every `n ≥ 1` at most `12 · 2^m / √m`; stated without roots:
`(number)^2 · m ≤ 36 · 4^m` and `(number)^2 · m ≤ 144 · 4^m`.
(Statements fixed on 28 November 2026, before any Lean proof of them.  "Twice", from odd `n` to every
`n`, is `card_exists_badAt_le` of `Pnq/EvenWhole.lean`.)
-/
import Mathlib
import Pnq.RootOne
import Pnq.RootSum
import Pnq.EvenWhole

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

/-! Lemmas for the proofs of the two theorems below, in the namespace `Pnq.RootFinalAux`. -/

namespace RootFinalAux

/-- from `x^2 · m ≤ y^2` to `x · √m ≤ y`, for nonnegative reals -/
theorem mul_sqrt_le {x y m : ℝ} (hy : 0 ≤ y) (hm : 0 ≤ m) (h : x ^ 2 * m ≤ y ^ 2) :
    x * Real.sqrt m ≤ y := by
  have h1 : (x * Real.sqrt m) ^ 2 ≤ y ^ 2 := by
    rw [mul_pow, Real.sq_sqrt hm]
    exact h
  exact (abs_le_of_sq_le_sq' h1 hy).2

/-- `(2^a)^2 = 4^a` in the reals -/
theorem two_pow_sq (a : ℕ) : ((2 : ℝ) ^ a) ^ 2 = 4 ^ a := by
  rw [← pow_mul, mul_comm, pow_mul]
  norm_num

/-- the union bound: a set of signings each of which is bad at some divisor of `n ≠ 0` has at most
as many elements as `badSet e 1` and the `badSet e d`, `d ∈ D*`, together -/
theorem card_le_sum (e : ι → ℕ) {n : ℕ} (hn0 : n ≠ 0) (S : Finset (ι → Bool))
    (hS : ∀ ε ∈ S, ∃ d, d ∣ n ∧ BadAt e ε d) :
    S.card ≤ (badSet e 1).card + ∑ d ∈ AllAux.Dstar e n, (badSet e d).card := by
  classical
  have hsub : S ⊆ badSet e 1 ∪ (AllAux.Dstar e n).biUnion (badSet e) := by
    intro ε hε
    obtain ⟨d, hdn, hbad⟩ := hS ε hε
    rcases AllAux.exists_badAt_one_or_Dstar e ε hn0 d hdn hbad with h | ⟨d', hd', h⟩
    · exact Finset.mem_union_left _ ((mem_badSet e 1 ε).mpr h)
    · exact Finset.mem_union_right _
        (Finset.mem_biUnion.mpr ⟨d', hd', (mem_badSet e d' ε).mpr h⟩)
  calc S.card ≤ (badSet e 1 ∪ (AllAux.Dstar e n).biUnion (badSet e)).card :=
        Finset.card_le_card hsub
    _ ≤ (badSet e 1).card + ((AllAux.Dstar e n).biUnion (badSet e)).card :=
        Finset.card_union_le _ _
    _ ≤ (badSet e 1).card + ∑ d ∈ AllAux.Dstar e n, (badSet e d).card :=
        Nat.add_le_add_left Finset.card_biUnion_le _

/-- the term at `1`: `(number of signings bad at 1)^2 · m ≤ 4^m` -/
theorem card_badSet_one_sq_mul_le (e : ι → ℕ) :
    (badSet e 1).card ^ 2 * Fintype.card ι ≤ 4 ^ Fintype.card ι := by
  rw [card_badSet_one]
  split_ifs with h
  · exact le_trans (Nat.mul_le_mul_left _ (Nat.le_succ _))
      (choose_half_sq_mul_le (Fintype.card ι))
  · simp

/-- `16 (k + 2) ≤ (k + 6)^2`, that is, `(k - 2)^2 ≥ 0` -/
theorem sixteen_mul_le (k : ℕ) : 16 * (k + 1 + 1) ≤ (k + 1 + 5) ^ 2 := by
  have h : (16 * ((k : ℤ) + 1 + 1) : ℤ) ≤ ((k : ℤ) + 1 + 5) ^ 2 := by
    nlinarith [sq_nonneg ((k : ℤ) - 2)]
  exact_mod_cast h

/-- the term at `d ∈ D*`, with `M = μ(d♭)`:
`(number of signings bad at d)^2 · m · 4^(M + 1) ≤ (M + 5)^2 · 4^m` -/
theorem card_badSet_term {e : ι → ℕ} {n d : ℕ} (hd : d ∈ AllAux.Dstar e n) :
    (badSet e d).card ^ 2 * Fintype.card ι * 4 ^ (μ (AllAux.flat e d) + 1) ≤
      (μ (AllAux.flat e d) + 5) ^ 2 * 4 ^ Fintype.card ι := by
  have h := card_badSet_sq_mul_le hd
  generalize μ (AllAux.flat e d) = M at h ⊢
  generalize (badSet e d).card ^ 2 * Fintype.card ι = A at h ⊢
  generalize 4 ^ Fintype.card ι = F at h ⊢
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp only [Nat.zero_sub, pow_zero, mul_one, zero_add, one_mul, pow_one] at h ⊢
    omega
  · obtain ⟨k, rfl⟩ : ∃ k, M = k + 1 := ⟨M - 1, by omega⟩
    rw [Nat.add_sub_cancel] at h
    have h4 : 4 ^ (k + 1 + 1) = 16 * 4 ^ k := by ring
    rw [h4]
    calc A * (16 * 4 ^ k) = 16 * (A * 4 ^ k) := by ring
      _ ≤ 16 * ((k + 1 + 1) * F) := Nat.mul_le_mul_left _ h
      _ = (16 * (k + 1 + 1)) * F := by ring
      _ ≤ (k + 1 + 5) ^ 2 * F := Nat.mul_le_mul_right _ (sixteen_mul_le k)

/-- the weights `(μ(d♭) + 5) / 2^(μ(d♭) + 1)` of the `d ∈ D*` add up to at most `5`, for odd `n` -/
theorem sum_weight_Dstar_le (e : ι → ℕ) {n : ℕ} (hn : ¬ 2 ∣ n) :
    ∑ d ∈ AllAux.Dstar e n,
      ((μ (AllAux.flat e d) : ℝ) + 5) / 2 ^ (μ (AllAux.flat e d) + 1) ≤ 5 := by
  have hT : ∀ t ∈ (AllAux.Dstar e n).image (AllAux.flat e), ¬ 2 ∣ t ∧ 1 < t := by
    intro t ht
    obtain ⟨d, hd, rfl⟩ := Finset.mem_image.mp ht
    exact AllAux.flat_props hn hd
  have h := sum_weight_le _ hT
  rw [Finset.sum_image (AllAux.flat_injOn e n)] at h
  have h' : ((∑ d ∈ AllAux.Dstar e n,
      ((μ (AllAux.flat e d) : ℚ) + 5) / 2 ^ (μ (AllAux.flat e d) + 1) : ℚ) : ℝ) ≤
        ((5 : ℚ) : ℝ) := Rat.cast_le.mpr h
  push_cast at h'
  exact h'

/-- the odd case for any set `S` of signings each of which is bad at some divisor of `n` -/
theorem card_sq_mul_le (e : ι → ℕ) {n : ℕ} (hn : ¬ 2 ∣ n) (S : Finset (ι → Bool))
    (hS : ∀ ε ∈ S, ∃ d, d ∣ n ∧ BadAt e ε d) :
    S.card ^ 2 * Fintype.card ι ≤ 36 * 4 ^ Fintype.card ι := by
  have hn0 : n ≠ 0 := by
    rintro rfl
    exact hn (dvd_zero 2)
  have hB := card_le_sum e hn0 S hS
  have hm0 : (0 : ℝ) ≤ (Fintype.card ι : ℝ) := Nat.cast_nonneg _
  have hr0 : 0 ≤ Real.sqrt (Fintype.card ι : ℝ) := Real.sqrt_nonneg _
  have hrr : Real.sqrt (Fintype.card ι : ℝ) ^ 2 = (Fintype.card ι : ℝ) := Real.sq_sqrt hm0
  -- the term at `1`
  have h1 : ((badSet e 1).card : ℝ) * Real.sqrt (Fintype.card ι : ℝ) ≤ 2 ^ Fintype.card ι := by
    apply mul_sqrt_le (by positivity) hm0
    rw [two_pow_sq]
    exact_mod_cast card_badSet_one_sq_mul_le e
  -- the terms at the `d ∈ D*`
  have h2 : ∀ d ∈ AllAux.Dstar e n,
      ((badSet e d).card : ℝ) * Real.sqrt (Fintype.card ι : ℝ) ≤
        ((μ (AllAux.flat e d) : ℝ) + 5) / 2 ^ (μ (AllAux.flat e d) + 1) *
          2 ^ Fintype.card ι := by
    intro d hd
    apply mul_sqrt_le (by positivity) hm0
    have hR : ((badSet e d).card : ℝ) ^ 2 * (Fintype.card ι : ℝ) *
        4 ^ (μ (AllAux.flat e d) + 1) ≤
          ((μ (AllAux.flat e d) : ℝ) + 5) ^ 2 * 4 ^ Fintype.card ι := by
      exact_mod_cast card_badSet_term hd
    rw [mul_pow, div_pow, two_pow_sq, two_pow_sq, div_mul_eq_mul_div,
      le_div_iff₀ (by positivity)]
    exact hR
  -- adding up
  have hB' : (S.card : ℝ) ≤
      ((badSet e 1).card : ℝ) + ∑ d ∈ AllAux.Dstar e n, ((badSet e d).card : ℝ) := by
    exact_mod_cast hB
  have hBr : (S.card : ℝ) * Real.sqrt (Fintype.card ι : ℝ) ≤ 6 * 2 ^ Fintype.card ι := by
    calc (S.card : ℝ) * Real.sqrt (Fintype.card ι : ℝ)
        ≤ (((badSet e 1).card : ℝ) + ∑ d ∈ AllAux.Dstar e n, ((badSet e d).card : ℝ)) *
            Real.sqrt (Fintype.card ι : ℝ) := mul_le_mul_of_nonneg_right hB' hr0
      _ = ((badSet e 1).card : ℝ) * Real.sqrt (Fintype.card ι : ℝ) +
            ∑ d ∈ AllAux.Dstar e n,
              ((badSet e d).card : ℝ) * Real.sqrt (Fintype.card ι : ℝ) := by
          rw [add_mul, Finset.sum_mul]
      _ ≤ 2 ^ Fintype.card ι + ∑ d ∈ AllAux.Dstar e n,
            ((μ (AllAux.flat e d) : ℝ) + 5) / 2 ^ (μ (AllAux.flat e d) + 1) *
              2 ^ Fintype.card ι := add_le_add h1 (Finset.sum_le_sum h2)
      _ = 2 ^ Fintype.card ι + (∑ d ∈ AllAux.Dstar e n,
            ((μ (AllAux.flat e d) : ℝ) + 5) / 2 ^ (μ (AllAux.flat e d) + 1)) *
              2 ^ Fintype.card ι := by
          rw [Finset.sum_mul]
      _ ≤ 2 ^ Fintype.card ι + 5 * 2 ^ Fintype.card ι :=
          add_le_add le_rfl
            (mul_le_mul_of_nonneg_right (sum_weight_Dstar_le e hn) (by positivity))
      _ = 6 * 2 ^ Fintype.card ι := by ring
  have hfin : (S.card : ℝ) ^ 2 * (Fintype.card ι : ℝ) ≤ 36 * 4 ^ Fintype.card ι := by
    calc (S.card : ℝ) ^ 2 * (Fintype.card ι : ℝ)
        = ((S.card : ℝ) * Real.sqrt (Fintype.card ι : ℝ)) ^ 2 := by rw [mul_pow, hrr]
      _ ≤ (6 * 2 ^ Fintype.card ι) ^ 2 :=
          pow_le_pow_left₀ (mul_nonneg (Nat.cast_nonneg _) hr0) hBr 2
      _ = 36 * 4 ^ Fintype.card ι := by
          rw [mul_pow, two_pow_sq]
          norm_num
  exact_mod_cast hfin

end RootFinalAux

open Classical in
/-- **The order `1/√m`, odd modulus.**  For an odd `n`: the square of the number of signings that are
bad at some divisor of `n`, times the number `m` of elements, is at most `36 · 4^m`. -/
theorem card_exists_badAt_sq_mul_le_of_odd (e : ι → ℕ) {n : ℕ} (hn : ¬ 2 ∣ n) :
    (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n ∧ BadAt e ε d).card ^ 2 * Fintype.card ι ≤
      36 * 4 ^ Fintype.card ι := by
  exact RootFinalAux.card_sq_mul_le e hn _ fun ε hε => (Finset.mem_filter.mp hε).2

open Classical in
/-- **The order `1/√m`, every modulus.**  For every `n ≥ 1`: the square of the number of signings
that are bad at some divisor of `n`, times the number `m` of elements, is at most `144 · 4^m`. -/
theorem card_exists_badAt_sq_mul_le (e : ι → ℕ) {n : ℕ} (hn : n ≠ 0) :
    (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n ∧ BadAt e ε d).card ^ 2 * Fintype.card ι ≤
      144 * 4 ^ Fintype.card ι := by
  obtain ⟨k, n', hodd, rfl⟩ := Nat.exists_eq_two_pow_mul_odd hn
  have hn' : ¬ 2 ∣ n' := by
    intro h2
    exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr h2)
  have h1 := card_exists_badAt_le e k hn'
  have h2 := card_exists_badAt_sq_mul_le_of_odd e hn'
  calc (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ 2 ^ k * n' ∧ BadAt e ε d).card ^ 2 *
        Fintype.card ι
      ≤ (2 * (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n' ∧ BadAt e ε d).card) ^ 2 *
        Fintype.card ι := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left h1 2)
    _ = 4 * ((Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n' ∧ BadAt e ε d).card ^ 2 *
        Fintype.card ι) := by ring
    _ ≤ 4 * (36 * 4 ^ Fintype.card ι) := Nat.mul_le_mul_left _ h2
    _ = 144 * 4 ^ Fintype.card ι := by ring

end Pnq
