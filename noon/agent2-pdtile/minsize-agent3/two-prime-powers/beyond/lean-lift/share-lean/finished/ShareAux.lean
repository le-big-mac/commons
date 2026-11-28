/-
"Sharing never helps": the auxiliary definitions shared by the lemma files (definitions only).

Three levels.
* System level: the state `st A ε p` of a number `p` at a signing (`some true`: all signs on `A p` are `+`;
  `some false`: all are `-`; `none`: not flat), and the sharing graph `share A`.
* State level (no system): a state is a function `s : ℕ → Option Bool`; `sval`, `OddFlat`, `svals` are the value,
  "odd and flat" and the set of values of a family of sets at a state.
* Graph level (no system, no numbers): a graph is a relation `adj : ℕ → ℕ → Prop` (in every lemma it is assumed
  symmetric; its values `adj p p` are never looked at); independent sets, the greedy completion, the maximal
  independent sets, the local counts `mu`, their sum `Psi`, and the bad pairs.
* Weights (rational numbers): `wt p = 2^-(p-2)`, `rel M` = the number of ways to give the members of `M` signs with
  sum 0, and the sums `W3`, `Wnon`, `Xpairs`, `XYM`, `relw`, `coreSum`, `addr1`, `addr2`.
-/
import Pnq.ShareDefs

namespace Share

/-! ### System level -/

section system

variable {E : Type*} [Fintype E] [DecidableEq E]

/-- The state of `p` at the signing `ε`: `some true` if all signs on `A p` are `+`, `some false` if all are `-`
(and not all `+`), `none` if `p` is not flat. -/
def st (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) : Option Bool :=
  if FlatPlus A ε p then some true else if FlatMinus A ε p then some false else none

/-- The sharing graph of a system: different numbers whose sets meet. -/
def share (A : ℕ → Finset E) (p q : ℕ) : Prop := p ≠ q ∧ ¬ Disjoint (A p) (A q)

instance (A : ℕ → Finset E) : DecidableRel (share A) := fun p q => by
  unfold share; infer_instance

end system

/-! ### State level -/

/-- The value of `T` at the state `s`: `+p` for the members in state `some true`, `-p` for the others. -/
def sval (s : ℕ → Option Bool) (T : Finset ℕ) : ℤ :=
  ∑ p ∈ T, if s p = some true then (p : ℤ) else -(p : ℤ)

/-- `T` has an odd number of members and each of them is flat at the state `s`. -/
def OddFlat (s : ℕ → Option Bool) (T : Finset ℕ) : Prop := Odd T.card ∧ ∀ p ∈ T, s p ≠ none

instance (s : ℕ → Option Bool) (T : Finset ℕ) : Decidable (OddFlat s T) := by
  unfold OddFlat; infer_instance

/-- The set of the values, at the state `s`, of the odd flat members of the family `F`. -/
def svals (s : ℕ → Option Bool) (F : Finset (Finset ℕ)) : Finset ℤ :=
  (F.filter (fun T => OddFlat s T)).image (sval s)

/-! ### Graph level -/

/-- `T` is independent: no two different members are adjacent. -/
def Indep (adj : ℕ → ℕ → Prop) (T : Finset ℕ) : Prop := ∀ p ∈ T, ∀ q ∈ T, p ≠ q → ¬ adj p q

instance (adj : ℕ → ℕ → Prop) [DecidableRel adj] (T : Finset ℕ) : Decidable (Indep adj T) := by
  unfold Indep; infer_instance

/-- The independent subsets of `V`. -/
def indepSets (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) : Finset (Finset ℕ) :=
  V.powerset.filter (fun T => Indep adj T)

/-- The greedy completion of `T` in `V`: go through the members of `V` in increasing order and put `w` into the
set if `w` is adjacent to no member of the present set. -/
def greedy (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V T : Finset ℕ) : Finset ℕ :=
  (V.sort (· ≤ ·)).foldl (fun S w => if ∃ u ∈ S, adj w u then S else insert w S) T

/-- The maximal independent subsets of `V`. -/
def mis (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) : Finset (Finset ℕ) :=
  V.powerset.filter (fun U => Indep adj U ∧ ∀ w ∈ V, w ∉ U → ∃ u ∈ U, adj w u)

/-- The subsets of `U` whose greedy completion is not `U` (for a maximal independent `U` and a symmetric graph:
the subsets of `U` that lie in a maximal independent set earlier than `U` in the lex order). -/
def oldSets (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V U : Finset ℕ) : Finset (Finset ℕ) :=
  U.powerset.filter (fun T => greedy adj V T ≠ U)

/-- The number of values of the subsets of `U` that are not values of old subsets of `U`.
It depends only on the state on `U`. -/
def mu (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool) (U : Finset ℕ) : ℕ :=
  (svals s U.powerset \ svals s (oldSets adj V U)).card

/-- The sum of the local counts `mu` over the maximal independent sets. -/
def Psi (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool) : ℕ :=
  ∑ U ∈ mis adj V, mu adj V s U

