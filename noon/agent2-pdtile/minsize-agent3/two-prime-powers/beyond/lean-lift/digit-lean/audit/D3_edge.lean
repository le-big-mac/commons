import Pnq.EvenDigit
/-! Audit scratch file 3: the edge cases of `BadAt` and the order `d / gcd d m` (no `sorry` in this file). -/
open Pnq

-- the library's own form of "the order of the m-th power / the m-th multiple"
#check @orderOf_pow'
#check @ZMod.addOrderOf_coe
#check @Polynomial.cyclotomic_zero
#check @Polynomial.cyclotomic_one

-- d / gcd d m for d = 12 and d = 0, m = 0..12; d / m for comparison; Lean's 0 / 0 and x % 0
#eval (List.range 13).map fun m => 12 / Nat.gcd 12 m
#eval (List.range 13).map fun m => 0 / Nat.gcd 0 m
#eval (List.range 13).map fun m => 12 / m
#eval (7 % 0, 7 / 0, 0 / Nat.gcd 0 0, 7 % 1, 7 % 2 ^ 0, 13 / 2 ^ 2 % 2)

/-- at `d = 0` every signing is bad (`Φ_0 = 1`) -/
theorem badAt_zero {ι : Type*} [Fintype ι] (e : ι → ℕ) (ε : ι → Bool) : BadAt e ε 0 := by
  unfold BadAt
  rw [Polynomial.cyclotomic_zero]
  exact one_dvd _

/-- with no element the one signing is bad at every `d` (the signed mask is `0`) -/
theorem badAt_of_isEmpty {ι : Type*} [Fintype ι] [IsEmpty ι] (e : ι → ℕ) (ε : ι → Bool) (d : ℕ) : BadAt e ε d := by
  unfold BadAt P
  rw [Finset.univ_eq_empty, Finset.sum_empty]
  exact dvd_zero _

/-- the third statement in the case `d = 0` that its hypothesis excludes (any `m`, also `m = 0`) -/
theorem badAt_mul_left_iff_zero {ι : Type*} [Fintype ι] (e : ι → ℕ) (ε : ι → Bool) (m : ℕ) :
    BadAt (fun k => m * e k) ε 0 ↔ BadAt e ε (0 / Nat.gcd 0 m) := by
  rw [Nat.zero_div]
  exact ⟨fun _ => badAt_zero e ε, fun _ => badAt_zero _ ε⟩

/-- the first statement at `d = 0` says nothing: its hypothesis is `e = e'` -/
theorem congr_zero_hyp {ι : Type*} (e e' : ι → ℕ) (h : ∀ k, e k % 0 = e' k % 0) : e = e' := by
  funext k
  simpa using h k

/-- the second statement at `d = 0` -/
theorem badAt_add_left_iff_zero {ι : Type*} [Fintype ι] (e : ι → ℕ) (ε : ι → Bool) (c : ℕ) :
    BadAt (fun k => c + e k) ε 0 ↔ BadAt e ε 0 :=
  ⟨fun _ => badAt_zero e ε, fun _ => badAt_zero _ ε⟩

/-- bad at `1` is "the signs sum to `0`", whatever the exponents -/
theorem badAt_one_iff {ι : Type*} [Fintype ι] (e : ι → ℕ) (ε : ι → Bool) : BadAt e ε 1 ↔ ∑ k, sg (ε k) = 0 := by
  unfold BadAt P
  rw [Polynomial.cyclotomic_one, ← Polynomial.C_1, Polynomial.dvd_iff_isRoot]
  rw [Polynomial.IsRoot.def, ← Polynomial.coe_evalRingHom, map_sum]
  simp [Polynomial.coe_evalRingHom]

/-- so at `d = 1` the first statement holds for ANY two families of exponents (its hypothesis is empty there) -/
theorem badAt_congr_one {ι : Type*} [Fintype ι] (e e' : ι → ℕ) (ε : ι → Bool) : BadAt e ε 1 ↔ BadAt e' ε 1 := by
  rw [badAt_one_iff, badAt_one_iff]

#print axioms badAt_congr_one

#print axioms badAt_zero
#print axioms badAt_of_isEmpty
#print axioms badAt_mul_left_iff_zero
#print axioms congr_zero_hyp
#print axioms badAt_add_left_iff_zero
#print axioms badAt_one_iff
