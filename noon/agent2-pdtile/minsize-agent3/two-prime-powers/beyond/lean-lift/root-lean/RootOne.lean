/-
The order `1/√m` for the share of bad signings, third file: one divisor of `D*`.
For `d ∈ D*` (the divisors `d > 1` of `n` all of whose prime levels are live), with `d♭` its flat
pattern and `μ` as in `Pnq/SignDefs.lean`:  `(number of signings bad at d)^2 · m · 4^(μ(d♭) - 1) ≤
(μ(d♭) + 1) · 4^m`, that is, a share of at most `2 √(μ + 1) / (2^μ √m)`.
(Statement fixed on 28 November 2026, before any Lean proof of it.  `Dstar`, `flat` are from
`Pnq/SignAll.lean`.)
-/
import Mathlib
import Pnq.SignAll
import Pnq.RootBinom
import Pnq.RootPieces

open Finset

namespace Pnq

variable {ι : Type*} [Fintype ι]

namespace RootOneAux

/-- The arithmetic, in its cleanest form.  `b` bad signings, `m` elements, a largest piece of size
`s`, `c` its Erdős factor, `M + 1` the value of `μ` and `M + 2 + t` the number of pieces. -/
theorem core (b m s c M t : ℕ) (hm : m ≤ s * (M + 2 + t))
    (hsm : s ≤ m) (hb : b * 2 ^ (M + t) ≤ c * 2 ^ (m - s)) (hc : c ^ 2 * (s + 1) ≤ 4 ^ s) :
    b ^ 2 * m * 4 ^ M ≤ (M + 2) * 4 ^ m := by
  have h1 : (b * 2 ^ (M + t)) ^ 2 ≤ (c * 2 ^ (m - s)) ^ 2 := Nat.pow_le_pow_left hb 2
  have h22 : (4 : ℕ) = 2 ^ 2 := by norm_num
  have e1 : (b * 2 ^ (M + t)) ^ 2 = b ^ 2 * 4 ^ M * 4 ^ t := by
    rw [h22, ← pow_mul, ← pow_mul, mul_pow, ← pow_mul, mul_assoc, ← pow_add]
    congr 2
    ring
  have e2 : (c * 2 ^ (m - s)) ^ 2 = c ^ 2 * 4 ^ (m - s) := by
    rw [h22, ← pow_mul, mul_pow, ← pow_mul]
    congr 2
    exact mul_comm _ _
  have e3 : (4 : ℕ) ^ m = 4 ^ s * 4 ^ (m - s) := by
    rw [← pow_add]
    congr 1
    omega
  rw [e1, e2] at h1
  have ht : M + 2 + t ≤ (M + 2) * 4 ^ t := by
    have h4 : t + 1 ≤ 4 ^ t := Nat.lt_pow_self (by norm_num)
    calc M + 2 + t ≤ (M + 2) * (t + 1) := by nlinarith
      _ ≤ (M + 2) * 4 ^ t := Nat.mul_le_mul_left _ h4
  have h4t : 0 < 4 ^ t := by positivity
  refine Nat.le_of_mul_le_mul_right ?_ h4t
  generalize (4 : ℕ) ^ (m - s) = R at h1 e3
  calc b ^ 2 * m * 4 ^ M * 4 ^ t = (b ^ 2 * 4 ^ M * 4 ^ t) * m := by ring
    _ ≤ (b ^ 2 * 4 ^ M * 4 ^ t) * ((s + 1) * (M + 2 + t)) := by
        apply Nat.mul_le_mul_left
        calc m ≤ s * (M + 2 + t) := hm
          _ ≤ (s + 1) * (M + 2 + t) := Nat.mul_le_mul_right _ (Nat.le_succ s)
    _ = (b ^ 2 * 4 ^ M * 4 ^ t) * (s + 1) * (M + 2 + t) := by ring
    _ ≤ (c ^ 2 * R) * (s + 1) * (M + 2 + t) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ h1)
    _ = (c ^ 2 * (s + 1)) * R * (M + 2 + t) := by ring
    _ ≤ 4 ^ s * R * (M + 2 + t) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hc)
    _ = 4 ^ m * (M + 2 + t) := by rw [← e3]
    _ ≤ 4 ^ m * ((M + 2) * 4 ^ t) := Nat.mul_le_mul_left _ ht
    _ = (M + 2) * 4 ^ m * 4 ^ t := by ring

