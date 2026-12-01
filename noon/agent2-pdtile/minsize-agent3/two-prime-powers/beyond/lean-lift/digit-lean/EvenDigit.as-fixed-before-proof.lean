/-
"Twice, less what is counted double", for any binary digit (30 November 2026): Corollary U⁻
(`card_exists_badAt_add_card_le` of `Pnq/EvenMinusWhole.lean`) with the parity of the exponents replaced by their
binary digit `j`, for elements whose exponents all agree modulo `2^j`.  `n'` odd, `K` any natural number.  For
elements with exponents `e : ι → ℕ` and a signing `ε`, write `flipDigit j e ε` for the signing with the signs negated
on the elements whose exponent has binary digit `j` equal to 1 (digit 0 is the parity: `flipDigit 0 e = flipOdd e`).
If all exponents are congruent modulo `2^j`, then the signings that are bad at some divisor of `2^K * n'` number at
most twice those that are bad at some divisor of `n'`, LESS the number of signings `ε` such that `ε` is bad at some
divisor of `n'` and `flipDigit j e ε` is bad at some divisor of `n'`, PLUS the number of signings `ε` such that `ε`
and `flipDigit j e ε` are both bad at one and the same divisor of `n'`.  (The statement is of use for the lowest
digit in which the exponents differ; it does not ask that they differ in digit `j`.)
(Statement and definition fixed before any Lean proof.)
-/
import Pnq.EvenMinusWhole
import Pnq.EvenShift
import Pnq.EvenMul

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

/-- the signing with the signs negated on the elements whose exponent has binary digit `j` equal to 1
(`e k / 2 ^ j % 2 = 1`; digit 0 is the parity) -/
def flipDigit (j : ℕ) (e : ι → ℕ) (ε : ι → Bool) : ι → Bool :=
  fun k => if e k / 2 ^ j % 2 = 1 then !ε k else ε k

open Classical in
/-- **Corollary U⁻ for the binary digit `j`.**  `n'` odd, all exponents congruent to `c` modulo `2^j`.  The number of
signings that are bad at some divisor of `2^K * n'`, PLUS the number of signings `ε` such that `ε` is bad at some
divisor of `n'` and `flipDigit j e ε` is bad at some divisor of `n'` (not necessarily the same), is at most twice the
number of signings that are bad at some divisor of `n'`, PLUS the number of signings `ε` such that `ε` and
`flipDigit j e ε` are both bad at one divisor of `n'`. -/
theorem card_exists_badAt_add_card_le_of_digit (e : ι → ℕ) (j c : ℕ) (hc : ∀ k, e k % 2 ^ j = c) (K : ℕ)
    {n' : ℕ} (hn' : ¬ 2 ∣ n') :
    (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ 2 ^ K * n' ∧ BadAt e ε d).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          (∃ d, d ∣ n' ∧ BadAt e ε d) ∧ ∃ d, d ∣ n' ∧ BadAt e (flipDigit j e ε) d).card ≤
      2 * (Finset.univ.filter fun ε : ι → Bool => ∃ d, d ∣ n' ∧ BadAt e ε d).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          ∃ d, d ∣ n' ∧ BadAt e ε d ∧ BadAt e (flipDigit j e ε) d).card := by
  sorry

end Pnq
