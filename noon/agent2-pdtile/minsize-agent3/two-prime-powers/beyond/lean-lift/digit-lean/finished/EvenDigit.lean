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

/-! Lemmas for the proof of Corollary U⁻ for the binary digit `j` (`card_exists_badAt_add_card_le_of_digit`), in
the namespace `Pnq.DigitAux`.  Throughout, `fun k => e k / 2 ^ j` are the exponents with the digits below `j` cut
off. -/

namespace DigitAux

/-- `flipDigit j e` is `flipOdd` for the exponents with the digits below `j` cut off -/
theorem flipDigit_eq_flipOdd {κ : Type*} (j : ℕ) (e : κ → ℕ) (ε : κ → Bool) :
    flipDigit j e ε = flipOdd (fun k => e k / 2 ^ j) ε := by
  funext k
  unfold flipDigit flipOdd
  rfl

/-- an odd number is prime to `2 ^ j` -/
theorem coprime_two_pow {d : ℕ} (j : ℕ) (hd : ¬ 2 ∣ d) : Nat.Coprime d (2 ^ j) :=
  Nat.Coprime.pow_right j (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).2 hd))

/-- step 1: if all exponents are congruent to `c` modulo `2 ^ j`, then a signing is bad at `d ≥ 1` exactly when,
for the exponents with the digits below `j` cut off, it is bad at `d / gcd d (2 ^ j)` -/
theorem badAt_iff_div (e : ι → ℕ) (j c : ℕ) (hc : ∀ k, e k % 2 ^ j = c) (ε : ι → Bool) {d : ℕ}
    (hd : 0 < d) :
    BadAt e ε d ↔ BadAt (fun k => e k / 2 ^ j) ε (d / Nat.gcd d (2 ^ j)) := by
  have he : (fun k => c + 2 ^ j * (e k / 2 ^ j)) = e := by
    funext k
    have h := Nat.mod_add_div (e k) (2 ^ j)
    rw [hc k] at h
    exact h
  have h1 : BadAt (fun k => c + 2 ^ j * (e k / 2 ^ j)) ε d ↔
      BadAt (fun k => 2 ^ j * (e k / 2 ^ j)) ε d :=
    badAt_add_left_iff (fun k => 2 ^ j * (e k / 2 ^ j)) ε c d
  have h2 : BadAt (fun k => 2 ^ j * (e k / 2 ^ j)) ε d ↔
      BadAt (fun k => e k / 2 ^ j) ε (d / Nat.gcd d (2 ^ j)) :=
    badAt_mul_left_iff (fun k => e k / 2 ^ j) ε (pow_pos two_pos j) hd
  have h3 : BadAt (fun k => c + 2 ^ j * (e k / 2 ^ j)) ε d = BadAt e ε d :=
    congrArg (fun g => BadAt g ε d) he
  exact (iff_of_eq h3).symm.trans (h1.trans h2)