/-- The lex order of sets: `U` comes before `U'` if the smallest number that lies in exactly one of them
lies in `U`. -/
def lexLT (U U' : Finset ℕ) : Prop := ∃ m ∈ U, m ∉ U' ∧ ∀ x ∈ U', x ∉ U → m < x

instance (U U' : Finset ℕ) : Decidable (lexLT U U') := by
  unfold lexLT; infer_instance

/-- The second kind of bad pair `(Y, M)`: some `w` of `V` outside `Y` is adjacent to a larger member `y` of `M`
and smaller than a second member `y'` of `M`. -/
def Bad2 (adj : ℕ → ℕ → Prop) (V Y M : Finset ℕ) : Prop :=
  ∃ w ∈ V, w ∉ Y ∧ ∃ y ∈ M, ∃ y' ∈ M, y ≠ y' ∧ adj w y ∧ w < y ∧ w < y'

instance (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V Y M : Finset ℕ) : Decidable (Bad2 adj V Y M) := by
  unfold Bad2; infer_instance

/-- `(Y, M)` is bad: `Y` is not independent, or `Bad2`. -/
def Bad (adj : ℕ → ℕ → Prop) (V Y M : Finset ℕ) : Prop := ¬ Indep adj Y ∨ Bad2 adj V Y M

instance (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V Y M : Finset ℕ) : Decidable (Bad adj V Y M) := by
  unfold Bad; infer_instance

/-- The ordered bad coinciding pairs at the state `s`: pairs `(T, T')` of different odd flat subsets of `V` with
equal values, whose union and symmetric difference form a bad pair. -/
def badPairs (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) (s : ℕ → Option Bool) :
    Finset (Finset ℕ × Finset ℕ) :=
  (V.powerset ×ˢ V.powerset).filter (fun P => P.1 ≠ P.2 ∧ OddFlat s P.1 ∧ OddFlat s P.2 ∧
    sval s P.1 = sval s P.2 ∧ Bad adj V (P.1 ∪ P.2) (symmDiff P.1 P.2))

/-! ### Weights -/

/-- The weight of `p`: `2^-(p-2)`, the probability that `p` is flat in the family. -/
def wt (p : ℕ) : ℚ := 1 / 2 ^ (p - 2)

/-- The weight of a set: the product of the weights of its members. -/
def wtS (S : Finset ℕ) : ℚ := ∏ p ∈ S, wt p

/-- The number of ways to give the members of `M` signs with sum `0`: the number of subsets `P` of `M` whose sum
is the sum of the rest of `M`.  (`rel ∅ = 1`.) -/
def rel (M : Finset ℕ) : ℕ := (M.powerset.filter (fun P => ∑ p ∈ P, p = ∑ p ∈ M \ P, p)).card

/-- The weight of the 3-subsets of `V` that are not independent. -/
def W3 (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) : ℚ :=
  ∑ T ∈ V.powerset.filter (fun T => T.card = 3 ∧ ¬ Indep adj T), wtS T

/-- The weight of the odd subsets of `V` that are not independent. -/
def Wnon (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) : ℚ :=
  ∑ T ∈ V.powerset.filter (fun T => Odd T.card ∧ ¬ Indep adj T), wtS T

/-- The sum, over the ordered pairs `(T, T')` of different odd subsets of `V` with `Q (T ∪ T') (T ∆ T')`, of the
family's probability that both are flat with equal values. -/
def Xpairs (Q : Finset ℕ → Finset ℕ → Prop) [∀ Y M, Decidable (Q Y M)] (V : Finset ℕ) : ℚ :=
  ∑ P ∈ (V.powerset ×ˢ V.powerset).filter (fun P => P.1 ≠ P.2 ∧ Odd P.1.card ∧ Odd P.2.card ∧
      Q (P.1 ∪ P.2) (symmDiff P.1 P.2)),
    wtS (P.1 ∪ P.2) * (rel (symmDiff P.1 P.2) : ℚ) / 2 ^ (symmDiff P.1 P.2).card

/-- The sum of `wtS Y * rel M` over the pairs `M ⊆ Y ⊆ V` with `M` nonempty and `Q Y M`. -/
def XYM (Q : Finset ℕ → Finset ℕ → Prop) [∀ Y M, Decidable (Q Y M)] (V : Finset ℕ) : ℚ :=
  ∑ Y ∈ V.powerset, ∑ M ∈ Y.powerset.filter (fun M => M.Nonempty ∧ Q Y M), wtS Y * (rel M : ℚ)

/-- The weighted number of relations with root `R` and further members in `W`. -/
def relw (R W : Finset ℕ) : ℚ :=
  ∑ M ∈ (R ∪ W).powerset.filter (fun M => M.Nonempty), (rel M : ℚ) * wtS (M \ R)

/-- The core sum: over `Z ⊆ W`, the weight of `Z` times the number of relations on nonempty subsets of `R ∪ Z`. -/
def coreSum (R W : Finset ℕ) : ℚ :=
  ∑ Z ∈ W.powerset, wtS Z * ∑ M ∈ (R ∪ Z).powerset.filter (fun M => M.Nonempty), (rel M : ℚ)

/-- The members of `V` above `s`. -/
def above (V : Finset ℕ) (s : ℕ) : Finset ℕ := V.filter (fun x => s < x)

/-- The address sum of the first kind: over the 3-subsets `T` of `V` that are not independent and the members
`s` of `T`, the weight of `T` times the core sum with root `T` over the members of `V` above `s` outside `T`. -/
def addr1 (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) : ℚ :=
  ∑ T ∈ V.powerset.filter (fun T => T.card = 3 ∧ ¬ Indep adj T), ∑ s ∈ T,
    wtS T * coreSum T (above V s \ T)

/-- The address sum of the second kind: over `w < y` adjacent, `s` different from both, and `y'` above `w`
different from `y` and `s`, the weight of `{y, y', s}` times the core sum with this root over the members of `V`
above `s` other than `y`, `y'`. -/
def addr2 (adj : ℕ → ℕ → Prop) [DecidableRel adj] (V : Finset ℕ) : ℚ :=
  ∑ w ∈ V, ∑ y ∈ V.filter (fun y => w < y ∧ adj w y), ∑ s ∈ V.filter (fun s => s ≠ w ∧ s ≠ y),
    ∑ y' ∈ V.filter (fun x => w < x ∧ x ≠ y ∧ x ≠ s),
      wtS {y, y', s} * coreSum {y, y', s} (above V s \ {y, y'})

end Share
