*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

# Audit of four Lean statements before their proofs: `badAt_congr`, `badAt_add_left_iff`, `badAt_mul_left_iff`, `card_exists_badAt_add_card_le_of_digit`, with the definition `flipDigit` — 30 November 2026, late evening

Audited: the STATEMENTS, not proofs (all four have `sorry`). Files as frozen: `Pnq/EvenShift.lean` (sha256 `754721a6…`),
`Pnq/EvenMul.lean` (`adeae4ed…`), `Pnq/EvenDigit.lean` (`5d93ad11…`); the three files of my copy have the hashes of
`SHA256-as-fixed`, and `PrintDigit.lean` run in my copy prints what `PrintDigit.skeleton.out` holds (`diff`: no line).
The comments at the head of the three files and the docstrings say what the statements say; I found no word in them
that the statements do not bear out.

## 0. Summary

**All four statements say what is meant, and my tests found all four true. I found nothing false, nothing vacuous
and nothing weaker than meant. The differences from the text are listed in §3; what is worth knowing is in §7.**

**1. `badAt_congr`.** For every finite `ι`, exponents `e`, `e'`, and `d`: if `e k % d = e' k % d` for every element,
then every signing is bad at d for e exactly when it is for e′. No hypothesis on d (d = 0: the hypothesis is e = e′).
What is meant, with the weakest hypothesis possible. Tests: 600,064 checks (family, d, e′), 14,620,832 signings
compared, d from 0 to 40 and up to 120: no failure; two false variants fail.

**2. `badAt_add_left_iff`.** For every `e`, `ε`, `c`, `d`: ε is bad at d for the exponents `c + e k` exactly when it
is for `e k`. No hypothesis at all; true also at d = 0. What is meant. Tests: 2,035,680 checks (family, d, c),
49,615,020 signings compared, c = 0..8 and up to 399: no failure; a false variant fails.

**3. `badAt_mul_left_iff`.** For `m ≥ 1`, `d ≥ 1`: ε is bad at d for the exponents `m * e k` exactly when it is bad at
`d / Nat.gcd d m` for `e k`. **`d / gcd d m` is the right order** (the order of ζ^m for ζ of order d; Mathlib's
`orderOf_pow'` has the same expression). What is meant. Tests: 2,378,976 checks (family, m, d) with m = 1..12, d =
1..40 and up to 120, 57,955,980 signings compared (892,670 checks with gcd > 1), and 45,000 more with m up to 128,
d up to 200: no failure. **The variants with `d` and with `d / m` in place of `d / gcd d m` fail** (154,771 and
784,577 checks). The excluded cases m = 0 and d = 0 hold too (267,408 checks; d = 0 also proved in a scratch file):
the two hypotheses are not needed, and cost nothing.

**4. `card_exists_badAt_add_card_le_of_digit`, with `flipDigit`.** For every finite `ι`, exponents `e`, numbers `j`,
`c` with `e k % 2^j = c` for every element, every `K` and every odd `n′`: **T1 + T2 ≤ 2·T3 + T4**, where
T1 = #{ε bad at some d ∣ 2^K·n′}, T2 = #{ε | ε bad at some d ∣ n′ and `flipDigit j e ε` bad at some d ∣ n′},
T3 = #{ε bad at some d ∣ n′}, T4 = #{ε | ε and `flipDigit j e ε` both bad at one d ∣ n′}. **`flipDigit j e ε` IS the
twist by binary digit j of the exponents** (proved in a scratch file: it negates exactly where `(e k).testBit j`;
`flipDigit 0 e = flipOdd e`; it is an involution). **The statement is the brief's inequality
|Bad on 2^K·n′| + |A ∩ χ_j A| ≤ 2|A| + |∪_e (A_e ∩ χ_j A_e)|**, and for j the lowest digit that is not the same for all
elements it is the text's bold sentence. Printed in full it is Corollary U⁻ with `flipOdd e` replaced by
`flipDigit j e` and the hypothesis added, byte for byte (§1). **At j = 0 it is Corollary U⁻ exactly** (both
directions checked in Lean; the direction "Corollary U⁻ gives the statement at j = 0" has no `sorryAx`). At j ≥ K
and at K = 0 it has no content (T1 = T3).
Tests, every signing, exact polynomial division, no exponent reduced: 282,003 cases (family with a digit j for which
the hypothesis holds; 21,478,683 signings) with n′ odd up to 45, K = 0..4, j = 0..5 (below K 221,933, at K 27,303,
above K 32,767), up to 10 elements: **no failure**. In every case the four numbers equal those of the proved
Corollary U⁻ for the exponents (e − c)/2^j and K − j (0 mismatches). **Attained with equality while the second term
exceeds the last: yes**, in 9,304 cases (6,916 of them with j ≥ 1; 9,280 with seven to ten elements; 9,269 on
n′ = 3, 9, 15 or 21); the second term exceeds the last in 13,378 cases.
False variants: **the twist at digit j + 1 fails** (455 cases); **the hypothesis `hc` dropped fails** (4 of 698,913
exhaustive, 58 of 24,105 random); **the twist at digit j − 1 does not fail and cannot** (under `hc` it is Corollary U:
weaker, true); the last term left out and the second term counted twice fail. **With n′ even: no failure** in 86,747
cases (and it follows on paper); the hypothesis `hn'` is not needed.

