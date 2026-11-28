/-
"Sharing never helps": the definitions.

A system of singles on a finite set `V` of odd numbers from 3 on: a finite type `E` of elements, each carrying a
sign, and for every `p ∈ V` a set `A p` of `p - 1` elements.  For a signing `ε : E → Bool` (`true` is the sign +),
`p` is flat when all the signs on `A p` are equal; a set `T ⊆ V` is admissible when it has an odd number of
members, each of them flat, and the sets `A p`, `p ∈ T`, are pairwise disjoint; its value is the sum of `± p`
over `p ∈ T`, with the common sign of `A p`.  `count V A` is the number of different values, summed over all
signings: the expected number of different values is `count V A / 2 ^ (number of elements)`.
The family on `V` is the system in which the sets are pairwise disjoint: its elements are the pairs `(p, i)`,
`p ∈ V`, `i < p - 1`.
-/
import Mathlib

namespace Share

variable {E : Type*} [Fintype E] [DecidableEq E]

/-- All the signs on `A p` are `+`. -/
def FlatPlus (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) : Prop := ∀ x ∈ A p, ε x = true

/-- All the signs on `A p` are `-`. -/
def FlatMinus (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) : Prop := ∀ x ∈ A p, ε x = false

instance (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) : Decidable (FlatPlus A ε p) := by
  unfold FlatPlus; infer_instance

instance (A : ℕ → Finset E) (ε : E → Bool) (p : ℕ) : Decidable (FlatMinus A ε p) := by
  unfold FlatMinus; infer_instance

/-- `T` is admissible at the signing `ε`: an odd number of members, each flat, their sets pairwise disjoint. -/
def Admissible (A : ℕ → Finset E) (ε : E → Bool) (T : Finset ℕ) : Prop :=
  Odd T.card ∧ (∀ p ∈ T, FlatPlus A ε p ∨ FlatMinus A ε p) ∧
    ∀ p ∈ T, ∀ q ∈ T, p ≠ q → Disjoint (A p) (A q)

instance (A : ℕ → Finset E) (ε : E → Bool) (T : Finset ℕ) : Decidable (Admissible A ε T) := by
  unfold Admissible; infer_instance

/-- The value of `T`: the sum of `+p` over the members whose signs are all `+` and of `-p` over the others. -/
def value (A : ℕ → Finset E) (ε : E → Bool) (T : Finset ℕ) : ℤ :=
  ∑ p ∈ T, if FlatPlus A ε p then (p : ℤ) else -(p : ℤ)

/-- The set of values of the admissible subsets of `V` at the signing `ε`. -/
def vals (V : Finset ℕ) (A : ℕ → Finset E) (ε : E → Bool) : Finset ℤ :=
  (V.powerset.filter (fun T => Admissible A ε T)).image (value A ε)

/-- The number of different values, summed over all signings. -/
def count (V : Finset ℕ) (A : ℕ → Finset E) : ℕ :=
  ∑ ε : E → Bool, (vals V A ε).card

/-- The elements of the family on `V`: the pairs `(p, i)` with `p ∈ V` and `i < p - 1`. -/
abbrev FamE (V : Finset ℕ) : Type := (p : {p : ℕ // p ∈ V}) × Fin (p.1 - 1)

/-- The sets of the family: `A p` is the set of the pairs `(p, i)`. -/
def famA (V : Finset ℕ) (p : ℕ) : Finset (FamE V) :=
  Finset.univ.filter (fun x => x.1.1 = p)

end Share
