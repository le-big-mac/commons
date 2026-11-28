/-
Audit scratch 3 (28 November 2026): the SECOND statement, `card_badAt_le_choose_mul_choose_of_odd`.
This copy of the library does not have it, so its text is copied here by command (lines 194 to 208 of the frozen
file `twofac-skeleton2/Pnq/TwoFactors.lean`: `open Classical in`, the doc comment, the statement, `sorry`), in
the same context as there (`open Finset`, `namespace Pnq`, the same `variable` line; the section closes
`open Finset` again, so that the prints below are worded as in the frozen folder's print).  Nothing here proves it.
-/
import Pnq.TwoFactors

section

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

open Classical in
/-- **Two factors, for every odd `d`.**  The bound of `card_badAt_le_choose_mul_choose` without its
hypotheses `1 < d` and `a < m`: for an odd `d` and any `x`, with `a` the number of elements `k` with
`e k ≡ x (mod d)`, the signings that are bad at `d` number at most
`C(a, ⌊a/2⌋) · C(m - a, ⌊(m - a)/2⌋)`.  (This statement was fixed on 28 November 2026 AFTER the
instance that proved the statement above had reported that its proof uses neither hypothesis and
compiles without them; so, unlike the statement above, it was not fixed before any proof of it
existed.) -/
theorem card_badAt_le_choose_mul_choose_of_odd (e : ι → ℕ) {d : ℕ} (hodd : ¬ 2 ∣ d) (x : ℕ) :
    (Finset.univ.filter fun ε : ι → Bool => BadAt e ε d).card ≤
      ((Finset.univ.filter fun k : ι => e k % d = x % d).card).choose
          ((Finset.univ.filter fun k : ι => e k % d = x % d).card / 2) *
        (Fintype.card ι - (Finset.univ.filter fun k : ι => e k % d = x % d).card).choose
          ((Fintype.card ι - (Finset.univ.filter fun k : ι => e k % d = x % d).card) / 2) := by
  sorry

end Pnq

end

/-! 1. The same three prints as `PrintTwoFactorsStatement2.lean` of the frozen folder (to be compared by `diff`
with its output), then one with every instance shown. -/

#check @Pnq.card_badAt_le_choose_mul_choose_of_odd
set_option pp.notation false in
#check @Pnq.card_badAt_le_choose_mul_choose_of_odd
set_option pp.explicit true in
#check @Pnq.card_badAt_le_choose_mul_choose_of_odd

set_option pp.explicit true in
set_option pp.notation false in
#check @Pnq.card_badAt_le_choose_mul_choose_of_odd

/-! 2. Its conclusion is the conclusion of the first statement, term for term: the two proofs below have the
same type (an equation between them is well typed only then). -/

example {ι : Type*} [Fintype ι] (e : ι → ℕ) {d : ℕ} (hd : 1 < d) (hodd : ¬ 2 ∣ d) (x : ℕ)
    (hlt : (Finset.univ.filter fun k : ι => e k % d = x % d).card < Fintype.card ι) :
    Pnq.card_badAt_le_choose_mul_choose e hd hodd x hlt =
      Pnq.card_badAt_le_choose_mul_choose_of_odd e hodd x := rfl

-- and its left side is the left side of `card_badAt_le_choose` (the one-divisor bound): `le_min` needs one left side
example {ι : Type*} [Fintype ι] (e : ι → ℕ) {d : ℕ} (hodd : ¬ 2 ∣ d) (x : ℕ) (hd0 : d ≠ 0) : True := by
  have h1 := Pnq.card_badAt_le_choose_mul_choose_of_odd e hodd x
  have h2 := Pnq.card_badAt_le_choose e hd0
  have _h3 := le_min h1 h2
  trivial

/-! 3. The second statement applied to explicit arguments in the cases it adds, and the number on its right
(the right side is taken from the applied statement itself, not retyped; `decide` computes it). -/

-- m = 0 (no elements), d = 3, x = 0: at most 1
example : True := by
  have h := Pnq.card_badAt_le_choose_mul_choose_of_odd (fun k : Fin 0 => (k : ℕ)) (d := 3) (by decide) 0
  have _h2 : _ ≤ 1 := h.trans (le_of_eq (by decide))
  trivial

-- m = 0, d = 1, x = 5: at most 1
example : True := by
  have h := Pnq.card_badAt_le_choose_mul_choose_of_odd (fun k : Fin 0 => (k : ℕ)) (d := 1) (by decide) 5
  have _h2 : _ ≤ 1 := h.trans (le_of_eq (by decide))
  trivial

-- a = m: exponents 0, 3, 6, 9, d = 3, x = 0: at most C(4, 2) * C(0, 0) = 6
example : True := by
  have h := Pnq.card_badAt_le_choose_mul_choose_of_odd (fun k : Fin 4 => ![0, 3, 6, 9] k) (d := 3) (by decide) 0
  have _h2 : _ ≤ 6 := h.trans (le_of_eq (by decide))
  trivial

-- d = 1: exponents 0, 1, 5, 7, x = 2: at most C(4, 2) * C(0, 0) = 6
example : True := by
  have h := Pnq.card_badAt_le_choose_mul_choose_of_odd (fun k : Fin 4 => ![0, 1, 5, 7] k) (d := 1) (by decide) 2
  have _h2 : _ ≤ 6 := h.trans (le_of_eq (by decide))
  trivial

-- d = 1, three elements: at most C(3, 1) * C(0, 0) = 3
example : True := by
  have h := Pnq.card_badAt_le_choose_mul_choose_of_odd (fun k : Fin 3 => (k : ℕ)) (d := 1) (by decide) 0
  have _h2 : _ ≤ 3 := h.trans (le_of_eq (by decide))
  trivial

-- a < m as in the first statement: exponents 0, 1, 2, d = 3, x = 300: at most 2
example : True := by
  have h := Pnq.card_badAt_le_choose_mul_choose_of_odd (fun k : Fin 3 => (k : ℕ)) (d := 3) (by decide) 300
  have _h2 : _ ≤ 2 := h.trans (le_of_eq (by decide))
  trivial

-- d = 0 and d = 2 are not admitted: `¬ 2 ∣ d` is false there
example : ¬ ¬ (2 : ℕ) ∣ 0 ∧ ¬ ¬ (2 : ℕ) ∣ 2 := by decide

/-! 4. The same for the FIRST statement, for the two instances of my first look whose right side I had evaluated
only through my own paraphrase `rhs` (x = 300; one element with exponent 7). -/

example : True := by
  have h := Pnq.card_badAt_le_choose_mul_choose (fun k : Fin 3 => (k : ℕ)) (d := 3) (by decide) (by decide) 300
    (by decide)
  have _h2 : _ ≤ 2 := h.trans (le_of_eq (by decide))
  trivial

example : True := by
  have h := Pnq.card_badAt_le_choose_mul_choose (fun _ : Fin 1 => 7) (d := 3) (by decide) (by decide) 0 (by decide)
  have _h2 : _ ≤ 1 := h.trans (le_of_eq (by decide))
  trivial