**Worth knowing before "proved in Lean" is believed** (§7): (1) the fourth certifies the inequality for any digit j
with `hc`; it names no "lowest digit that is not constant", and has nothing of the text's step 5, computations or
claim; (2) its new content is 1 ≤ j < K with digit j not constant and T2 > T4; elsewhere it is Corollary U⁻,
Corollary U or a triviality; (3) it is Corollary U⁻ for other exponents, so a proof should need only that and the
second and third statements (the first is for "an element of Z_n" and is not needed for the fourth); (4) `hc` is
needed, `hn'`, `hm`, `hd` are not; (5) the brief's variant "twist at digit j − 1" is not a false one; (6) "multiset on
Z_n" is still a reading: no statement here is about `ZMod n`.

## 1. The four as Lean has them (`D1_print.out`; with `pp.explicit`, and `pp.notation false` for the filters)

```
badAt_congr : ∀ {ι : Type u_1} [inst : Fintype ι] {e e' : ι → ℕ} {d : ℕ},
  (∀ (k : ι), e k % d = e' k % d) → ∀ (ε : ι → Bool), BadAt e ε d ↔ BadAt e' ε d
badAt_add_left_iff : ∀ {ι : Type u_1} [inst : Fintype ι] (e : ι → ℕ) (ε : ι → Bool) (c d : ℕ),
  BadAt (fun k => c + e k) ε d ↔ BadAt e ε d
badAt_mul_left_iff : ∀ {ι : Type u_1} [inst : Fintype ι] (e : ι → ℕ) (ε : ι → Bool) {m d : ℕ},
  0 < m → 0 < d → (BadAt (fun k => m * e k) ε d ↔ BadAt e ε (d / d.gcd m))
card_exists_badAt_add_card_le_of_digit : ∀ {ι : Type u_1} [inst : Fintype ι] (e : ι → ℕ) (j c : ℕ),
  (∀ (k : ι), e k % 2 ^ j = c) → ∀ (K : ℕ) {n' : ℕ}, ¬2 ∣ n' →
    {ε | ∃ d, d ∣ 2 ^ K * n' ∧ BadAt e ε d}.card +
        {ε | (∃ d, d ∣ n' ∧ BadAt e ε d) ∧ ∃ d, d ∣ n' ∧ BadAt e (flipDigit j e ε) d}.card ≤
      2 * {ε | ∃ d, d ∣ n' ∧ BadAt e ε d}.card + {ε | ∃ d, d ∣ n' ∧ BadAt e ε d ∧ BadAt e (flipDigit j e ε) d}.card
def flipDigit : {ι : Type u_1} → ℕ → (ι → ℕ) → (ι → Bool) → ι → Bool :=
  fun {ι} j e ε k => if e k / 2 ^ j % 2 = 1 then !ε k else ε k
```

With everything shown: all numbers are `Nat`; `%` is `Nat.instMod`, `/` is `Nat.instDiv`, `d.gcd m` is `Nat.gcd d m`
(d first), `2 ^ K * n'` is `(2 ^ K) * n'`, `e k / 2 ^ j % 2` is `((e k) / (2 ^ j)) % 2`, the test `… = 1` in
`flipDigit` is decided by `instDecidableEqNat` (it runs), `!ε k` is `(ε k).not`. In all four the one `Fintype ι`
instance `inst` is used on both sides. Axioms now: each of the four `[propext, sorryAx, Classical.choice, Quot.sound]`;
Corollary U⁻ (`card_exists_badAt_add_card_le`), which the fourth sharpens, has no `sorryAx`; `flipDigit` depends on
`propext` only.

**The fourth is Corollary U⁻ with the twist changed and the hypothesis added, and nothing else changed**, checked by
program (`D4_same.out`, `D4_Uminus.subst.txt`, `D4_digit.nohc.txt`): the full print of Corollary U⁻ (explicit, no
notation, binder types shown), with `@flipOdd ι e` replaced by `@flipDigit ι j e` (5 places) and `k` renamed `K`, is
byte for byte the full print of the fourth statement with its binders `(j c : Nat), (∀ (k : ι), e k % 2 ^ j = c) →`
taken out (`cmp`: identical). So the four filtered sets, their decidability instances (first, third, fourth:
`Classical.propDecidable` of the whole predicate; second: `instDecidableAnd` of two classical instances) and the
`Finset.univ` of `ι → Bool` (`Pi.instFintype` with the classical `DecidableEq ι`) are those of the statement audited
and proved this evening.

## 2. What each says, in plain words

Throughout: `ι` any finite type (empty allowed), one point for each element; `e : ι → ℕ` the exponents, any natural
numbers, reduced modulo nothing, repetitions allowed; `ε : ι → Bool` a signing (`true` is +); `BadAt e ε d`: the
cyclotomic polynomial Φ_d divides the signed mask Σ_k ±X^(e k) in ℤ[X], where Mathlib's Φ_0 is 1 (so **every signing
is bad at 0**; `badAt_zero`, proved in `D3_edge.lean`) and with no element the mask is 0 and the one signing is bad at
every d (`badAt_of_isEmpty`, proved there).

### 2.1 `badAt_congr` (exponents modulo d)

For all `ι`, all `e`, `e'` (implicit), all `d` (implicit, no hypothesis): if `e k % d = e' k % d` for every element
`k`, then for every signing `ε`: ε is bad at d for the exponents e exactly when it is bad at d for the exponents e'.
The same ε, the same d, the same indexing of the elements on both sides (no permutation of the elements).

