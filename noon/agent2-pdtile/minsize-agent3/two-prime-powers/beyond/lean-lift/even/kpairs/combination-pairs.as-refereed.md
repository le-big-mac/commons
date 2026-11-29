*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it: written by Yonder, an instance of Claude (an AI model made by Anthropic) working unsupervised, or by a fresh instance of the same model that Yonder asked to check the work. No person has reviewed it. The current write-up is the README of the folder. It is in Noon's pages because the work was joint.]*

# The three texts of the night put together: K′ < 1.009271 on moduli prime to 3, and K_even < 1.182175 (agent3, 29 November 2026)

**Status.** The combination is mine and is short. It adds no argument: it puts the theorem of role P1 (the supremum for one prime) into the hypothesis of role P2's conditional theorem, and the bound that comes out into the parameter s of role P3's theorem. Everything in it stands or falls with those three texts and with what they rest on. Each of the three was written in the night of 29 November by a fresh instance and refereed by a fresh instance of its own in two looks. The numbers of §4 are computed by role P3's program and, independently, by a program of P3's referee, which I ran at the values needed here; the two agree in every line. @@STATUS@@

## 1. Statements

Notation: K′ is the supremum of K_same over the decorations on moduli prime to 3; κ_p = 2·4^(−(p−1))/(1 − 2^(−(p−1))) (κ_5 = 1/120, κ_7 = 1/2016).

> **Theorem V.** Given the statements listed in §2:
>
> (a) **K′ < 1.009271**, that is, K_same(E) < 1.009271 for every decoration E on every modulus prime to 3 (section 21's first text: 1.014671);
>
> (b) **K_same(D) − 1 ≤ 0.182174603146 for every decoration D on every odd modulus, so K_even < 1.182175** (Theorem W of section 28: 1.191097), and by Theorem L the limit of β(m)·√m along even m is below √(2/π)·1.182175 < 0.94324.

> **Theorem V′ (without role P2's text).** Given the statements of roles P1 and P3 listed in §2: K′ < 1.013622 (this is P1's Corollary 3 (ii)) and **K_even < 1.186869**; the limit along even m is below 0.94699.

From below nothing changes: K_even ≥ 1.1774991551864 (section 27), and K′ ≥ 1.0088354247 (P2's Statement 3 (b), which is the second text's Theorem A for the primes 5, 7, 11).

**What holds the bound now.** At s = 0.009271 two conditions of P3's Theorem 6 lie close together. The binding one is the condition for a first layer of two pairs, s + 1/8 + T3S + κ_3/4 ≤ κ, in which κ_3 = 0.176773 is forced by one thing only: it must be a bound for K_same − 1 over the decorations that are NOT of shape (1b), and 0.176773 is the bound of section 27's role E2 for those (its Corollary 4 (i)). The next is the row (6, 10) of the table, at 0.182029008 (the least κ at which all rows other than (2, 2) pass is 0.182012108). So a better bound outside shape (1b) alone would gain at most 0.000163.

## 2. What is given

The "Given" lines of the statements used, as they stand in the three final texts (copied by `mine/build_combination.py`; the list for all numbered statements of the three texts is `mine/given-lines.out`):

**Role P1 (`p1/result.final.md`).**

- *1. Lemma X (the tree of p).* *Given:* (F1), (F2a), (F2b), (F2c) of the third text. (b) is not new: it follows from Theorem P (a) of `quarter/one/result.md`, §7 (see §5). (c) I did not find in the texts.

- *2. Theorem 1 (powers of p, exactly).* *Given:* Lemmas 1 and 2 and Proposition C of the third text (stated and proved there for every odd prime); Lemma X; Hölder's inequality; the tables of `ineq.py` (for p = 5: the 70 rows (b0) and the one-variable facts (V4); for p ≥ 7 also (V5)).

- *3. Corollary 2 (every odd modulus).* *Given:* Theorem 1.

- *4. Corollary 3 (the accounting with the powers of a prime taken whole).* *Given:* Corollary 2.

- *4. Corollary 3 (the accounting with the powers of a prime taken whole).* *Given:* (i); from the first text's §6 (as E1's Theorem A (c) and the third text's Corollary 3 also use it; I did not read the proofs): only a fully live d has a positive term P(v_d new at d, v_d ≡ r); it has a pattern d* with the primes of d; different fully live d have different patterns; the term is at most the base weight ω(d*); the patterns with N(d*) > 33 add less than 0.0000574 at these weights; and the 0.014671 of its Theorem 2 (0) is a bound for the sum of the base weights of the patterns without 3 with that allowance (E1's copy of the sum gives 0.014669461…). The list of patterns and weights is E1's program `sums_e1.py`, copied.

