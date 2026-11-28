/-
Two factors at one divisor: the lemma of the text on the limits (`limits.md`, Lemma 1), in the form
with exponents.  For an odd `d > 1`: if `a` of the exponents lie in one residue class modulo `d` and
at least one exponent does not, then at most `C(a, ⌊a/2⌋) · C(m - a, ⌊(m - a)/2⌋)` of the `2^m`
signings are bad at `d`.
(Statement fixed on 28 November 2026, before any Lean proof of it.  `BadAt` is from
`Pnq/SignDefs.lean`; Erdős's bound for one value is in `Pnq/Offord.lean`; the bound `C(m, ⌊m/2⌋)` at
one divisor is `card_badAt_le_choose` of `Pnq/OffordBad.lean`, which is the case of an empty class,
`a = 0`.)
(Added on 28 November 2026, after the proofs: the file holds a second statement,
`card_badAt_le_choose_mul_choose_of_odd`, for every odd `d` and without the hypothesis `a < m`; it
was fixed after the first was proved, as its own comment says.  That comment's "its proof uses
neither hypothesis" is loose: the proof of the first statement uses `1 < d` once, to get `d ≠ 0`,
which `¬ 2 ∣ d` gives as well; it never uses `a < m`.  Only this comment was changed; the
statements and the proofs are as checked.)
-/
import Mathlib
import Pnq.OffordBad

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

/-! Lemmas for the proof of `card_badAt_le_choose_mul_choose`, in the namespace
`Pnq.TwoFactorsAux`. -/

namespace TwoFactorsAux

/-- a complex number `ω` with `ω ^ d = 1`, `d` odd, and imaginary part `0` is `1` -/
theorem eq_one_of_pow_eq_one_of_im_eq_zero {ω : ℂ} {d : ℕ} (hodd : ¬ 2 ∣ d) (hω : ω ^ d = 1)
    (him : ω.im = 0) : ω = 1 := by
  have hre : ω = (ω.re : ℂ) := by
    apply Complex.ext
    · rw [Complex.ofReal_re]
    · rw [Complex.ofReal_im, him]
  have h1 : ω.re ^ d = 1 := by
    rw [hre] at hω
    exact_mod_cast hω
  have hd : Odd d := Nat.odd_iff.mpr (by omega)
  have h2 : ω.re = 1 := by
    apply hd.strictMono_pow.injective
    change ω.re ^ d = 1 ^ d
    rw [one_pow]
    exact h1
  rw [hre, h2, Complex.ofReal_one]

/-- the powers of `eta d` depend only on the exponent modulo `d` -/
theorem eta_pow_mod {d : ℕ} (hd : d ≠ 0) (n : ℕ) :
    WholeAux.eta d ^ (n % d) = WholeAux.eta d ^ n := by
  have h := (WholeAux.eta_isPrimitiveRoot hd).pow_eq_one
  conv_rhs => rw [← Nat.mod_add_div n d]
  rw [pow_add, pow_mul, h, one_pow, mul_one]

/-- for an exponent `n` in the class of `x` modulo `d`, the number `eta d ^ n * (eta d ^ x)⁻¹`
is `1` -/
theorem val_eq_one {d : ℕ} (hd : d ≠ 0) {n x : ℕ} (h : n % d = x % d) :
    WholeAux.eta d ^ n * (WholeAux.eta d ^ x)⁻¹ = 1 := by
  rw [← eta_pow_mod hd n, h, eta_pow_mod hd x]
  exact mul_inv_cancel₀ (pow_ne_zero _ ((WholeAux.eta_isPrimitiveRoot hd).ne_zero hd))

/-- for odd `d` and an exponent `n` outside the class of `x` modulo `d`, the number
`eta d ^ n * (eta d ^ x)⁻¹` has a nonzero imaginary part -/
theorem val_im_ne_zero {d : ℕ} (hd : d ≠ 0) (hodd : ¬ 2 ∣ d) {n x : ℕ} (h : ¬ n % d = x % d) :
    (WholeAux.eta d ^ n * (WholeAux.eta d ^ x)⁻¹).im ≠ 0 := by
  intro him
  have hη := WholeAux.eta_isPrimitiveRoot hd
  have hx0 : WholeAux.eta d ^ x ≠ 0 := pow_ne_zero _ (hη.ne_zero hd)
  have hpow : (WholeAux.eta d ^ n * (WholeAux.eta d ^ x)⁻¹) ^ d = 1 := by
    rw [mul_pow, inv_pow, ← pow_mul, ← pow_mul, mul_comm n d, mul_comm x d, pow_mul, pow_mul,
      hη.pow_eq_one, one_pow, one_pow, inv_one, mul_one]
  have h1 := eq_one_of_pow_eq_one_of_im_eq_zero hodd hpow him
  have h2 : WholeAux.eta d ^ n = WholeAux.eta d ^ x := (mul_inv_eq_one₀ hx0).mp h1
  rw [← eta_pow_mod hd n, ← eta_pow_mod hd x] at h2
  have hpos : 0 < d := Nat.pos_of_ne_zero hd
  exact h (hη.pow_inj (Nat.mod_lt _ hpos) (Nat.mod_lt _ hpos) h2)