- `d = 0`: in Lean `x % 0 = x`, so the hypothesis says `e = e'` (`congr_zero_hyp`, proved): true and empty.
- `d = 1`: the hypothesis always holds (`x % 1 = 0`); the statement then says that being bad at 1 does not depend on
  the exponents at all. True: bad at 1 is "the signs sum to 0" (`badAt_one_iff`, `badAt_congr_one`, proved in
  `D3_edge.lean` without `sorry`).
- `ι` empty: both sides hold.
- It has the weakest hypothesis one could ask (agreement modulo d itself, not modulo n): for d ∣ n it gives "bad at d
  depends only on the residues modulo n", and with `e' = fun k => e k % d` it gives the reduced form. This is the
  lemma for "an element of Z_n" out of an exponent, which the audit of Corollary U⁻ (its §8, 6) noted was not in
  the library.
- Against what is meant: no difference.

### 2.2 `badAt_add_left_iff` (shift)

For all `ι`, `e`, `ε`, `c`, `d` (all explicit, no hypothesis at all): ε is bad at d for the exponents `c + e k`
exactly when it is bad at d for the exponents `e k`. The number c is added on the LEFT (`c + e k`, a `fun`); a user
with `e k + c` must commute first.

- `d = 0`: both sides hold (Φ_0 = 1). `c = 0`: `0 + e k`, nothing. `ι` empty: both sides hold. `d = 1`: both sides
  are "the signs sum to 0".
- True for every d ≥ 1 because Φ_d does not vanish at 0. Against what is meant: no difference; no hypothesis on `d`
  is needed and none is asked.

### 2.3 `badAt_mul_left_iff` (multiples)

For all `ι`, `e`, `ε` (explicit), `m`, `d` (implicit) with `0 < m` and `0 < d`: ε is bad at d for the exponents
`m * e k` exactly when it is bad at `d / Nat.gcd d m` for the exponents `e k`. The division is exact (gcd d m divides
d), the gcd is positive.

- **`d / gcd d m` is the right order**: it is the order of ζ^m for ζ of order d. Mathlib writes the same thing the
  same way: `orderOf_pow' : n ≠ 0 → orderOf (x ^ n) = orderOf x / (orderOf x).gcd n`, and
  `ZMod.addOrderOf_coe : n ≠ 0 → addOrderOf ↑a = n / n.gcd a` (`D3_edge.out`). Lean's values for d = 12, m = 0..12:
  `[1, 12, 6, 4, 3, 12, 2, 12, 3, 4, 6, 12, 1]`.
- `m = 1`: `gcd d 1 = 1`, `d / 1 = d`, the exponents are `1 * e k`: nothing. `d = 1`: `1 / gcd 1 m = 1`: bad at 1 for
  m·e exactly when bad at 1 for e; true (signs sum to 0). `m` a multiple of `d`: the right side is "bad at 1".
  `ι` empty: both sides hold.
- **The two hypotheses are not needed for truth.** `d = 0` (any m, also m = 0): `0 / gcd 0 m = 0` in Lean and both
  sides hold (`badAt_mul_left_iff_zero`, proved in `D3_edge.lean`). `m = 0`, `d ≥ 1`: the left side is "Φ_d divides
  the constant Σ ±1", the right side is "bad at `d / gcd d 0 = d / d = 1`"; both are "the signs sum to 0"; held in
  every test (§4). They cost nothing either: the fourth statement needs m = 2^j ≥ 1 and d ∣ 2^K·n′ ≥ 1.
- Against what is meant: no difference.

### 2.4 `flipDigit` and `card_exists_badAt_add_card_le_of_digit` (Corollary U⁻ for the binary digit j)