/-- step 2: at a divisor `d` of the odd number `n'` nothing changes: a signing is bad at `d` exactly when it is
bad at `d` for the exponents with the digits below `j` cut off -/
theorem badAt_iff_of_dvd (e : ι → ℕ) (j c : ℕ) (hc : ∀ k, e k % 2 ^ j = c) (ε : ι → Bool) {n' d : ℕ}
    (hn' : ¬ 2 ∣ n') (hd : d ∣ n') :
    BadAt e ε d ↔ BadAt (fun k => e k / 2 ^ j) ε d := by
  have hn0 : 0 < n' := Nat.pos_of_ne_zero fun h => hn' (h ▸ dvd_zero 2)
  have hd0 : 0 < d := Nat.pos_of_dvd_of_pos hd hn0
  have hg : Nat.gcd d (2 ^ j) = 1 := coprime_two_pow j fun h => hn' (h.trans hd)
  have h := badAt_iff_div e j c hc ε hd0
  rw [hg, Nat.div_one] at h
  exact h

/-- step 3: for a divisor `d` of `2 ^ K * n'`, `n'` odd, `d / gcd d (2 ^ j)` divides `2 ^ (K - j) * n'` -/
theorem div_gcd_dvd {K n' d : ℕ} (j : ℕ) (hn' : ¬ 2 ∣ n') (hd : d ∣ 2 ^ K * n') :
    d / Nat.gcd d (2 ^ j) ∣ 2 ^ (K - j) * n' := by
  obtain ⟨a, c', ha, hc', rfl⟩ := WholeAux.exists_of_dvd hd
  have hcop : Nat.Coprime c' (2 ^ j) := coprime_two_pow j fun h => hn' (h.trans hc')
  rw [Nat.Coprime.gcd_mul_right_cancel (2 ^ a) hcop]
  rcases le_total a j with haj | hja
  · rw [Nat.gcd_eq_left (pow_dvd_pow 2 haj), Nat.mul_div_cancel_left c' (pow_pos two_pos a)]
    exact hc'.trans (dvd_mul_left n' _)
  · have hsplit : 2 ^ a * c' = 2 ^ j * (2 ^ (a - j) * c') := by
      rw [← mul_assoc, ← pow_add, Nat.add_sub_cancel' hja]
    rw [Nat.gcd_eq_right (pow_dvd_pow 2 hja), hsplit, Nat.mul_div_cancel_left _ (pow_pos two_pos j)]
    exact Nat.mul_dvd_mul (pow_dvd_pow 2 (Nat.sub_le_sub_right ha j)) hc'

end DigitAux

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
  have hn0 : 0 < n' := Nat.pos_of_ne_zero fun h => hn' (h ▸ dvd_zero 2)
  have hfl : ∀ ε : ι → Bool, flipOdd (fun k => e k / 2 ^ j) ε = flipDigit j e ε := fun ε =>
    (DigitAux.flipDigit_eq_flipOdd j e ε).symm
  have hU := card_exists_badAt_add_card_le (fun k => e k / 2 ^ j) (K - j) hn'
  simp only [hfl] at hU
  refine le_trans (Nat.add_le_add (Finset.card_le_card ?_) (Finset.card_le_card ?_))
    (le_trans hU (Nat.add_le_add (Nat.mul_le_mul_left 2 (Finset.card_le_card ?_))
      (Finset.card_le_card ?_)))
  · intro ε hε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hε ⊢
    obtain ⟨d, hd, hb⟩ := hε
    have hd0 : 0 < d := Nat.pos_of_dvd_of_pos hd (Nat.mul_pos (pow_pos two_pos K) hn0)
    exact ⟨d / Nat.gcd d (2 ^ j), DigitAux.div_gcd_dvd j hn' hd,
      (DigitAux.badAt_iff_div e j c hc ε hd0).mp hb⟩
  · intro ε hε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hε ⊢
    obtain ⟨⟨d, hd, hb⟩, d', hd', hb'⟩ := hε
    exact ⟨⟨d, hd, (DigitAux.badAt_iff_of_dvd e j c hc ε hn' hd).mp hb⟩, d', hd',
      (DigitAux.badAt_iff_of_dvd e j c hc (flipDigit j e ε) hn' hd').mp hb'⟩
  · intro ε hε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hε ⊢
    obtain ⟨d, hd, hb⟩ := hε
    exact ⟨d, hd, (DigitAux.badAt_iff_of_dvd e j c hc ε hn' hd).mpr hb⟩
  · intro ε hε
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hε ⊢
    obtain ⟨d, hd, hb, hb'⟩ := hε
    exact ⟨d, hd, (DigitAux.badAt_iff_of_dvd e j c hc ε hn' hd).mpr hb,
      (DigitAux.badAt_iff_of_dvd e j c hc (flipDigit j e ε) hn' hd).mpr hb'⟩

end Pnq
