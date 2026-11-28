/-
Audit scratch 1 (28 November 2026): the statement `Pnq.card_badAt_le_choose_mul_choose` as Lean has it.
Nothing here proves the theorem; the file prints it and lets Lean decide small facts about its reading.
-/
import Pnq.TwoFactors

open Finset

/-! 1. The statement, its definitions, its axioms. -/

#check @Pnq.card_badAt_le_choose_mul_choose

set_option pp.notation false in
#print Pnq.card_badAt_le_choose_mul_choose

-- every instance argument shown (which decidability instance each filter has; which `Fintype (ι → Bool)`)
set_option pp.explicit true in
#check @Pnq.card_badAt_le_choose_mul_choose

#print Pnq.BadAt
#print Pnq.P
#print Pnq.sg
#print Pnq.badSet
#print axioms Pnq.card_badAt_le_choose_mul_choose
#print axioms Pnq.card_badAt_le_choose
#check @Pnq.card_badAt_le_choose

/-! 2. The right-hand side for small numbers: row `m` lists `C(a, a/2) * C(m - a, (m - a)/2)` for `a = 0, …, m`. -/

def rhs (m a : ℕ) : ℕ := a.choose (a / 2) * (m - a).choose ((m - a) / 2)

#eval (List.range 13).map fun m => (m, (List.range (m + 1)).map fun a => rhs m a)
-- the one-divisor bound `C(m, m/2)` for comparison
#eval (List.range 13).map fun m => (m, m.choose (m / 2))
-- the share: `rhs m a / 2^m` against `C(m, m/2) / 2^m`, as rationals, for m = 12
#eval (List.range 13).map fun a => ((rhs 12 a : ℚ) / 2 ^ 12, ((12 : ℕ).choose 6 : ℚ) / 2 ^ 12)

/-! 3. The theorem applied to explicit arguments. -/

-- three elements with exponents 0, 1, 2; d = 3; x = 0: one exponent in the class, a = 1 < 3
#check Pnq.card_badAt_le_choose_mul_choose (fun k : Fin 3 => (k : ℕ)) (d := 3) (by decide) (by decide) 0
  (by decide)

-- the same with x = 300 (x ≥ d: the class of 300 % 3 = 0)
#check Pnq.card_badAt_le_choose_mul_choose (fun k : Fin 3 => (k : ℕ)) (d := 3) (by decide) (by decide) 300
  (by decide)

-- one element with exponent 7; d = 3; x = 0: the class of 0 is empty, a = 0 < 1
#check Pnq.card_badAt_le_choose_mul_choose (fun _ : Fin 1 => 7) (d := 3) (by decide) (by decide) 0 (by decide)

-- repeated exponents and exponents above d: exponents 10, 10, 10, 4, 25 (each is 1 modulo 3), with 5 and 9
-- (2 and 0 modulo 3); d = 3; x = 1: a = 5 < 7
#check Pnq.card_badAt_le_choose_mul_choose (fun k : Fin 7 => ![10, 10, 10, 4, 25, 5, 9] k) (d := 3)
  (by decide) (by decide) 1 (by decide)

/-! 4. Small facts that Lean decides, about the numbers in the instances above. -/

-- the sizes of the classes in the instances above
example : (Finset.univ.filter fun k : Fin 3 => (k : ℕ) % 3 = 0 % 3).card = 1 := by decide
example : (Finset.univ.filter fun k : Fin 3 => (k : ℕ) % 3 = 300 % 3).card = 1 := by decide
example : (Finset.univ.filter fun _ : Fin 1 => 7 % 3 = 0 % 3).card = 0 := by decide
example : (Finset.univ.filter fun k : Fin 7 => (![10, 10, 10, 4, 25, 5, 9] k : ℕ) % 3 = 1 % 3).card = 5 := by
  decide
-- and the bounds they give
example : rhs 3 1 = 2 := by decide
example : rhs 1 0 = 1 := by decide
example : rhs 7 5 = 20 := by decide

-- one element with exponent 7, d = 3, x = 1: the class is everything (a = m = 1), the hypothesis `a < m` fails
example : ¬ ((Finset.univ.filter fun _ : Fin 1 => 7 % 3 = 1 % 3).card < Fintype.card (Fin 1)) := by decide

-- with no elements the hypothesis `a < m` fails
example : ¬ ((Finset.univ.filter fun k : Fin 0 => (k : ℕ) % 3 = 0 % 3).card < Fintype.card (Fin 0)) := by decide