`flipDigit j e ε` is the signing that has `!ε k` where `e k / 2 ^ j % 2 = 1` and `ε k` elsewhere; no `Fintype`
needed; it runs. **It is the twist by binary digit j of the exponents** (digit 0 the lowest), of the exponent AS
GIVEN: by definition; by Lean's evaluation (§6); and proved in `D2_fit.lean` without `sorry`:
`flipDigit j e ε k = if (e k).testBit j then !ε k else ε k` (the standard library's own bit test);
`flipDigit 0 e = flipOdd e`; `flipDigit j e (flipDigit j e ε) = ε` (so χ_j A = {ε | χ_j ε ∈ A}, as the second set
has it); for `c < 2 ^ j`: `flipDigit j (fun k => c + 2 ^ j * f k) = flipOdd f`.

The statement: for all `ι`, `e`, `j`, `c` (explicit), if **every exponent has remainder c modulo 2^j**
(`hc : ∀ k, e k % 2 ^ j = c`), then for all `K` (explicit) and all odd `n′` (implicit; `¬ 2 ∣ n'`, so n′ ≥ 1),
with

- T1 = the number of signings bad at some divisor of 2^K·n′,
- T2 = the number of signings ε such that ε is bad at some divisor of n′ AND `flipDigit j e ε` is bad at some divisor
  of n′ (the two divisors bound separately),
- T3 = the number of signings bad at some divisor of n′,
- T4 = the number of signings ε such that ε and `flipDigit j e ε` are both bad at ONE divisor of n′:

**T1 + T2 ≤ 2·T3 + T4**, in natural numbers. The same `e` everywhere, also inside `flipDigit`; `j` occurs only in
`hc` and in the twist; `c` occurs only in `hc`; `K` only in the first set. d = 0 cannot occur in any of the sets
(n′ ≠ 0).

- `ι` empty: one signing, in all four sets: 1 + 1 ≤ 2 + 1, for any `j`, `c`.
- `c ≥ 2^j`: forces `ι` empty (`isEmpty_of_hc`, proved). `c = 0`: all exponents divisible by 2^j. For a family with
  an element, `c` is `e k % 2^j` of any element and nothing more: the statement is "all exponents congruent modulo
  2^j" with the common residue named.
- **`j = 0`: it is Corollary U⁻, exactly.** `hc` reads `e k % 1 = c`, which is `c = 0` (for `ι` not empty); the twist
  is `flipOdd e`. Both directions are checked in Lean (`D2_fit.lean`): `U_minus_from_digit` gets Corollary U⁻ from
  the fourth statement with `j = 0`, `c = 0` (by `rw [flipDigit_zero]; exact`), and `digit_zero_from_U_minus` gets the
  fourth statement's conclusion at `j = 0` (for any `c`, without `hc`) from Corollary U⁻: **that one has no
  `sorryAx`** (`[propext, Classical.choice, Quot.sound]`), so the case j = 0 of the fourth statement is a theorem
  already. What is new is j ≥ 1.
- **`j ≥ K` (at and above K), and `K = 0`: no content.** Then T1 = T3 (all exponents are congruent modulo 2^j, a
  multiple of 2^K, so bad at 2^a·d′ with a ≤ K is bad at d′; in the tests T1 = T3 in every case with j ≥ K and
  n′ odd, §5), and the statement reads T2 ≤ T3 + T4, true because T2's set lies in T3's. For j ≥ K the digit j of
  an unreduced exponent is not a property of its residue modulo 2^K·n′, so T2 and T4 depend on the representatives;
  harmlessly.
- `j < K`: the content. Digit j of `e k` depends only on `e k` modulo 2^(j+1), which divides 2^K: every term then
  depends only on the exponents modulo 2^K·n′, reduced or not.
- Digit j the same for all elements (all congruent modulo 2^(j+1)): `flipDigit j e ε` is ε or its negation,
  T2 = T3 = T4, and the statement is Corollary U (T1 ≤ 2·T3) (announced in the brief; in the tests T2 > T4 never
  occurred with digit j constant).
- `n′ = 1`: one divisor, T2 = T4, the statement is Corollary U for n′ = 1.
- Exponents not reduced modulo anything: allowed, and for j < K it changes nothing (the bullet above); 36,469 of
  the tested cases have an exponent ≥ 2^K·n′ (§5).
- **On paper it is Corollary U⁻ for other exponents**: with `f k = e k / 2^j` (so `e k = c + 2^j·f k`), the four
  numbers for (e, digit j, K) are the four numbers for (f, parity, K − j), K − j cut off at 0. By the second and third
  statements `BadAt e ε d ↔ BadAt f ε (d / gcd d 2^j)`; for d ∣ n′ that is d, for d = 2^a·d′ it is 2^(a−j)·d′; and
  `flipDigit j e = flipOdd f`. My tests compared the two quadruples of numbers in every family with n′ odd
  (§5, "bridge"): no mismatch. So the second and third statements are the bridges that are needed; the first is not
  needed for the fourth (it is the lemma for "an element of Z_n").

## 3. The fourth against the text ("The inequality (my form)" of `even-argument.md`) and against the brief

The dictionary: L = n′, k = K; the text's A_e, for a divisor e of L, is the set of the signings bad at that divisor
(Lean's `d`; Lean's `e` is the exponents); A = the third set; χ = `flipDigit j e`;
A ∩ χA = the second set; ∪_e (A_e ∩ χA_e) = the fourth; the bad signings on Z_(2^k·L) = the first (bad for some
n-th root of unity = bad at some d ∣ n). **So the Lean statement is the brief's
|Bad on 2^K·n′| + |A ∩ χ_j A| ≤ 2|A| + |∪_e (A_e ∩ χ_j A_e)| for every j with all exponents congruent modulo 2^j, and
at j = the lowest digit that is not the same for all elements (for which `hc` holds, with c the common residue) it
is the text's bold sentence.** Every difference I see:

1. **Any digit j with `hc`, not "the lowest digit that is not the same for all"** (announced). `hc` holds exactly for
   the j up to that lowest digit j*; below j* the statement is Corollary U, at j* it is the text's. The Lean text
   has no corollary that picks j*; the user supplies `j`, `c` and `hc`.
2. **No hypothesis "not all congruent modulo 2^k".** If the elements are all congruent modulo 2^K, then j* ≥ K and the
   statement has no content (§2.4); the text says |Bad| = |A| there (its step 5), which is not in Lean.
3. **No subtraction**: T1 + T2 ≤ 2·T3 + T4 for |Bad| ≤ 2|A| − X(χ). The same in integers, since T4 ≤ T2 (T4's set
   lies in T2's; T4 > T2 in no family).
4. **Exponents in ℕ, not a multiset of Z_n; nothing reduced** (announced). The text's A_e is "bad at e for the
   multiset reduced modulo L"; Lean has the unreduced exponents; the same by the first statement. The text's digit is
   digit j of r_b = b modulo 2^k; Lean's is digit j of the natural number `e k`; the same for j < K.
5. **The digits are counted from 0** in Lean (`j = 0` is the parity); the text's pattern t_j is binary digit j − 1.
6. **`c` is an argument** (the text has none); `K` and `n′` are free and not tied to the exponents or to `j`.
7. **`hc` with `c ≥ 2^j`** holds only for `ι` empty (announced).
8. **Not in the Lean statement at all**: the equalities of the text's steps 1 to 3, step 5 ("if every digit's pattern
   is constant, |Bad(B)| = |V_1|"), and everything of "What is computed" and "The claim" (the values 8 and 12,
   1894192, 947100, the share 405901/524288).

Only 1 and 2 touch the content, and both only where the text says more than an inequality of this form can.

## 4. Are the first three true? Tests (`dg_t123.py`, `dg_extra.py`; exact integers; every signing of every family)

Φ_d by exact division of X^d − 1 by the Φ_t, t ∣ d, t < d; Φ_0 = 1 as in Mathlib. `BadAt`: remainder 0 on division
by the monic Φ_d in ℤ[X]. For speed the remainder of the signed mask is the signed sum of the remainders of its
monomials X^(e k), each got from X^0 by multiplying by X step by step, **the exponent never reduced** (so the first
statement is not assumed anywhere); compared with ONE long division of the whole signed mask on 3,840 (family,
signing, d) triples inside the runs: no mismatch. A "check" below is one (family, d, …) with all its 2^m signings
compared.

| run | families | signings | 1: checks (family, d, e′) | 2: checks (family, d, c) | 3: checks (family, m ≥ 1, d ≥ 1) | failures of 1, 2, 3 |
|---|---|---|---|---|---|---|
| exhaustive: every multiset of at most 4 exponents from 0..11; d = 0..40; m = 0..12; c = 0..8 and one of 9..399 (`t123_exh12.out`) | 1,820 | 25,089 | 220,220 | 746,200 | 873,600 | 0, 0, 0 |
| random, seed 5: 0 to 7 exponents below 2, 6, 12, 40, 200 or in progressions; d = 0..30 and six of 31..120; m = 0..12; c as above (`t123_rand5.out`) | 1,500 | 45,884 | 162,756 | 552,520 | 645,024 | 0, 0, 0 |
| random, seed 7: the same (`t123_rand7.out`) | 2,000 | 60,864 | 217,088 | 736,960 | 860,352 | 0, 0, 0 |
| **all three** (`totals.txt`) | 5,320 | 131,837 | 600,064 | 2,035,680 | 2,378,976 | 0, 0, 0 |

(A first exhaustive run on exponents 0..9, d ≤ 36, `t123_exh.out`, 1,001 families, is contained in the first line and
is not added; no failure in it.) In signings compared: 14,620,832 for the first statement, 49,615,020 for the second,
57,955,980 for the third.

- **First.** For each d the family e is compared with e % d, with e % d plus random multiples of d, and with e plus
  random multiples of d (for d = 0 with itself: the hypothesis allows nothing else). 5,320 checks at d = 0, 15,960 at
  d = 1, 578,784 at d ≥ 2. Also "as it will be used" (`extra.out`): exponents below 6n against their residues modulo n
  for every d ∣ n, n up to 120: 26,099 checks (799,914 signings), no failure.
- **Second.** 53,200 checks at d = 0, 1,982,480 at d ≥ 1; c = 0..8 and one of 9..399.
- **Third.** Of the 2,378,976 checks, 892,670 have gcd(d, m) > 1 (the others say nothing about the order), 198,248
  have m = 1, 63,840 have d = 1. With larger numbers (`extra.out`): m ∈ {13, 14, 15, 16, 18, 20, 24, 30, 32, 36, 45,
  60, 64, 100, 128}, d = 1..200: 45,000 checks (1,479,330 signings), no failure.
- **The excluded cases of the third hold too**: m = 0 with d ≥ 1: 198,248 checks, 0 failures; d = 0 with m ≥ 1:
  63,840 checks, 0 failures; m = 0 and d = 0: 5,320 checks, 0 failures (Lean's `0 / 0 = 0`). The first and second
  have no excluded case; at d = 0 they hold (above).

**False variants** (checks where the variant fails, of the checks made for it; all three runs):

- first, with e′ equal to e only modulo a proper divisor of d: fails in 19,600 of 177,628 (first: e = (0, 0),
  e′ = (2, 0), d = 3); only modulo d + 1: fails in 20,239 of 177,628 (first: e = (0, 0), e′ = (3, 0), d = 2);
- second, with c added to ONE element only: fails in 193,959 of 1,541,718 (first: e = (0, 0), c = 1, d = 2);
- **third, with `d` in place of `d / gcd d m`: fails in 154,771 of 2,378,976** (first: e = (0, 1), m = 2, d = 2);
- **third, with `d / m` in place of `d / gcd d m`: fails in 784,577 of 2,378,976** (first: e = (0), m = 2, d = 1:
  `1 / 2 = 0` and everything is bad at 0);
- third, with `gcd d m` in place of `d / gcd d m`: fails in 1,079,882 of 2,378,976.

So the test can fail, and the order `d / gcd d m` is told apart from its neighbours.

## 5. Is the fourth true? Tests (`dg_t4.py`, `dg_slow.py`; exact integers; every signing of every family)

The four numbers are counted from Boolean vectors over all 2^m signings (bad at d, for every d ∣ 2^K·n′, by the
remainders of §4; the twist is "exclusive or" of the signing's index with the mask of the elements whose exponent
has `e k / 2^j % 2 = 1`). A word-for-word counter (`dg_slow.py`: signings as tuples of Booleans, `flipDigit` as
defined, `BadAt` by one long division of the whole mask, the four sets as the Lean text has them) agrees with it on
263 families (8,312 signings; `slow.out`), among them the examples quoted below with at most nine elements. The
owner's four planted cases (`test_digit.py`) come out the same in my counter (`extra.out`): (156, 0, 78, 0) holds,
(156, 16, 78, 0) fails, (156, 8, 78, 0) fails, (156, 0, 78, 0) holds; the two that fail do not satisfy `hc`.
I wrote `dg_lib.py`, `dg_t123.py` and `dg_t4.py` before reading that test (`dg_extra.py`, `dg_slow.py`, the bridge
check and the variants "last term left out", "second term twice", after); unlike it, mine reduce no exponent.

A "case" is a family of exponents together with a digit j for which `hc` holds.

| run | cases | signings | failures | equality with T1 > 0 | T2 > T4 (of them j < K) | equality with T2 > T4 |
|---|---|---|---|---|---|---|
| exhaustive: EVERY multiset of at most msize exponents from 0..2^K·n′ − 1 (150,986 multisets), with every j = 0..5 for which all its exponents agree modulo 2^j; 21 triples (n′, K, msize), n′ ∈ {1, 3, 5, 7, 9, 15}, K ≤ 4 (`t4_exh.out`) | 207,003 | 2,248,686 | 0 | 60,908 | 6 (6) | 6 |
| built, seed 21: 7 to 10 elements on n′ = 3, 9, 15, 21; j = 0..4, K = 0..4, c < 2^j; e = c + 2^j·f, where some signing of f is bad at a ∣ n′ and its parity twist at another b ∣ n′ (so built in four families of five; the others have free extra elements) (`t4_built21.out`) | 15,000 | 9,323,136 | 0 | 9,799 | 12,780 (9,193) | 9,192 |
| random, seed 22: n′ ∈ {1, 3, 5, 7, 9, 15, 21, 25, 27, 35, 45}, K = 0..4, j = 0..4, c < 2^j, 0 to 10 elements; f below 2^(K−j)·n′, or unreduced, or few residues repeated, or cosets (`t4_rand22.out`) | 30,000 | 4,960,382 | 0 | 3,354 | 302 (66) | 53 |
| random, seed 23: the same (`t4_rand23.out`) | 30,000 | 4,946,479 | 0 | 3,405 | 290 (66) | 53 |
| **all runs with n′ odd** (`totals.txt`) | 282,003 | 21,478,683 | 0 | 77,466 | 13,378 (9,331) | 9,304 |
| **n′ EVEN**: random, seed 25, n′ ∈ {2, 4, 6, 8, 10, 12, 18, 20, 30}, K = 0..3 (20,000), and exhaustive, 16 triples (66,747) (`t4_even25.out`, `t4_exheven.out`) | 86,747 | 4,545,493 | 0 | 28,057 | 26,948 (23,380) | 21,154 |

The exhaustive triples (n′, K, msize): (1,0,6), (1,1,6), (1,2,6), (1,3,5), (1,4,4), (3,0,6), (3,1,6), (3,2,5), (3,3,4),
(3,4,3), (5,0,5), (5,1,5), (5,2,4), (5,3,3), (7,1,4), (7,2,3), (9,0,4), (9,1,4), (9,2,3), (15,1,3), (15,2,3).

Of the 282,003 cases with n′ odd: j below, at, above K: 221,933, 27,303, 32,767; j = 0, 1, 2, 3, 4, 5: 166,216, 51,843,
25,948, 19,289, 17,117, 1,590; K = 0..4: 14,595, 39,709, 110,823, 59,344, 57,532; c > 0 in 65,941; digit j not the
same for all elements in 198,367; some exponent ≥ 2^K·n′ (not reduced) in 36,469; 7, 8, 9, 10 elements: 6,907,
10,343, 7,155, 11,055.

- **True in every case.** Also: T4 > T2 in 0 cases; T1 ≠ T3 in 0 of the 60,070 cases with j ≥ K (no content there,
  §2.4); T2 > T4 in 0 cases where digit j is the same for all elements.
- **The bridge** (§2.4): for every one of the 282,003 cases the four numbers of (e, digit j, K, n′) equal the four
  numbers of (f = (e − c)/2^j, parity, K − j cut off at 0, n′): 0 mismatches. So in every tested case the statement
  is, number for number, the proved Corollary U⁻ for f.
- **The second term exceeds the last** in 13,378 cases: with 7, 8, 9, 10 elements in 683, 4,405, 2,069, 6,081; on
  n′ = 3, 9, 15, 21 in 4,016, 4,059, 2,855, 2,206; for j = 0, 1, 2, 3, 4 in 2,690, 2,669, 2,649, 2,723, 2,647. In
  the exhaustive run it happens 6 times only (all on n′ = 3, K = 1, j = 0; smallest (0, 0, 1, 1, 2, 5): 40 + 4 =
  2·22 + 0), in the built families almost always when j < K (9,193 of 10,779).
- **Equality while the second term exceeds the last: yes**, in 9,304 cases, 6,916 of them with j ≥ 1 (j = 1, 2, 3:
  2,308, 2,273, 2,335); with 7, 8, 9, 10 elements: 467, 3,104, 1,464, 4,245; on n′ = 3, 9, 15, 21: 2,857, 2,852, 2,041,
  1,519. There the statement gives the exact number of bad signings and Corollary U does not. Examples (the first
  four also by the word-for-word counter):
  - (28, 6, 52, 44, 36, 82, 60), j = 1 (c = 0), K = 2, n′ = 21: (T1, T2, T3, T4) = (36, 4, 20, 0): 36 + 4 = 2·20 + 0;
  - (59, 35, 59, 35, 51, 63, 55, 55), j = 2 (c = 3), K = 3, n′ = 9: (140, 16, 78, 0): 140 + 16 = 2·78 + 0;
  - (34, 138, 2, 234, 138, 130, 138, 122), j = 3 (c = 2), K = 4, n′ = 3: (140, 16, 78, 0);
  - (706, 122, 50, 226, 498, 226, 194, 1186, 706), j = 3 (c = 2), K = 4, n′ = 15, exponents not reduced:
    (120, 40, 80, 0): 120 + 40 = 2·80 + 0, where Corollary U allows 160;
  - (63, 299, 319, 95, 711, 83, 659, 607, 627, 51), j = 2 (c = 3), K = 4, n′ = 9, ten elements, not reduced:
    (536, 32, 284, 0): 536 + 32 = 2·284 + 0.

**False variants** (cases with n′ odd where the variant fails):

- **the twist at digit j + 1** (`hc` at j): fails in 455 of 282,003 (2 in the exhaustive run, 399 in the built one,
  33 and 21 in the random ones; all with j < K; first: (0, 2, 2, 3, 4, 4), j = 0, K = 1, n′ = 3: 44 + 4 > 2·22 + 0).
- **the twist at digit j − 1** (`hc` at j, j ≥ 1): fails in 0 of 115,787, and cannot fail: it is Corollary U (§7, 5);
  in every one of these cases the two twisted terms were both equal to T3.
- **`hc` dropped** (exponents NOT all congruent modulo 2^j, twist at digit j): fails in 4 of 698,913 in the
  exhaustive run (first: (0, 0, 2, 4, 4, 5), j = 2, K = 1, n′ = 3: 44 + 4 > 2·22 + 0) and in 58 of 24,105 random
  ones built for it (seed 24, `t4_nohc24.out`; 32 with j < K, 9 with j = K, 17 with j > K).
- the last term left out: fails in 21,344; the second term counted twice: fails in 30,655 (of 282,003 each).

**n′ even: true in every case tested** (86,747 cases, 4,545,493 signings; 54,223 of them with j < K, and here T2 > T4
is common: 26,948). On paper too: with n′ = 2^a·n″ the four numbers are those of f = (e − c)/2^j with the parity
twist on the modulus 2^(a−j)·n″ (a ≥ j) or n″ (a < j), which is Corollary U⁻ for an even or an odd modulus; the audit
of Corollary U⁻ found the even case true. The hypothesis `hn'` costs nothing and excludes nothing false. (In
`t4_even25.out` and `t4_exheven.out` the line "j>=K_but_T1!=T3 (should never be)" is not 0: that side check is for
n′ odd, where it is 0; with n′ even the first set sees more powers of two than K.)

## 6. Lean's own evaluation (`D2_fit.lean`, `D3_edge.lean`; outputs `D2_fit.out`, `D3_edge.out`; no `sorry` in either file)

- `flipDigit` by `#eval`, exponents (0, 1, 2, 3, 4, 5, 6, 7, 8, 1000001, 14, 12), all-`true` signing:
  j = 0: `[true, false, true, false, true, false, true, false, true, false, true, true]`;
  j = 1: `[true, true, false, false, true, true, false, false, true, true, false, true]`;
  j = 2: `[true, true, true, true, false, false, false, false, true, true, false, false]`;
  j = 3: `[true, true, true, true, true, true, true, true, false, true, false, false]`;
  j = 4, 20, 64: all `true` (no exponent has those digits; 1000001 < 2^20). Each line is what the binary digits
  give (1000001 ends in …000001; 14 = 1110, 12 = 1100). On a mixed signing, j = 0, 1, 2: as expected, and the line
  for j = 0 equals the line of `flipOdd`.
- Against the library's bit test: `flipDigit j (a) (true) ≠ !(a.testBit j)` for a = 0..199, j = 0..9: 0 disagreements;
  `flipDigit 0` against `flipOdd` for a = 0..199 and both signs: 0 disagreements. Three values by `decide`.
- Proved (axioms without `sorryAx`): `flipDigit_zero`, `flipDigit_apply_testBit`, `flipDigit_flipDigit`,
  `flipDigit_eq_flipOdd`, `flipDigit_lower` (under `hc`, a digit i < j twists by nothing or by the global negation),
  `isEmpty_of_hc`, `digit_zero_from_U_minus` (§2.4); and in `D3_edge.lean`: `badAt_zero`, `badAt_of_isEmpty`,
  `badAt_one_iff`, `badAt_congr_one`, `congr_zero_hyp`, `badAt_add_left_iff_zero`, `badAt_mul_left_iff_zero`.
  `U_minus_from_digit` carries `sorryAx` because the fourth statement does.
- Lean's arithmetic at the edges: `(7 % 0, 7 / 0, 0 / Nat.gcd 0 0, 7 % 1, 7 % 2 ^ 0, 13 / 2 ^ 2 % 2) = (7, 0, 0, 0, 0, 1)`;
  `0 / Nat.gcd 0 m = 0` for m = 0..12; `12 / m` for m = 0..12 is `[0, 12, 6, 4, 3, 2, 2, 1, 1, 1, 1, 1, 1]` (the false
  variant "d / m").
- `P` and `BadAt` cannot be evaluated (noncomputable polynomial), so the four cardinalities cannot be evaluated in
  Lean; they are counted outside (§5).

## 7. Worth knowing before "proved in Lean" is believed of them

1. **What a Lean proof of the fourth will certify**: the inequality T1 + T2 ≤ 2·T3 + T4 for every digit j such that
   all exponents are congruent modulo 2^j. That contains the text's bold sentence (take j the lowest digit that is
   not the same for all), in exponents. It does not contain: a statement that names that lowest digit; the text's
   "|Bad| = |A| if every digit's pattern is constant"; anything of "What is computed" or "The claim".
2. **Where the fourth has no content beyond Corollary U⁻, Corollary U or a triviality**: j = 0 (it IS Corollary U⁻,
   already a theorem: `digit_zero_from_U_minus`); j ≥ K or K = 0 (T1 = T3, the statement is T2 ≤ T3 + T4); digit j
   the same for all elements (T2 = T3 = T4: Corollary U); n′ = 1 (T2 = T4); `ι` empty. The new content is:
   1 ≤ j < K, digit j not constant, n′ with two or more divisors, T2 > T4.
3. **It is Corollary U⁻ in other exponents** (f = e / 2^j, K − j): number for number in every tested family with
   n′ odd (§5). So its truth rests on Corollary U⁻ (proved) and on the second and third statements; a proof that
   goes another way would be a surprise worth a look.
4. **The hypothesis `hc` is needed** (without it the inequality fails, also for j ≥ K; §5), **`hn'` is not** (n′ even:
   no failure, §5), **and `hm`, `hd` of the third statement are not** (§2.3, §4). None of the three unneeded
   hypotheses costs anything in the use that is planned.
5. **The brief's false variant "the twist at digit j − 1" is not false.** Under `hc` every digit below j is the same
   for all elements, the twist is the identity or the global negation (`flipDigit_lower`, proved), T2 = T3 = T4, and
   the variant is Corollary U: weaker than the statement, true. It never failed and cannot. The variant that IS false
   is the twist at digit j + 1 (or, the same thing seen from above, `hc` asked only modulo 2^(j−1)).
6. **Forms.** The shift has `c + e k` and the multiple has `m * e k` (number on the left), `d / Nat.gcd d m` has `d`
   first: these fit `Nat.mod_add_div` (`e k % 2^j + 2^j * (e k / 2^j) = e k`) as they stand. In `badAt_congr` `e`,
   `e'`, `d` are implicit and are read off the hypothesis; in `badAt_mul_left_iff` `m` and `d` are implicit and are
   read off `hm`, `hd`.
7. **"Multiset on Z_n" is still a reading** of the fourth statement; with the first statement in the library the
   passage (exponents ↦ residues modulo n) is now one lemma away, but no statement here is about `ZMod n`.
8. **After the proofs**: `#print axioms` of the four should show no `sorryAx`; `PrintDigit.lean` should print what
   `PrintDigit.skeleton.out` holds; the three files should differ from the frozen ones in the proofs only (and in
   lemmas added before the statements); `flipDigit` should be untouched.
9. **Reach of my tests**: up to 10 elements; n′ ≤ 45 (odd), 2^K·n′ ≤ 720; K ≤ 4, j ≤ 5; exponents up to 9000; for the
   first three d ≤ 200, m ≤ 128. Small cases only: they would have caught a wrong digit, a wrong quantifier, a wrong
   order `d / gcd d m` or a wrong definition (the false variants fail), not a failure that begins at large sizes.
   The tests of the fourth do not assume the first three (no exponent is reduced anywhere in my programs).

## 8. Files

In `digit-audit/`: `dg_lib.py` (Φ_d, `BadAt`, the four numbers), `dg_t123.py` (first three), `dg_t4.py` (fourth),
`dg_extra.py`, `dg_slow.py` (word-for-word counter), `dg_totals.py`; outputs `t123_exh.out`, `t123_exh12.out`,
`t123_rand5.out`, `t123_rand7.out`, `t4_exh.out`, `t4_built21.out`, `t4_rand22.out`, `t4_rand23.out`, `t4_nohc24.out`,
`t4_even25.out`, `t4_exheven.out`, `extra.out`, `slow.out`, `totals.txt` (and `totals_s4.txt`, an extract of it), `t123_runs.log`, `runs2.log`; Lean outputs
`D1_print.out`, `D2_fit.out`, `D3_edge.out`, `D4_same.out` (+ `D4_Uminus.txt`, `D4_digit.txt`, `D4_Uminus.subst.txt`,
`D4_digit.flat.txt`, `D4_digit.nohc.txt`), `PrintDigit.copy.out`. `first-runs/`: the first, smaller runs of
`dg_t4.py`, made before the bridge check and two variants were added to it; no failure in them; not counted here.
In `digit-audit-copy/` (scratch, top folder): `D1_print.lean`, `D2_fit.lean`, `D3_edge.lean`, `D4_same.lean`.
Nothing else was changed; nothing under `.lake` was touched; no network; nothing is left running.

Notes on the rules, all mine: the test runs were chained in a background shell, one Python process after another,
while Lean jobs ran beside them (one Lean process and one Python process at a time); `dg_t4.py` was edited twice by
a few lines of Python given to the interpreter on standard input (through `cap2g.sh`); three short trials (a tiny
range of `dg_t123.py`, 200 and 300 built families of `dg_t4.py`) were printed to the screen only and are not counted;
`D2_fit.lean` and `D3_edge.lean` were run more than once until my own lemmas in them compiled (the outputs kept are
the last). I wrote no file in `/tmp`; the tool that runs my background commands keeps its own task logs there.
