/-
Two factors at one divisor: the lemma of the text on the limits (`limits.md`, Lemma 1), in the form
with exponents.  For an odd `d > 1`: if `a` of the exponents lie in one residue class modulo `d` and
at least one exponent does not, then at most `C(a, ⌊a/2⌋) · C(m - a, ⌊(m - a)/2⌋)` of the `2^m`
signings are bad at `d`.
(Statement fixed on 28 November 2026, before any Lean proof of it.  `BadAt` is from
`Pnq/SignDefs.lean`; Erdős's bound for one value is in `Pnq/Offord.lean`; the bound `C(m, ⌊m/2⌋)` at
one divisor is `card_badAt_le_choose` of `Pnq/OffordBad.lean`, which is the case of an empty class,
`a = 0`.)
-/
import Mathlib
import Pnq.OffordBad

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

open Classical in
/-- **Two factors.**  Let `d > 1` be odd, `x` a residue, and `a` the number of elements `k` with
`e k ≡ x (mod d)`.  If `a < m`, the signings that are bad at `d` number at most
`C(a, ⌊a/2⌋) · C(m - a, ⌊(m - a)/2⌋)`. -/
theorem card_badAt_le_choose_mul_choose (e : ι → ℕ) {d : ℕ} (hd : 1 < d) (hodd : ¬ 2 ∣ d) (x : ℕ)
    (hlt : (Finset.univ.filter fun k : ι => e k % d = x % d).card < Fintype.card ι) :
    (Finset.univ.filter fun ε : ι → Bool => BadAt e ε d).card ≤
      ((Finset.univ.filter fun k : ι => e k % d = x % d).card).choose
          ((Finset.univ.filter fun k : ι => e k % d = x % d).card / 2) *
        (Fintype.card ι - (Finset.univ.filter fun k : ι => e k % d = x % d).card).choose
          ((Fintype.card ι - (Finset.univ.filter fun k : ι => e k % d = x % d).card) / 2) := by
  sorry

end Pnq
