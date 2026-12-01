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
  sorry

end Pnq