/-- a signing that is bad at `d ≠ 0` has signed sum `0` of the numbers
`eta d ^ e k * (eta d ^ x)⁻¹` -/
theorem sum_mul_eq_zero (e : ι → ℕ) {d : ℕ} (hd : d ≠ 0) (x : ℕ) (ε : ι → Bool)
    (hbad : BadAt e ε d) :
    ∑ k, (sg (ε k) : ℂ) * (WholeAux.eta d ^ e k * (WholeAux.eta d ^ x)⁻¹) = 0 := by
  have h0 := OffordBadAux.sum_eq_zero_of_badAt e ε hd hbad
  have h1 : ∑ k, (sg (ε k) : ℂ) * (WholeAux.eta d ^ e k * (WholeAux.eta d ^ x)⁻¹) =
      (∑ k, (sg (ε k) : ℂ) * WholeAux.eta d ^ e k) * (WholeAux.eta d ^ x)⁻¹ := by
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun k _ => (mul_assoc _ _ _).symm
  rw [h1, h0, zero_mul]

/-- real and imaginary parts of a signed sum of complex numbers that is `0` -/
theorem re_im_sum_eq_zero {κ : Type*} [Fintype κ] (c : κ → ℂ) (ε : κ → Bool)
    (h : ∑ k, (sg (ε k) : ℂ) * c k = 0) :
    ∑ k, (sg (ε k) : ℝ) * (c k).re = 0 ∧ ∑ k, (sg (ε k) : ℝ) * (c k).im = 0 := by
  have hre := congrArg Complex.re h
  have him := congrArg Complex.im h
  simp only [Complex.re_sum, Complex.im_sum, Complex.mul_re, Complex.mul_im, Complex.intCast_re,
    Complex.intCast_im, zero_mul, sub_zero, add_zero, Complex.zero_re, Complex.zero_im] at hre him
  exact ⟨hre, him⟩

/-- the count, for two types.  `φ s` are signs for the elements of `β`, `ψ s` signs for those of
`α`, and the two together determine `s ∈ S`.  If for each `s ∈ S` the signs `φ s` solve one real
equation with nonzero coefficients `b k`, and the sum of the signs `ψ s` is a number that `φ s`
fixes, then `S` has at most `C(|α|, ⌊|α|/2⌋) · C(|β|, ⌊|β|/2⌋)` elements. -/
theorem card_le_of_two {γ α β : Type*} [Fintype α] [Fintype β] (b r : β → ℝ)
    (hb : ∀ k, b k ≠ 0) (S : Finset γ) (φ : γ → β → Bool) (ψ : γ → α → Bool)
    (hinj : ∀ s ∈ S, ∀ s' ∈ S, φ s = φ s' → ψ s = ψ s' → s = s')
    (h1 : ∀ s ∈ S, ∑ k, (sg (φ s k) : ℝ) * b k = 0)
    (h2 : ∀ s ∈ S, ∑ k, (sg (ψ s k) : ℝ) * (1 : ℝ) = -∑ k, (sg (φ s k) : ℝ) * r k) :
    S.card ≤ (Fintype.card α).choose (Fintype.card α / 2) *
      (Fintype.card β).choose (Fintype.card β / 2) := by
  classical
  -- `G`: the signings of `β` that solve the equation;
  -- `F g`: the signings of `α` whose sum is the number that `g` fixes
  let G : Finset (β → Bool) := Finset.univ.filter fun g => ∑ k, (sg (g k) : ℝ) * b k = 0
  let F : (β → Bool) → Finset (α → Bool) := fun g =>
    Finset.univ.filter fun f => ∑ k, (sg (f k) : ℝ) * (1 : ℝ) = -∑ k, (sg (g k) : ℝ) * r k
  have hG : G.card ≤ (Fintype.card β).choose (Fintype.card β / 2) :=
    card_signedSum_eq_le_real b hb 0
  have hF : ∀ g, (F g).card ≤ (Fintype.card α).choose (Fintype.card α / 2) :=
    fun g => card_signedSum_eq_le_real (fun _ : α => (1 : ℝ)) (fun _ => one_ne_zero) _
  calc S.card ≤ (G.sigma F).card := by
        refine Finset.card_le_card_of_injOn
          (fun s => (⟨φ s, ψ s⟩ : Σ _ : β → Bool, α → Bool)) ?_ ?_
        · intro s hs
          rw [Finset.mem_coe, Finset.mem_sigma]
          exact ⟨Finset.mem_filter.mpr ⟨Finset.mem_univ _, h1 s hs⟩,
            Finset.mem_filter.mpr ⟨Finset.mem_univ _, h2 s hs⟩⟩
        · intro s hs s' hs' h
          simp only [Sigma.mk.injEq, heq_eq_eq] at h
          exact hinj s hs s' hs' h.1 h.2
    _ = ∑ g ∈ G, (F g).card := Finset.card_sigma _ _
    _ ≤ G.card • (Fintype.card α).choose (Fintype.card α / 2) :=
        Finset.sum_le_card_nsmul _ _ _ fun g _ => hF g
    _ = G.card * (Fintype.card α).choose (Fintype.card α / 2) := smul_eq_mul _ _
    _ ≤ (Fintype.card α).choose (Fintype.card α / 2) *
          (Fintype.card β).choose (Fintype.card β / 2) := by
        rw [mul_comm]
        exact Nat.mul_le_mul_left _ hG

