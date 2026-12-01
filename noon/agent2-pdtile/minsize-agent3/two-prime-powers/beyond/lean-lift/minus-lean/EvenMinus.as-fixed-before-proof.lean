/-
"Twice, less what is counted double" for several systems of values (30 November 2026): a sharper form of Theorem U
(`card_exists_exists_levelBad_le` of `Pnq/EvenUnion.lean`), in the same setting.  `ι` a finite type, each `k : ι` with
a position `pos k : ℕ`; `κ` any type of indices, and for each `c : κ` a system of values `val c : ι → V` in an additive
commutative group `V` (any group, any values).  Theorem U says: the signings for which some level `0, …, K` is bad for
the values of some `c` number at most twice those for which level `0` is bad for some `c`.  Here: they number at most
twice that, LESS the number of signings for which level `0` is bad for some `c` and level `1` is bad for some `c`,
PLUS the number of signings for which, for one and the same `c`, both classes modulo `2` have signed sum `0`.
(Statement fixed before any Lean proof of it.)
-/
import Pnq.EvenUnion

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι] {V : Type*} [AddCommGroup V]

open Classical in
/-- **U⁻ (several systems of values, the sharper form).**  For every `K`: the number of signings `ε` such that level
`j` is bad for the values `val c`, for some index `c` and some `j ≤ K`, PLUS the number of signings for which level
`0` is bad for some `c` and level `1` is bad for some `c` (not necessarily the same), is at most twice the number of
signings for which level `0` is bad for some `c`, PLUS the number of signings for which, for some one `c`, the class
`0` and the class `1` modulo `2` both have signed sum `0`. -/
theorem card_exists_exists_levelBad_add_card_le {κ : Type*} (pos : ι → ℕ) (val : κ → ι → V) (K : ℕ) :
    (Finset.univ.filter fun ε : ι → Bool => ∃ c, ∃ j, j ≤ K ∧ levelBad pos (val c) ε j).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          (∃ c, levelBad pos (val c) ε 0) ∧ ∃ c, levelBad pos (val c) ε 1).card ≤
      2 * (Finset.univ.filter fun ε : ι → Bool => ∃ c, levelBad pos (val c) ε 0).card +
        (Finset.univ.filter fun ε : ι → Bool =>
          ∃ c, csum pos (val c) ε 2 0 = 0 ∧ csum pos (val c) ε 2 1 = 0).card := by
  sorry

end Pnq