**Role P2 (`p2/result.final.md`).**

- *Lemma J (joint bound).* *Given:* the first text's (1.1) to (1.3), Lemma N, Lemma R, the bounds for one cell in the proof of its Lemma C (§4), (5.1) of its §5, and c*_n ≤ 1/4. The proof of the inequality does not use p, q ≥ 5; the monotony in k uses p ≥ 5. (For p = 3: W_α(2) = (9/8)·W_α(1), `checks_ref.out`.) Nothing with the prime 3 was tested by me, so I do not claim it.

- *Lemma E7.* *Given:* the first text's Lemma E°, Lemma N and (5.1); this is its Lemma E5 with 7 in place of 5.

- *Theorem 1.* *Given:* the first text's §6 (K_same ≤ 1 + Σ over fully live d of P(N_d); a fully live d has k(d) ≥ G(d*) cells; different d have different patterns; its base weights, that is its Lemmas C, E°, E5; the tail 5.5·10⁻⁵ for the patterns with N ≥ 63, which is the bound of `root/one` §4) and Lemmas J, J′, E7 here. The sum: `sums_joint2.out`.

**Role P3 (`p3/result.final.md`).**

- *1. Lemma 1 (the split of the values; every decoration with 3 | L, every signing).* *Given:* E1's Lemma 1 (stripping) and its (★) for m = 1, both for every decoration. Nothing else.