/-- the count.  Complex numbers `c k` that are `1` on the elements with `p` and have a nonzero
imaginary part on the others: the signings of a set `S` on which the signed sum of the `c k` is `0`
number at most `C(a, ⌊a/2⌋) · C(b, ⌊b/2⌋)`, where `a` elements have `p` and `b` do not.  (The signs
off `p` solve one real equation with nonzero coefficients, the imaginary part; given them, the real
part fixes the sum of the signs on `p`.) -/
theorem card_le_of_split {κ : Type*} [Fintype κ] (p : κ → Prop) [DecidablePred p] (c : κ → ℂ)
    (hc1 : ∀ k, p k → c k = 1) (hc2 : ∀ k, ¬ p k → (c k).im ≠ 0) (S : Finset (κ → Bool))
    (hS : ∀ ε ∈ S, ∑ k, (sg (ε k) : ℂ) * c k = 0) :
    S.card ≤ (Fintype.card {k // p k}).choose (Fintype.card {k // p k} / 2) *
      (Fintype.card {k // ¬ p k}).choose (Fintype.card {k // ¬ p k} / 2) := by
  refine card_le_of_two (α := {k // p k}) (β := {k // ¬ p k}) (fun k => (c k).im)
    (fun k => (c k).re) (fun k => hc2 k k.property) S (fun ε k => ε k) (fun ε k => ε k) ?_ ?_ ?_
  · -- a signing is determined by its two restrictions
    intro ε _ ε' _ h h'
    funext k
    by_cases hk : p k
    · exact congrFun h' ⟨k, hk⟩
    · exact congrFun h ⟨k, hk⟩
  · -- the imaginary part
    intro ε hε
    obtain ⟨-, him⟩ := re_im_sum_eq_zero c ε (hS ε hε)
    have him' := Fintype.sum_subtype_add_sum_subtype p fun k => (sg (ε k) : ℝ) * (c k).im
    have him1 : ∑ k : {k // p k}, (sg (ε k) : ℝ) * (c k).im = 0 :=
      Finset.sum_eq_zero fun k _ => by rw [hc1 k k.property, Complex.one_im, mul_zero]
    rw [him, him1, zero_add] at him'
    exact him'
  · -- the real part
    intro ε hε
    obtain ⟨hre, -⟩ := re_im_sum_eq_zero c ε (hS ε hε)
    have hre' := Fintype.sum_subtype_add_sum_subtype p fun k => (sg (ε k) : ℝ) * (c k).re
    have hre1 : ∑ k : {k // p k}, (sg (ε k) : ℝ) * (c k).re =
        ∑ k : {k // p k}, (sg (ε k) : ℝ) * 1 :=
      Finset.sum_congr rfl fun k _ => by rw [hc1 k k.property, Complex.one_re]
    rw [hre, hre1] at hre'
    linarith

end TwoFactorsAux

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
  have hd0 : d ≠ 0 := Nat.ne_of_gt (Nat.lt_trans Nat.zero_lt_one hd)
  have key := TwoFactorsAux.card_le_of_split (fun k : ι => e k % d = x % d)
    (fun k => WholeAux.eta d ^ e k * (WholeAux.eta d ^ x)⁻¹)
    (fun k hk => TwoFactorsAux.val_eq_one hd0 hk)
    (fun k hk => TwoFactorsAux.val_im_ne_zero hd0 hodd hk)
    (Finset.univ.filter fun ε : ι → Bool => BadAt e ε d)
    (fun ε hε => TwoFactorsAux.sum_mul_eq_zero e hd0 x ε (Finset.mem_filter.mp hε).2)
  rw [Fintype.card_subtype_compl, Fintype.card_subtype] at key
  exact key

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
  have hd0 : d ≠ 0 := fun h => hodd (h ▸ dvd_zero 2)
  have key := TwoFactorsAux.card_le_of_split (fun k : ι => e k % d = x % d)
    (fun k => WholeAux.eta d ^ e k * (WholeAux.eta d ^ x)⁻¹)
    (fun k hk => TwoFactorsAux.val_eq_one hd0 hk)
    (fun k hk => TwoFactorsAux.val_im_ne_zero hd0 hodd hk)
    (Finset.univ.filter fun ε : ι → Bool => BadAt e ε d)
    (fun ε hε => TwoFactorsAux.sum_mul_eq_zero e hd0 x ε (Finset.mem_filter.mp hε).2)
  rw [Fintype.card_subtype_compl, Fintype.card_subtype] at key
  exact key

end Pnq
