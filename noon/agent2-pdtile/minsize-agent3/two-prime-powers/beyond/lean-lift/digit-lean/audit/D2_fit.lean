import Pnq.EvenDigit
/-! Audit scratch file 2: `flipDigit` evaluated, and what it is (no `sorry` in this file). -/
open Pnq

/-- the values of a function on `0, …, n-1` -/
def vals {α : Type} (n : ℕ) (f : ℕ → α) : List α := (List.range n).map f

def eA : ℕ → ℕ := fun k => [0, 1, 2, 3, 4, 5, 6, 7, 8, 1000001, 14, 12][k]!
def allT : ℕ → Bool := fun _ => true
def epsB : ℕ → Bool := fun k => [true, false, false, true, false, false, true, true, false, true, false, true][k]!

-- exponents, then flipDigit j on the all-true signing for j = 0, 1, 2, 3, 4, 20, 64
#eval vals 12 eA
#eval vals 12 (flipDigit 0 eA allT)
#eval vals 12 (flipDigit 1 eA allT)
#eval vals 12 (flipDigit 2 eA allT)
#eval vals 12 (flipDigit 3 eA allT)
#eval vals 12 (flipDigit 4 eA allT)
#eval vals 12 (flipDigit 20 eA allT)
#eval vals 12 (flipDigit 64 eA allT)
-- the same on a mixed signing, j = 0, 1, 2; and flipOdd for comparison with j = 0
#eval vals 12 epsB
#eval vals 12 (flipDigit 0 eA epsB)
#eval vals 12 (flipOdd eA epsB)
#eval vals 12 (flipDigit 1 eA epsB)
#eval vals 12 (flipDigit 2 eA epsB)
-- flipDigit j against the bit test of the standard library, exponents 0..199, j = 0..9: number of disagreements
#eval ((List.range 200).flatMap fun a => (List.range 10).filter fun j =>
  (flipDigit j (fun _ : Unit => a) (fun _ => true) () != !(a.testBit j))).length
-- flipDigit 0 against flipOdd, exponents 0..199, both signs: number of disagreements
#eval ((List.range 200).filter fun a =>
  (flipDigit 0 (fun _ : Unit => a) (fun _ => true) () != flipOdd (fun _ : Unit => a) (fun _ => true) ()) ||
  (flipDigit 0 (fun _ : Unit => a) (fun _ => false) () != flipOdd (fun _ : Unit => a) (fun _ => false) ())).length

example : vals 6 (flipDigit 1 (fun k => [0, 1, 2, 3, 6, 5][k]!) allT) = [true, true, false, false, false, true] := by
  decide
example : vals 4 (flipDigit 2 (fun k => [4, 3, 12, 8][k]!) allT) = [false, true, false, true] := by decide
example : vals 4 (flipDigit 0 (fun k => [4, 3, 12, 9][k]!) allT) = [true, false, true, false] := by decide

/-- digit `0` is the parity: `flipDigit 0 e = flipOdd e` -/
theorem flipDigit_zero {ι : Type*} (e : ι → ℕ) : flipDigit 0 e = flipOdd e := by
  funext ε k
  simp [flipDigit, flipOdd]

/-- `flipDigit j e` negates exactly where bit `j` of the exponent is set -/
theorem flipDigit_apply_testBit {ι : Type*} (j : ℕ) (e : ι → ℕ) (ε : ι → Bool) (k : ι) :
    flipDigit j e ε k = if (e k).testBit j then !ε k else ε k := by
  unfold flipDigit
  rw [Nat.testBit_eq_decide_div_mod_eq]
  simp

/-- twice is nothing -/
theorem flipDigit_flipDigit {ι : Type*} (j : ℕ) (e : ι → ℕ) (ε : ι → Bool) :
    flipDigit j e (flipDigit j e ε) = ε := by
  funext k
  unfold flipDigit
  by_cases h : e k / 2 ^ j % 2 = 1 <;> simp [h]

/-- with `e k = c + 2^j * f k`, `c < 2^j`: the twist by digit `j` of `e` is the twist by the parity of `f` -/
theorem flipDigit_eq_flipOdd {ι : Type*} (j c : ℕ) (hc : c < 2 ^ j) (f : ι → ℕ) :
    flipDigit j (fun k => c + 2 ^ j * f k) = flipOdd f := by
  funext ε k
  have h : (c + 2 ^ j * f k) / 2 ^ j = f k := by
    rw [Nat.add_mul_div_left _ _ (Nat.two_pow_pos j), Nat.div_eq_of_lt hc, zero_add]
  simp only [flipDigit, flipOdd, h]

