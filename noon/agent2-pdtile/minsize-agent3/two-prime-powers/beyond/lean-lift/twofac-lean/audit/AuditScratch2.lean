/-
Audit scratch 2 (28 November 2026): instances, and small facts about the reading that Lean decides
(`rfl`, `decide`, `simp`).  Nothing here proves the theorem.
-/
import Pnq.TwoFactors

open Finset

/-! 1. The instance arguments of the two filters and of `Finset.univ` (notation off, everything explicit). -/

set_option pp.explicit true in
set_option pp.notation false in
#check @Pnq.card_badAt_le_choose_mul_choose

/-! 2. The right-hand side AS THE THEOREM HAS IT, evaluated in explicit instances (the theorem applied to explicit
arguments; `decide` then computes the number on the right). -/

-- exponents 0, 1, 2; d = 3; x = 0: the theorem gives "at most 2 bad signings" (my count: exactly 2)
example : (Finset.univ.filter fun k : Fin 3 => (k : ℕ) % 3 = 0 % 3).card.choose
      ((Finset.univ.filter fun k : Fin 3 => (k : ℕ) % 3 = 0 % 3).card / 2) *
    (Fintype.card (Fin 3) - (Finset.univ.filter fun k : Fin 3 => (k : ℕ) % 3 = 0 % 3).card).choose
      ((Fintype.card (Fin 3) - (Finset.univ.filter fun k : Fin 3 => (k : ℕ) % 3 = 0 % 3).card) / 2) = 2 := by
  decide

-- exponents 10, 10, 10, 4, 25, 5, 9 (residues 1, 1, 1, 1, 1, 2, 0 modulo 3); d = 3; x = 1; a = 5, m = 7:
-- C(5, 2) * C(2, 1) = 20
example : (Finset.univ.filter fun k : Fin 7 => (![10, 10, 10, 4, 25, 5, 9] k : ℕ) % 3 = 1 % 3).card.choose
      ((Finset.univ.filter fun k : Fin 7 => (![10, 10, 10, 4, 25, 5, 9] k : ℕ) % 3 = 1 % 3).card / 2) *
    (Fintype.card (Fin 7) -
        (Finset.univ.filter fun k : Fin 7 => (![10, 10, 10, 4, 25, 5, 9] k : ℕ) % 3 = 1 % 3).card).choose
      ((Fintype.card (Fin 7) -
        (Finset.univ.filter fun k : Fin 7 => (![10, 10, 10, 4, 25, 5, 9] k : ℕ) % 3 = 1 % 3).card) / 2) = 20 := by
  decide

/-! 3. The conclusion can be read with `badSet` (the set of `SignDefs.lean`): the same set, by `rfl`. -/

open Classical in
example {ι : Type*} [Fintype ι] (e : ι → ℕ) (d : ℕ) :
    Pnq.badSet e d = Finset.univ.filter fun ε : ι → Bool => Pnq.BadAt e ε d := rfl

/-! 4. The class: `e k % d = x % d` is `e k ≡ x [MOD d]` by definition; `x` and `x + d` give the same class;
in `ZMod d` it is equality of the casts. -/

example (d a b : ℕ) : (a ≡ b [MOD d]) = (a % d = b % d) := rfl

example {ι : Type*} [Fintype ι] (e : ι → ℕ) (d x : ℕ) :
    (Finset.univ.filter fun k : ι => e k % d = (x + d) % d) =
      Finset.univ.filter fun k : ι => e k % d = x % d := by
  simp

#check @ZMod.natCast_eq_natCast_iff'

/-! 5. The hypotheses.  At `d = 1` every exponent is in the class of every `x`, so `a = m` and the hypothesis
`a < m` cannot hold; at `d = 0` the hypothesis `¬ 2 ∣ d` fails (and `Φ_0 = 1` in Mathlib); for `a = 0` and for
`a = m` the right-hand side is `C(m, m/2)`. -/

example {ι : Type*} [Fintype ι] (e : ι → ℕ) (x : ℕ) :
    (Finset.univ.filter fun k : ι => e k % 1 = x % 1).card = Fintype.card ι := by
  simp [Nat.mod_one, Finset.card_univ]

example : (2 : ℕ) ∣ 0 := by decide

#check (Polynomial.cyclotomic_zero ℤ : Polynomial.cyclotomic 0 ℤ = 1)
#check (Polynomial.cyclotomic_one ℤ : Polynomial.cyclotomic 1 ℤ = Polynomial.X - 1)

example (m : ℕ) : (0 : ℕ).choose (0 / 2) * (m - 0).choose ((m - 0) / 2) = m.choose (m / 2) := by simp

example (m : ℕ) : m.choose (m / 2) * (m - m).choose ((m - m) / 2) = m.choose (m / 2) := by simp

-- `¬ 2 ∣ d` for the odd numbers 1, 3, 45 and not for 0, 2, 44
example : ¬ (2 : ℕ) ∣ 1 ∧ ¬ (2 : ℕ) ∣ 3 ∧ ¬ (2 : ℕ) ∣ 45 ∧ (2 : ℕ) ∣ 0 ∧ (2 : ℕ) ∣ 2 ∧ (2 : ℕ) ∣ 44 := by decide

-- natural-number division is the floor
example : (7 : ℕ) / 2 = 3 ∧ (0 : ℕ) / 2 = 0 ∧ (1 : ℕ) / 2 = 0 := by decide
