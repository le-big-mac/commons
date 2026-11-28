/-
The order `1/√m` for the share of bad signings, second file: the pieces at one live level.
`p` prime, `i ≥ 1`, `p ∤ d`, the level `i` of `p` live.  The pieces are the occupied classes modulo
`p^(i-1)` but one, and the `p` classes modulo `p^i` of that one; their number is
`N = (number of occupied classes modulo p^(i-1)) + p - 1`.  A signing that is bad at `p^i · d` costs a
factor `1/2` for each piece but two, and Erdős's factor for a largest piece: with `s` its size
(so `m ≤ s · N`), at most `C(s, ⌊s/2⌋) · 2^(m - s) / 2^(N - 2)` signings are bad at `p^i · d`.
(Statement fixed on 28 November 2026, before any Lean proof of it.  `BadAt`, `badSet`, `live` are from
`Pnq/SignDefs.lean`; the flatness of the class sums is `classSum_eq_of_badAt` of `Pnq/SignSlice.lean`;
Erdős's bound for one value is in `Pnq/Offord.lean`.)
-/
import Mathlib
import Pnq.SignSlice
import Pnq.Offord

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

/-- **Pieces.**  `p` prime, `i ≥ 1`, `p ∤ d`, the level `i` of `p` live for `e`.  Write `m` for the
number of elements and `N` for the number of occupied classes modulo `p^(i-1)` plus `p - 1`.  Then
there is `s ≤ m` with `m ≤ s · N` such that the signings that are bad at `p^i · d` number at most
`C(s, ⌊s/2⌋) · 2^(m - s) / 2^(N - 2)`. -/
theorem card_badSet_pieces (e : ι → ℕ) {p : ℕ} (hp : p.Prime) {i : ℕ} (hi : 1 ≤ i) {d : ℕ}
    (hd : ¬ p ∣ d) (hlive : live e p i = true) :
    ∃ s, s ≤ Fintype.card ι ∧
      Fintype.card ι ≤ s * ((Finset.univ.image fun k => e k % p ^ (i - 1)).card + p - 1) ∧
      (badSet e (p ^ i * d)).card *
          2 ^ ((Finset.univ.image fun k => e k % p ^ (i - 1)).card + p - 3) ≤
        s.choose (s / 2) * 2 ^ (Fintype.card ι - s) := by
  sorry

end Pnq