/-- a lower digit, constant by the hypothesis `hc`, twists by nothing or by the global negation -/
theorem flipDigit_lower {ι : Type*} (i j c : ℕ) (hij : i < j) (e : ι → ℕ) (hc : ∀ k, e k % 2 ^ j = c) (ε : ι → Bool) :
    flipDigit i e ε = ε ∨ flipDigit i e ε = fun k => !ε k := by
  have key : ∀ k, e k / 2 ^ i % 2 = c / 2 ^ i % 2 := by
    intro k
    have h1 : (e k % 2 ^ j).testBit i = (e k).testBit i := by
      rw [Nat.testBit_mod_two_pow]; simp [hij]
    rw [hc k] at h1
    rw [Nat.testBit_eq_decide_div_mod_eq, Nat.testBit_eq_decide_div_mod_eq] at h1
    have h2 := Nat.mod_two_eq_zero_or_one (e k / 2 ^ i)
    have h3 := Nat.mod_two_eq_zero_or_one (c / 2 ^ i)
    rcases h2 with h2 | h2 <;> rcases h3 with h3 | h3 <;> simp_all
  by_cases h : c / 2 ^ i % 2 = 1
  · right; funext k; simp [flipDigit, key k, h]
  · left; funext k; simp [flipDigit, key k, h]

/-- the hypothesis `hc` with `c ≥ 2^j` forces `ι` empty -/
theorem isEmpty_of_hc {ι : Type*} (e : ι → ℕ) (j c : ℕ) (hc : ∀ k, e k % 2 ^ j = c) (h : 2 ^ j ≤ c) : IsEmpty ι :=
  ⟨fun k => absurd (hc k ▸ Nat.mod_lt (e k) (Nat.two_pow_pos j)) (not_lt.mpr h)⟩

open Classical in
/-- the fourth statement at `j = 0`, `c = 0` gives Corollary U⁻ back (so at `j = 0` it is no weaker) -/
theorem U_minus_from_digit {ι : Type*} [Fintype ι] (e : ι → ℕ) (k : ℕ) {n' : ℕ} (hn' : ¬ 2 ∣ n') :
    (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ 2 ^ k * n' ∧ BadAt e ε d).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          (∃ d, d ∣ n' ∧ BadAt e ε d) ∧ ∃ d, d ∣ n' ∧ BadAt e (flipOdd e ε) d).card ≤
      2 * (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n' ∧ BadAt e ε d).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          ∃ d, d ∣ n' ∧ BadAt e ε d ∧ BadAt e (flipOdd e ε) d).card := by
  have h := card_exists_badAt_add_card_le_of_digit e 0 0 (fun k => Nat.mod_one _) k hn'
  rw [flipDigit_zero] at h
  exact h

open Classical in
/-- and the other way: Corollary U⁻ (proved, no `sorry`) gives the fourth statement at `j = 0` -/
theorem digit_zero_from_U_minus {ι : Type*} [Fintype ι] (e : ι → ℕ) (c : ℕ) (K : ℕ) {n' : ℕ} (hn' : ¬ 2 ∣ n') :
    (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ 2 ^ K * n' ∧ BadAt e ε d).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          (∃ d, d ∣ n' ∧ BadAt e ε d) ∧ ∃ d, d ∣ n' ∧ BadAt e (flipDigit 0 e ε) d).card ≤
      2 * (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n' ∧ BadAt e ε d).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          ∃ d, d ∣ n' ∧ BadAt e ε d ∧ BadAt e (flipDigit 0 e ε) d).card := by
  rw [flipDigit_zero]
  exact card_exists_badAt_add_card_le e K hn'

#print axioms digit_zero_from_U_minus

#print axioms flipDigit_zero
#print axioms flipDigit_apply_testBit
#print axioms flipDigit_flipDigit
#print axioms flipDigit_eq_flipOdd
#print axioms flipDigit_lower
#print axioms isEmpty_of_hc
#print axioms U_minus_from_digit