/-- The arithmetic, in the shape in which the pieces deliver it.  `p ≥ 2`, `K` occupied classes
modulo `p^(i-1)` with `(p - 1) r + 1 ≤ K`, and `μ = (p - 1) (r + 1)`. -/
theorem arith (b m s c K p r : ℕ) (hp : 2 ≤ p) (hsm : s ≤ m) (hm : m ≤ s * (K + p - 1))
    (hb : b * 2 ^ (K + p - 3) ≤ c * 2 ^ (m - s)) (hc : c ^ 2 * (s + 1) ≤ 4 ^ s)
    (hK : (p - 1) * r + 1 ≤ K) :
    b ^ 2 * m * 4 ^ ((p - 1) * (r + 1) - 1) ≤ ((p - 1) * (r + 1) + 1) * 4 ^ m := by
  obtain ⟨q, rfl⟩ : ∃ q, p = q + 2 := ⟨p - 2, by omega⟩
  have hq : q + 2 - 1 = q + 1 := by omega
  rw [hq] at hK ⊢
  obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_le hK
  have hM : (q + 1) * (r + 1) = ((q + 1) * r + q) + 1 := by ring
  rw [hM, Nat.add_sub_cancel]
  have hN1 : (q + 1) * r + 1 + t + (q + 2) - 1 = ((q + 1) * r + q) + 2 + t := by omega
  have hN3 : (q + 1) * r + 1 + t + (q + 2) - 3 = ((q + 1) * r + q) + t := by omega
  rw [hN1] at hm
  rw [hN3] at hb
  exact core b m s c ((q + 1) * r + q) t hm hsm hb hc

end RootOneAux

/-- **One divisor of `D*`.**  For `d ∈ D*`: the square of the number of signings that are bad at `d`,
times `m`, times `4^(μ(d♭) - 1)`, is at most `(μ(d♭) + 1) · 4^m`. -/
theorem card_badSet_sq_mul_le {e : ι → ℕ} {n d : ℕ} (hd : d ∈ AllAux.Dstar e n) :
    (badSet e d).card ^ 2 * Fintype.card ι * 4 ^ (μ (AllAux.flat e d) - 1) ≤
      (μ (AllAux.flat e d) + 1) * 4 ^ Fintype.card ι := by
  rcases isEmpty_or_nonempty ι with hι | hι
  · rw [Fintype.card_eq_zero, mul_zero, zero_mul]
    exact Nat.zero_le _
  obtain ⟨-, hd1, hl⟩ := AllAux.mem_Dstar.mp hd
  have hne : d.primeFactors.Nonempty := Nat.nonempty_primeFactors.mpr hd1
  obtain ⟨p, hp, hsup⟩ := Finset.exists_mem_eq_sup d.primeFactors hne
    (fun p => (p - 1) * rank e p (d.factorization p))
  rw [AllAux.mu_flat hd, hsup]
  have hpp := Nat.prime_of_mem_primeFactors hp
  have hd0 : d ≠ 0 := by omega
  have hi : 1 ≤ d.factorization p :=
    hpp.factorization_pos_of_dvd hd0 (Nat.dvd_of_mem_primeFactors hp)
  have hdec : p ^ d.factorization p * (d / p ^ d.factorization p) = d :=
    Nat.ordProj_mul_ordCompl_eq_self d p
  have hnd : ¬ p ∣ d / p ^ d.factorization p := Nat.not_dvd_ordCompl hpp hd0
  have hlive : live e p (d.factorization p) = true := hl p hp
  obtain ⟨s, hsm, hmN, hb⟩ := card_badSet_pieces e hpp hi hnd hlive
  rw [hdec] at hb
  have hK := rank_lt_card_image e hpp (d.factorization p - 1)
  have hrank : rank e p (d.factorization p) = rank e p (d.factorization p - 1) + 1 := by
    obtain ⟨j, hj⟩ : ∃ j, d.factorization p = j + 1 := ⟨d.factorization p - 1, by omega⟩
    rw [hj] at hlive ⊢
    rw [Nat.add_sub_cancel]
    exact PivotAux.rank_succ_of_live e p j hlive
  rw [hrank]
  exact RootOneAux.arith _ _ s _ _ p _ hpp.two_le hsm hmN hb (choose_half_sq_mul_le s) hK

end Pnq