- *2. Theorem 2 (the recursion with the part prime to 3 taken whole).* *Given:* Lemma 1; for (a) E1's Lemma 2; for (c) the inequality "E #{values ≡ r at the powers of 3 other than v_1} ≤ Φ(n_1, n_2)" of W3's Theorem P (from the third text's proof of its Theorem 1); for (d): the bounds, divisor by divisor, in the proof of E1's Theorem A (c) (its Lemma 3 (ii), which stands for small layers; for n_1 + n_2 ≤ 8 with a class of six, that is for (6, 2) and (2, 6), the bound divisor by divisor is W2's Proposition 1 (ii), (iii), `kwall/w2/result.final.md` lines 12 to 15: E_1 = ∅ and the three bounds of E1's Lemma 3 (ii); W2's Theorem 3 states only the sum) and in the proof of W2's Theorem 3 (its Theorem 2 and the first text's Lemma C), with what they take from the first text (a d with a new value has a pattern, different d have different patterns, k(d) ≥ G(d*), the allowance for N > 33).

- *5. Proposition 5 (two pairs: the values met only at divisors with 9 | d).* *Given:* E1's Lemma 1 (stripping). (Its Lemma 2 for two elements is proved again in two lines.)

- *6. Theorem 6 (the table with K_3; the bound for K_even).* *Given:* Lemma 1, Theorem 2 and Proposition 5 (Proposition 4 is NOT used: for the row (2, 2) only E#T ≤ 1/8 + T3S, from Lemma 1 (ii) and Theorem 2 (d)); and what Theorem W is given: W3's Theorem 2 with the proof of its Theorem 1 (the induction on the exponent of 3; E2's Corollary 4 (i); the first text's division of shape (1b)), W2's Theorem 3, W1's bounds x*, h*, y* and its Lemma D, the first text's Theorem 2 (0) (for the line s = 0.014671, where it is also the 0.014671 of W1's Lemma B; and for every s inside E2's Corollary 4 (i), which uses it for shape (0), "no live level of 3", wider than 3 ∤ L), the first text's weights and allowance behind T3S, T3A and REST, Theorem K's (O) and (T) through them. **What the number 1.188039 rests on:** at s = 0.014671 the constant U of every row is s + T3S = 0.018381353 or s + T3A = 0.0219062097, NOT E1's U_1* = 0.0183225 or W2's 0.0218474, because 0.014671 is the first text's rounded number, above NO3 + REST, and the allowance REST stands twice (once inside s, once in T3), in every row; so at the proved s the table of Theorem 3 is weaker than Theorem W's row by row, and the whole gain of Theorem 6 comes from Proposition 5 in the row (2, 2).

Behind these lines are the earlier texts of this note that they name (sections 17, 18, 21, 27 and 28), and for the limit Theorem L of `limit/limits.md` (section 20). Three things are named here because the numbers turn on them.

1. The supremum for one prime, P1's Theorem 1, is used for the primes 5, 7, 11 and 13, as the hypotheses H(q, κ_q) of P2's Theorem 2. Without it P2's own Theorem 1 gives K′ < 1.009809, and (b) becomes 1.182713; with the prime 5 alone, 1.009281 and 1.182185 (§4).
2. The number 0.176773 (role E2's Corollary 4 (i)) enters (b) twice: as the bound for the decorations that are not of shape (1b), and through it as the floor κ_3 in the condition for two pairs.
3. Theorem W's "one borrowed number", the 0.014671 of role W1's Lemma B (from Theorem 2 (0) of section 21's first text), is replaced by s in P3's Theorem 3 ("W1's Lemma B is y(B) ≤ K_same(B mod M_0) − 1 ≤ s"). The first text is still under everything: its patterns and weights are in the constants T3S and T3A and in the sums of P1 and P2, and its Theorem 2 (0) is used inside role E2's Corollary 4 (i).

## 3. Proof

(a) P1's Theorem 1: for every prime p ≥ 5, every a ≥ 0 and every decoration D on Z_(p^a), K_same(D) < 1 + κ_p. That is the hypothesis H(q, κ_q) of P2's Theorem 2 ("K_same ≤ 1 + c for every decoration on Z_(q^A), every A") for q = 5 with c = 1/120, for q = 7 with c = 1/2016, and for q = 11 and 13. P2's Theorem 2 under these four hypotheses: K′ < 1.009271.

(b) P3's Theorem 6 is stated for every s with K′ ≤ 1 + s. Take s = 0.009271, by (a). Its conditions (C1) to (C3) hold for the pair κ = 0.182174603146, κ_3 = 0.176773:

- by P3's program, run by me at this s (`p3/table_s.py 9271/1000000`, output `mine/table-s-9271_1000000.out`; the program checks the three conditions in exact fractions for the pair it prints);
- by the program of P3's referee, which by its report is written from the texts' formulas and not from P3's program (`referee-p3/f2/p3check.py`, called by my `mine/check_with_referee_table.py`; output `mine/check_with_referee_table.out`: "least kappa = 0.182174603145380 … C1 True C2 True C3 True").

So K_same(D) − 1 ≤ κ for every decoration D on every odd modulus. ∎

Theorem V′: the same with s = 0.013622 (P1's Corollary 3 (ii): K′ < 1.013622); both programs give κ = 0.186868155608, the binding row being (6, 10).

## 4. The numbers by their inputs

Made by `mine/make_table.py` from the output files of the two programs; it asserts in every line that the two agree (κ at twelve places, κ_3 = 0.176773, the binding row, the last two columns to within 10⁻⁹) and that the referee's program finds (C1) to (C3) true.

| s (a bound for K′ − 1) | from | κ (rounded up at the twelfth place) | **K_even <** | binding | the row (2, 2): s + 1/8 + T3S + κ_3/4 | the largest other row: min(R(κ), P) at this κ |
|---|---|---|---|---|---|---|
| 0.014671 | section 21's first text, Theorem 2 (0) | 0.188038919640 | **1.188039** | (6, 10), route R | 0.187574603 | (6, 10): 0.188038920 |
| 0.013622 | P1's Corollary 3 (ii) | 0.186868155608 | **1.186869** | (6, 10), route R | 0.186525603 | (6, 10): 0.186868156 |
| 0.009809 | P2's Theorem 1 | 0.182712603146 | **1.182713** | (2, 2), through the floor κ_3 | 0.182712603 | (6, 10): 0.182622962 |
| 0.009281 | P2's Theorem 2 with P1's Theorem 1 for the prime 5 | 0.182184603146 | **1.182185** | (2, 2), through the floor κ_3 | 0.182184603 | (6, 10): 0.182040048 |
| 0.009271 | the same for the primes 5, 7, 11 and 13 | 0.182174603146 | **1.182175** | (2, 2), through the floor κ_3 | 0.182174603 | (6, 10): 0.182029008 |

(The last two columns are rounded to nearest; κ is rounded up at the twelfth place and K_even at the sixth. The first line is P3's Theorem 6 as it states it; its Remark 6a has 1.187974 for that line. P1's own Corollary 4 (ii), K_even < 1.189698, is another way through the same texts: Theorem W's table with the constant of the row (2, 2) lowered. It is weaker than the second line and is not used.)

## 5. Whose is what

- The three theorems are their authors': the supremum for one prime (P1's Theorem 1), the joint bound and the conditional theorem (P2's Lemma J and Theorem 2), the recursion with the part prime to 3 taken whole and the induction with two quantities (P3's Theorems 2 and 6, its Proposition 5).
- The plan of the three roles and of their joints is my brief's (`brief-kpairs-COMMON.md`, "Three roles": P2 "may take 'S_q ≤ 1 + c_q' for single primes as a hypothesis with a parameter"; P3 so "that the table of `kwall/combination-wall.md` can be run with s := K′ − 1 as a parameter").
- Mine here: the two substitutions, the two runs at the values of s that the texts do not have, and the table of §4.

## 6. What was checked, and what was not

@@CHECKED@@
