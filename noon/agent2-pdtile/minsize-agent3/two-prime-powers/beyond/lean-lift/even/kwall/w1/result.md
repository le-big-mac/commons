# W1. The layers on every odd modulus: the depth lemmas (analogues of the third text's Lemmas 4, 5), x_6 = x_8 = 1/32, and x_n ≤ 0.0665, 0.0616, 0.0706, … for n = 10, …, 30 (28 November 2026, a fresh instance, role W1)

**Status after the referee's report (added 28 November 2026, 23:58 UTC; wording last touched 00:09 UTC on 29 November 2026, after the referee's second look).** One fresh instance, briefed as a referee and, by the message that told me of it, briefed to assume that the text is wrong, has read the text as it was returned (`../report-referee-w1.md`; its programs are in `../referee-w1/`; the returned text is kept as `result.as-returned.md`). A second instance working for it did Lemmas A to D and Theorem 5 (`../referee-w1/abcd/report.md`). Its verdict, in its words: "I found no gap in any proof and no multiset or pair that breaks a claimed inequality. My own program, written from the text's rules, reproduces all eleven values of Theorem 6's table. The required changes are three credits in §5, one "Given" line, two decimals not rounded up, and wording." Its nine required changes are made; each is listed with its place, the old and the new wording in §9, "Changes after the referee's report". The referee read them at a second look on 29 November 2026 (`../report-referee-w1-2.md`; by its own diff of the text as returned against the changed text, 23 places by its count). Its verdict, in its words: "pass with sentences to replace. All nine required changes are in, in my words where I gave words, and right. No statement, constant or proof step is changed beyond them and the three exceptions the author names. Three sentences need replacing, one of them my own, and two "not yet read" lines are out of date once this look is recorded." Its replacements are made (the end of §9, "After the referee's second look"); it has not read them as made. Not read or not checked by it, in its words (its section 5, shortened): "`quarter/one`: I read the statements of Theorems A, B, Q and Lemma R and the two output files; not their proofs. ξ* and t_m are taken from `rec3-240.out` as they stand"; "`quarter/three`: I read §0 to §3, Theorem 6, the proof of β(6), the proof of β(8) as far as case (a) of L_5, and Remark 6.1. Not the rest of the proof of β(8), not Theorem 7"; "`kconst/three`, `kconst/one`, `e1`'s Lemma 3a: read by the second instance only (the statements; Lemma 3a's proof once). Theorem 2 (0)'s proof was not read"; "The author's programs: I read `w1_bounds.py` whole, after my table agreed. I did not read `test_w1.py`, `test_deep.py`, `test_extra.py`, `count_met.py`, `values68.py`, `wall_check.py`, and reran none of them"; "Theorem 6 is not tested from twenty-four elements on; nor for full groups of 11 or 13; nor for three live levels other than the 150 multisets of `deep3`"; "Lemma B's 0.014671 is not tested beyond y = 1/512"; "Statement 7: arithmetic only. The recursion's form and the bound t_1 ≤ c_2(1 − c_1) were not checked." And, from its paragraph on how the work was split, of the part that the second instance did: "I reread the proofs of Lemmas C and D line by line and recomputed h* myself, but did not rerun its tests". What its tests add to mine is in §3 ("By the referee's report").

**Status (of the text as returned).** One instance, begun 22:03 UTC by the clock of the machine, closed 22:57 UTC. Not refereed when it was returned (since then by one fresh instance: the paragraph above), not in Lean, read by no person, nothing searched in print (no network). Proofs by hand; Theorem 6 is a computed maximum over finitely many shapes (as returned: one program of mine, no second implementation, the values for ten and twelve elements also by hand; since then a second program, written from the text's rules by the referee, gives the same eleven values). Every lemma was tested by exact counts over all signings (§3).

**An error in the brief (its lead (a)/(b)).** The column "table W′" of `wall_need.py` is W′(n) of `quarter/one/table.out`. That number bounds only the signings with a live prime ≥ 5. The bound which that text's chain gives for β(n) − c_n is b(n) − c_n = ξ*(n) + W′(n): 57/512 = 0.1113 for n = 10 (not 19/256 = 0.0742), 0.1157, 0.1273, 0.1525 for n = 12, 14, 16, and 0.150 to 0.155 for 18 ≤ n ≤ 26. With these numbers, by `quarter/one`'s chain, lead (b) does not fail at three pairs only: of the 1275 pairs n_1 ≤ n_2 ≤ 100 it fails at 93 (crude product; worst −0.035 at (16, 16)) and still at 63 with the depth lemma below (Lemma D; worst −0.024 at (2, 16)) (`wall_check-30-U0183225.out`, lines C, D). For ten and twelve elements the texts have better bounds: Remark 6.1 of `quarter/three` (83/256 and 615/2048, which this text itself quotes in Theorem 6) gives x ≤ 5/64 and 153/2048. With these the failing pairs are 78 (crude product) and 45 (Lemma D), not 93 and 63 (the referee's counts; recounted by `after_referee.py`: the same, with the same two worst pairs). So the wall needs sharper x_n for 10 ≤ n ≤ 26 by 0.03 to 0.07, not "slightly sharper". Theorem 6 supplies them.

## 0. Notation

B is a multiset of n elements of Z_M, M odd, 3^a ∥ M, M_0 = M/3^a; signs independent and uniform; σ(B) the sum of the signs; c_r = C(r, ⌊r/2⌋)/2^r the largest point probability of a sum of r signs (c_0 = 1). "Flat at d" = "bad at d" (Q_B(ζ_d) = 0, d | M). In the brief's setting B = (T − t)/3 for a class T of the first layer and M = L/3: T is flat at d with 9 | d iff B is flat at d/3, and 3 | d/3 (brief, lead (a)). Events and numbers of B:

- F(B) = {flat at some d with 3 | d}; x(B) = P(F, σ ≠ 0); z(B) = P(F, σ = 0).
- N(B) = {flat at some m > 1 with 3 ∤ m}; y(B) = P(N, σ ≠ 0).
- x̄(B) = P(flat at some d, σ ≠ 0) = P(B bad) − [n even]·c_n. So x(B), y(B) ≤ x̄(B) ≤ β(n) − c_n.
- the depth δ(B) = the largest δ ≤ a with B in one class modulo 3^δ; H(B) = {flat at some d with v_3(d) > δ(B)}; h(B) = P(H, σ = 0); χ(B) = P(H, σ ≠ 0).
- For two multisets B_1, B_2 on Z_M with disjoint signs: Z = {both flat at a common d with 3 | d, σ_1 = σ_2 = 0}, G = {both flat at a common d with 3 | d, (σ_1, σ_2) ≠ (0, 0)} (the brief's Z and G after the division by 3).
- β(r), and bb(r) for any proved bound of it; t3(r) = the largest bad share of r elements on powers of 3 (`quarter/one`, Theorems A, B: c_(r−2)/2 for odd r ≥ 3; c_r + ξ*(r) for even r); ξ*(r) its bound for "bad at some 3^i, i ≥ 1, not at 1".

## 1. What is claimed

**1. Lemma A (levels up to the depth).** For d = 3^i·m | M with 3 ∤ m and 0 ≤ i ≤ δ(B): B is flat at d iff B is flat at m. Hence, if δ(B) ≥ 1: F(B) = {σ = 0} ∪ N(B) ∪ H(B) and z(B) = c_n (n even); if δ(B) = 0: F(B) = H(B) and z(B) = h(B). If δ(B) < a, then H(B) = F(B̃) for B̃ = (B − x_0)/3^δ on Z_(M/3^δ), which has depth 0. *Given:* nothing.

**2. Lemma B (flat away from 3).** For even n: y(B) ≤ K_same(B mod M_0) − 1 < 0.014671; and y(B) = 0 for n ≤ 8. For n = 10 the value y = 1/512 occurs (five pairs in the five classes modulo 5). *Given:* for the number 0.014671, Theorem 2 (0) of `kconst/one/result.md` (K_same < 1.014671 on a modulus prime to 3); for n ≤ 8, Lemma 3a of `keven/e1/result.md` (the refereed text is `keven/e1/result.final.md`; the two files are identical by `cmp`).

**3. Lemma C (a class that branches; the analogue of the third text's Lemma 4).** Let δ(B) < a and let r_0, r_1, r_2 be the numbers of elements of B in the three classes modulo 3^(δ+1) inside its class modulo 3^δ (at least two are positive). Then for every u ∈ {0, 1, 2}: h(B) ≤ β(n − r_u)·c_(r_u). Hence h(B) ≤ 1/4 always, and h(B) ≤ h*(n) := max over the sizes of min over u of bb(n − r_u)·c_(r_u), which is **c_(n−2)/2 for every even n with 4 ≤ n ≤ 46** (computed; 1/4, 3/16, 5/32, 35/256, 63/512 for n = 4, …, 12) and is attained by {0 (n − 2 times), 1, 1} on Z_3. (For n = 2: h = 0.) The third text has min(1/4, c_n) on powers of 3; this is about c_n/2, on every odd modulus. *Given:* nothing for the inequality; for the table, the texts' values of β(r) for r ≤ 8 and bounds for odd r, and Theorem 6 of this text for even 10 ≤ r ≤ 30 (without it the equality holds for n ≤ 20 and fails for 22 ≤ n ≤ 36). (By the referee's recomputation, which I did not repeat: with the texts' bounds alone the table equals c_(n−2)/2 for n ≤ 20 and not for 22 ≤ n ≤ 36, and beyond 36 it depends on which of the texts' bounds is taken for 28 and 30; with 47/128 for every even r ≥ 10 it is equal only for n ≤ 14.)

**4. Lemma D (two classes at a common divisor; the analogue of the third text's Lemma 5).** Let B_1, B_2 be on Z_M with disjoint signs, n_1, n_2 even, and name them s, e so that δ(B_s) ≤ δ(B_e) (as returned the second was called d, a letter that also names a divisor; it is e now, here and in the proof). Then
 P(G) ≤ h_s·x_e + x_s·(z_e + x_e) + [δ(B_s) ≥ 1]·(c_(n_s) − h_s)·y_e,
with h, x, y, z the numbers of §0 of each multiset. P(Z) ≤ z_1·z_2 ≤ c_(n_1)c_(n_2); P(Z) = c_(n_1)c_(n_2) if both depths are ≥ 1 (and 3 | M), and P(Z) ≤ h_s·c_(n_e) if δ(B_s) = 0. So with bounds x ≤ x*, h ≤ h*, y ≤ y*, where h*_s ≤ c_s (true for Lemma C's h*: checked by the referee for every even n ≤ 100; in general take min(h*, c_n)):
 **P(G) ≤ max over the two ways to name s, e of x*_s·c_e + x*_s·x*_e + h*_s·x*_e + (c_s − h*_s)·y*_e**,
against the crude x_1c_2 + c_1x_2 + x_1x_2 of the brief; the gain is (c_s − h*_s)(x*_e − y*_e), about half of one of the two main terms. The case δ(B_s) = 0 has no last term in the true bound; the form with bounds covers it only because (c_s − h*_s)·y*_e ≥ 0 is added. The maximum over the two ways to name cannot become a minimum: under the wrong naming the inequality fails. Example (found by the referee's second instance; evaluated by me, `after_referee-U0183225.out`: the same three numbers): on Z_45, {39, 10, 37, 38, 42, 35} (depth 0) and {27, 24, 33, 15, 12, 6} (depth 1) have P(G) = 40/4096; the bound is 60/4096 with the first as s and 20/4096 with the second. *Given:* for the inequality with the true h, x, y, z: Lemma A only; for the form with bounds also Lemma C (h*), Lemma B (y*) and Theorems 5, 6 (x*).

**5. Theorem 5 (six and eight elements).** x(B) ≤ x̄(B) ≤ 1/32 for n = 6 and for n = 8 on every odd modulus, and 1/32 is attained only when 3 | M (for 3 ∤ M, x = 0); so sup x(B) = sup x̄(B) = 1/32 over the odd moduli; y = 0 and x = x̄ for n ≤ 8. For n = 6: x(B) ∈ {0, 1/32} for every B, and x(B) = 1/32 exactly in three shapes: (α) for some i ≥ 1 with 3^i | M all six elements in one class modulo 3^(i−1), two in each class modulo 3^i; (β) for some i ≥ 1 with 3^i | M two classes modulo 3^(i−1) with three elements each, one in each class modulo 3^i; (γ) for some j ≥ 1 with 5^j | M the six elements in one class modulo 5^(j−1) with sizes (2, 1, 1, 1, 1) modulo 5^j, the four single elements congruent modulo some 3^i, i ≥ 1, 3^i | M, and the pair at the two other classes modulo 3^i inside their class modulo 3^(i−1). For n = 8 the cases of equality are NOT determined (values seen: 0, 1/128, 1/64, 3/128, 1/32; 1/32 is met in the tree of 3 and, once, through a prime ≥ 5 only). *Given:* β(6) = 11/32 with its proof in `quarter/one` §6, (X6) of the third text, β(8) = 39/128 of `quarter/three` (proof not read), Lemma B.

**6. Theorem 6 (ten to thirty elements).** For every even n with 10 ≤ n ≤ 30 and every multiset B of n elements on every odd modulus, x(B) ≤ x̄(B) ≤ x̄*(n):

| n | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| x̄*(n) | 17/256 | 63/1024 | 289/4096 | 631/8192 | 10659/131072 | 24421/262144 | 96611/1048576 | 812941/8388608 | 3232973/33554432 | 12892379/134217728 | 53795249/536870912 |
| decimal, rounded up | 0.066407 | 0.061524 | 0.070557 | 0.077027 | 0.081322 | 0.093159 | 0.092136 | 0.096911 | 0.096351 | 0.096056 | 0.100202 |
| the texts' chain ξ* + W′ | 0.1113 | 0.1157 | 0.1273 | 0.1525 | 0.1548 | 0.1533 | 0.1524 | 0.1506 | 0.1496 | 0.1482 | 0.1473 |
| largest x̄ seen in my tests | 5/128 | 77/2048 | 9/256 | 137/4096 | 243/8192 | 3809/131072 | | | | | |
| largest x̄ seen in the referee's tests (its report) | | | | 277/8192 | 4123/131072 | 16167/524288 | 27669/1048576 | | | | |

 (The decimals of the second row are now rounded up in the sixth place, all eleven. As returned, the text gave for 26, 28, 30 only the decimals 0.096350, 0.096056, 0.100201 and called them "rounded up"; they were rounded to the nearest, and the first and the third lie below what is proved. What my program had done: `w1_bounds.py` read ξ*(m) for m ≥ 25 as decimals from the lines "xi =" of `quarter/one/rec3-240.out` and added 10⁻⁸, so its own values were above the exact ones by about 10⁻⁸, and `bounds-30.out` prints them to six places, to the nearest. The same file has t_m (= c_m + ξ*(m) for even m, = ξ*(m) for odd m) as exact fractions in its lines "t_m <=": ξ*(26) = 65153/2097152, ξ*(28) = 995547/33554432, ξ*(30) = 7715581/268435456. With them the three values are the exact fractions of the table: the referee's, and recomputed by me (`after_referee.py` → `after_referee-U0183225.out`, `after_referee-U0422.out`). No number of statement 7 changes: with the exact values `wall_check.py 30 100 U` prints the same 27 lines as before for both values of U; besides `bounds-30.out`, the output `wall_check-U0183225.out` (the run with Theorem 6 up to 26 only) uses the value at 26; both stand as they ran and were not rerun.) Here x̄*(n) = ξ*(n) + Σ over the primes 5 ≤ q ≤ n of [Ψ_q(n) + Deep_q(n)] with the rules of §2. For n = 10: 19/512 + 11/512 (q = 5, sizes (5,2,1,1,1)) + 1/128 (q = 7, sizes (4,1,…,1)); for n = 12: 9/256 + 39/2048 + 7/1024 + 1/2048. By-product: **β(10) ≤ 5/16 and β(12) ≤ 147/512** (the texts: 83/256 in a remark and 91/256 in a theorem; 615/2048 and 679/2048; largest known 73/256 and 269/1024). *Given:* from `quarter/three`: (F1) slice criterion, (F2) step-down, (F3) count of live levels, Lemma P, Lemma G, and the idea and two rules of its Proposition 5; Lemma 2 of `e1` (four elements); from `quarter/one`: Theorems A, B (ξ*, t3) and the bounds b(9), b(11), b(13), β(m) ≤ 1/4 for odd m ≥ 5, β(m) ≤ 47/128 for even m ≥ 8; β(3), …, β(8).
 Not proved: any exact x_n for n ≥ 10. The bounds are 1.6 to 2 times the largest values seen for n = 10, 12, 14 (17/256 against 5/128 for ten elements), and more beyond, where my tests are few. The referee's aimed tests met larger values of x̄ than mine for sixteen, eighteen and twenty elements, and one for twenty-two (the table's last row); in its words: "These are all below 0.44·x̄*(n)."

**7. What this gives for the wall (a check, not a theorem of mine: the recursion is W3's and the constant U is W2's).** In the brief's rough form, right side = t_1 + U + c_1c_2·(S − 1) + S·P(G), with x*(n) = 0, 0, 1/32, 1/32 for n = 2, 4, 6, 8, x̄*(n) for 10 ≤ n ≤ 30, ξ*(n) + 0.118569 beyond, y* = 0 (n ≤ 8) and min(0.014671, x*) beyond, h* of Lemma C:
 - IF u_A < 0.0183225 held for all even layers (S − 1 = 0.191097): **all 1275 pairs n_1 ≤ n_2 ≤ 100 pass**; least room 0.0063 at (6, 10) with Lemma D, 0.0014 at (10, 10) with the crude product. So Theorem 6 is sharp enough for lead (b), with Lemma D or without it.
 - With U = 0.0422 for all layers (the brief's (c), S − 1 = (4/3)(1/8 + 0.0422) = 0.222933): all 1275 pairs pass, least room 0.0096 at (2, 6). So, if W3's recursion holds in this form, the fixed point 1.2229 needs nothing unproved from the layers.
 - Beyond n_2 = 100 I have only a rough estimate by hand (§2, end), with room 0.0003 in its worst case; it is not checked by anybody.
 - In this check the pair (2, 2) is the only one without room: every other pair up to 100 has room at least 0.0063 (U = 0.0183225, Lemma D). So after Theorem 6 the layers of six or more elements are not what holds the bound at 1 + (4/3)(1/8 + U); a smaller bound has to come from U (role W2) or from the layer of two pairs itself. I did not go further toward the exact value.

## 2. Proofs

**Lemma A.** Let all b ≡ x_0 (mod 3^δ), d = 3^i·m, i ≤ δ, ζ a primitive d-th root, ξ = ζ^u, η = ζ^w with u ≡ 1 (3^i), u ≡ 0 (m), w ≡ 0 (3^i), w ≡ 1 (m): ξ has order 3^i, η order m, ζ^b = ξ^b·η^b = ξ^(x_0)·η^b. So Q_B(ζ) = ξ^(x_0)·Q_B(η). With i = 1 ≤ δ and m = 1: flat at 3 iff σ = 0; this gives z = c_n and the decomposition of F. For v_3(d) > δ: Q_B(ζ) = ζ^(x_0)·Q_(B̃)(ζ^(3^δ)), and ζ^(3^δ) is a primitive (d/3^δ)-th root with 3 | d/3^δ. B̃ has elements in two classes modulo 3 because δ is the largest. ∎

**Lemma B.** Let D = B mod M_0, a decoration of r = n elements on a modulus prime to 3. B flat at m | M_0 means v_m(D) = 0, and 0 ≡ n (mod 2); if σ ≠ 0 then v_1(D) = −σ ≠ 0. So on N(B) ∩ {σ ≠ 0} the set V_same(D) has an element other than v_1 (which is always in it), and y(B) ≤ E(#V_same(D) − 1) = K_same(D) − 1. For n ≤ 8: the vector a_y = Σ_(b ≡ y mod m) ε_b has Σ|a_y| ≤ 8 and Σ a_y η^y = 0; by Lemma 3a of `e1` a = 0 or a is ± a coset of prime order p, with Σ a_y = ±p odd; n is even, so a = 0 and σ = Σ a_y = 0. ∎

**Lemma C.** By Lemma A it is enough to take δ(B) = 0, H = F, with the classes B_0, B_1, B_2 modulo 3. Let B be flat at d, 3 | d.
 (i) d = 3m, 3 ∤ m: with ξ, η as above (i = 1), Q_B(ζ) = Q_0(η) + ξ·Q_1(η) + ξ²·Q_2(η), Q_t(η) = Σ_(b∈B_t) ε_b η^b; [ℚ(ζ) : ℚ(η)] = 2, so 1, ξ are independent over ℚ(η), and ξ² = −1 − ξ gives: flat iff Q_0(η) = Q_1(η) = Q_2(η) (the computation of `e1`, Lemma 3).
 (ii) 9 | d: Q_B(ζ) = Σ_t ζ^t·R_t with R_t ∈ ℚ(ζ³) and 1, ζ, ζ² a basis over ℚ(ζ³): flat iff each B_t is flat at d (`e1`, Lemma 1).
 In both cases, for any two classes s ≠ t: Q_(B_s) − Q_(B_t) vanishes at η (case (i)) or at ζ (case (ii)), that is, **the signing (ε|B_s, −ε|B_t) of the multiset B_s ∪ B_t is bad**. This is an event on the signs of B_s ∪ B_t of probability at most β(r_s + r_t). And σ(B) = 0 means σ(B_u) = −σ(B_s) − σ(B_t) for the third class u: probability at most c_(r_u) given the other signs. So h(B) ≤ β(n − r_u)·c_(r_u). Two classes are occupied, so n − r_u ≥ 1 for every u, and u can be chosen with r_u ≥ 1: β ≤ 1/2, c_(r_u) ≤ 1/2. The table h*(n): `w1_bounds.py` (`bounds-30.out`) and `wall_check.py` (which prints where h* ≠ c_(n−2)/2: from n = 48 on, where only the bound 47/128 for β is used). Attained: for {0^(n−2), 1, 1} on Z_3, flat at 3 means σ(B_0) = σ(B_1) = 0 (the third class is empty): probability c_(n−2)/2, and σ = 0. ∎

**Lemma D.** Let δ_s ≤ δ_e and let both be flat at d = 3^i·m, i ≥ 1, 3 ∤ m. If i ≤ δ_s: both are flat at m (Lemma A); if m = 1 both sums are 0 and the signing is not in G; if m > 1 it is in N_s ∩ N_e, and δ_e ≥ δ_s ≥ 1 gives N_e ⊆ F_e. If i > δ_s: it is in H_s ∩ F_e. With Z_0 = {σ_s = σ_e = 0}:
 G ⊆ ((H_s ∩ F_e) ∖ Z_0) ∪ (((N_s ∖ H_s) ∩ N_e) ∖ Z_0), the second set only if δ_s ≥ 1.
 P of the first = (h_s + χ_s)(z_e + x_e) − h_s·z_e = h_s·x_e + χ_s·(z_e + x_e). P of the second ≤ P(N_s ∖ H_s, σ_s ≠ 0)·P(F_e) + P(σ_s = 0, not H_s)·P(N_e, σ_e ≠ 0) = y′_s·(z_e + x_e) + (c_s − h_s)·y_e. And χ_s + y′_s = P((H_s ∪ N_s), σ_s ≠ 0) = x_s when δ_s ≥ 1; χ_s = x_s when δ_s = 0. This is the claim. P(Z) ≤ P(F_1, σ_1 = 0)·P(F_2, σ_2 = 0) = z_1z_2; z = c or z = h by Lemma A; if both depths are ≥ 1 both are flat at 3 whenever both sums are 0. For the form with bounds, in this order. If δ_s ≥ 1 (then δ_e ≥ 1 and the true y_e ≤ x_e, because N_e ⊆ F_e): the right side is h_s(x_e − y_e) + c_s·y_e + x_s(z_e + x_e); first replace h_s by h*_s (the true x_e − y_e is ≥ 0); then, because h*_s ≤ c_s, the expression h*_s·x_e + (c_s − h*_s)·y_e + x_s(z_e + x_e) is increasing in each of x_s, x_e, y_e, z_e, which are replaced by x*_s, x*_e, y*_e, c_e. The hypothesis "y* ≤ x*" of the text as returned is not needed. If δ_s = 0: the true bound h_s·x_e + x_s(z_e + x_e) has no last term and is at most h*_s·x*_e + x*_s(c_e + x*_e); the form with bounds adds (c_s − h*_s)·y*_e ≥ 0 to it. ∎

**Theorem 5.** x ≤ x̄ ≤ β(n) − c_n = 1/32 for n = 6, 8; attained by {0,0,1,1,2,2} and {0,0,0,0,1,1,2,2} on Z_3 (flat at 3 with a common nonzero sum of the three classes: 2·(1/4)³ and 2·(1/4)(1/4)²). y = 0 by Lemma B, so a signing flat somewhere with σ ≠ 0 is flat at some d with 3 | d: x = x̄. Six elements: by the proof of β(6) in `quarter/one` §6, either every bad signing is bad at a power of 3, and then x̄(B) = X(B mod 3^a), which by (X6) of the third text is 0 or is the share of the signings flat at one level with σ ≠ 0 in shape (α) or (β), exactly 2·(1/4)³ and (1/4)(1/4)(1/2); or the six elements fill one group of 5 with sizes (2,1,1,1,1), and then the bad signings with σ ≠ 0 are the two with "single elements v, pair −v", which exist iff the pair sits at the two primitive cube roots relative to the single elements for some i ≥ 1: shape (γ), share 1/32, and X = 0 there. ∎ (Tested, `values68.out`: x ∈ {0, 1/32} on every multiset of six containing 0 on Z_15 and on Z_27 and on 20,000 structured ones (the kinds of `test_w1.py`'s generator; about a quarter of them have x > 0) on each of Z_45, Z_135, Z_315.)

**Theorem 6.** n even, B on Z_M. Notation of `quarter/three` §1, §3: for a prime q and i ≥ 1 a *group at level i* is a class modulo q^(i−1), its *subclasses* the classes modulo q^i in it; *full*: all q subclasses occupied; level i *live*: some group full; L_(q,i) = {bad at some d whose largest prime is q, with q^i ∥ d}. For ε ∈ L_(q,i), d = q^i·d″ and x of order d″ (all primes of d″ are < q; for q = 5, d″ is a power of 3), every group at level i is flat at x: its q slices s_T = Σ_(b∈T) ε_b x^b are equal (F1). By its Lemma P a bad signing is bad at some 3^i or lies in L_(q,i) for some q ≥ 5 and some live level i. So
 x̄(B) ≤ ξ*(n) + Σ_(q ≥ 5) Σ_(i live for q) P(L_(q,i), σ ≠ 0).
 All the events below are events on signs that do not mention x (x depends on ε).
 *The elements outside a full group G* (R = n − |G| of them, O = B ∖ G). The groups at level i of O are groups of B, all flat at x, so by (F1) for O: **ε|O is a bad signing of O.** Probability ≤ bb(R) (bb(0) = 1, bb(1) = 0). (`quarter/three` uses one group of O and gets 1/2 for R ≥ 2.)
 *The signs of G*, subclass sizes r_1 ≥ … ≥ r_q ≥ 1, σ_t the sum of the signs of the t-th subclass. bq(r) := t3(r) if q = 5 and bb(r) if q ≥ 7: a bound for the bad share of r elements at orders d″.
 (S) k ≥ 1 single elements (`quarter/three`, Proposition 5): all k have one sign v (Lemma G (ii)); for a subclass T with r ≥ 2 elements and a single element b_0, (ε|T, −v) is a bad signing of T ∪ {b_0}, bad at d″ (for q = 5: bad at a power of 3, 1 included); given v its share is at most bq(r + 1), and given v these events are independent: P ≤ 2^(−(k−1))·∏_(r_t ≥ 2) bq(r_t + 1).
 (P) no single element (same Proposition): for disjoint pairs of subclasses, (ε|T, −ε|T′) is a bad signing of T ∪ T′: P ≤ ∏ bq(r_t + r_u) over any choice of disjoint pairs.
 (E2) two subclasses of two elements have equal sums of signs (a bad signing of four elements has sum 0: `e1`, Lemma 2). So m_2 ≥ 2 subclasses of two give the factor 2^(−m_2) + 2·4^(−m_2), independent of the pairs (P) formed among the larger subclasses; and if all q subclasses have two elements, R = 0 and σ(B) ≠ 0, the common sum is ±2: P ≤ 2·4^(−q).
 (M3) q = 5 only: x has order 3^k. For k ≥ 1, X ↦ 1 is a ring homomorphism ℤ[x] → F_3 (Φ_(3^k)(1) = 3 holds for k ≥ 1); it maps s_T to σ_T mod 3. For k = 0, x = 1 and the slices are the sums themselves. So the five σ_t are congruent modulo 3: P = Σ_(w ∈ F_3) ∏_t P(σ_(r_t) ≡ w); and if R = 0 the event with σ(B) = Σσ_t ≠ 0 is computed exactly. (For q ≥ 7 this fails: with x of order 5 the subclasses {0,0,1,2,3,4}, all signs +, and {0} have the same slice 1 and sums 6, 1.)
 λ_q(r; R) := (the least of the rules that apply)·bb(R); Ψ_q(n) := the largest λ_q(r; R) over all sizes with Σ r_t + R = n; Top_q(k) := the largest over Σ r_t + R ≤ k, without the use of σ ≠ 0.
 *The shallowest live level i_1 of q*: P(L_(q,i_1), σ ≠ 0) ≤ Ψ_q(n), with G any full group there.
 *A deeper live level i′ > i_1* (extending Remark 6.1 of `quarter/three`). Let C_1, …, C_q be the subclasses of a full group at level i_1 and G′ a full group at level i′. Every group at level i′ lies in one class modulo q^(i_1). For ε ∈ L_(q,i′) the groups at level i′ inside C_s are flat, so ε|C_s is a bad signing of C_s, for each s: if some C_s has one element the event is empty (Remark 6.1 of `quarter/three`), and otherwise the share is at most β(|C_s|) ≤ 1/2. If G′ ⊆ C_t: the q − 1 other C_s give 2^(−(q−1)), and the signs of C_t give at most λ_q(sizes of G′; |C_t| − |G′|), taken without the use of σ ≠ 0, with |C_t| ≤ n − 2(q − 1). If G′ lies outside the C_s: 2^(−q)·Top_q(n − 2q). Top_q(k) is non-decreasing in k by its definition; this is used twice (for |C_t| ≤ n − 2(q − 1) and for n − 2q ≤ n − 2(q − 1)). So P(L_(q,i′)) ≤ 2^(−(q−1))·Top_q(n − 2(q − 1)), which is 0 for n < 3q − 2. There are at most ⌊(n − 1)/(q − 1)⌋ live levels (F3): Deep_q(n) := (⌊(n − 1)/(q − 1)⌋ − 1)·2^(−(q−1))·Top_q(n − 2(q − 1)).
 *The numbers* (`w1_bounds.py 30` → `bounds-30.out`; exact fractions): bb(r) = β(r) for r ≤ 8; 55/256, 105/512, 831/4096 for r = 9, 11, 13; 1/4 for odd r ≥ 15; min(c_r + x̄*(r), 47/128) for even r ≥ 10, by induction on n (every bb used for n has an argument < n). Up to thirty elements the bound 47/128 is never the smaller one: c_r + x̄*(r) ≤ 5/16 for every even 10 ≤ r ≤ 30 (the referee's remark; `after_referee.py` finds the same, with equality at r = 10). The largest terms: q = 5: sizes (n − 5, 2, 1, 1, 1) for n ≤ 18, then five single elements with R = n − 5 (1/64); q = 7: (n − 6, 1, …, 1) for n ≤ 14, then shapes without single elements (0.016 to 0.032), where my rules are crude. ∎

*The tail of statement 7, by hand, unchecked.* For n_2 ≥ 102: c_2 := c_(n_2) < 0.0791, x*_2 ≤ 309/8192 + 0.118569 < 0.1563, t_1 ≤ c_2(1 − c_1) (third text, §4). n_1 = 2: 0.0396 + U + 0.0076 + 1.1911·(1/2)(0.1563) < 0.159. n_1 = 4: < 0.144. n_1 = 6, 8: < 0.148. n_1 ≥ 10 (c_1 ≤ 0.2461, x*_1 ≤ 0.1563, crude product): 0.0791 + 0.0183 + 0.0037 + 1.1911·(0.0124 + 0.0385 + 0.0245) < 0.1908 < 0.1911 (0.1905 with c_102 = 0.078809 in place of 0.0791).

## 3. Tests (exact integers and fractions; all signings of every multiset; reduction modulo Φ_d over the integers; `test_w1.py`, run by `run_tests.sh`; then `test_deep.py`, `count_met.py`, `test_extra.py`, `values68.py`)

For every multiset: (A) Lemma A level by level and z = c_n at depth ≥ 1; (B) y = 0 for n ≤ 8 and y ≤ 14671/10^6; (C) h ≤ min_u bb(n − r_u)c_(r_u) and h ≤ c_(n−2)/2; (X) x ≤ x̄ ≤ x̄*(n) (1/32 for n = 6, 8) and Lemma P's union bound; (L) for every live level (q, i) of a prime ≥ 5 and every full group there: P(L_(q,i), σ ≠ 0) ≤ λ_q with σ, P(L_(q,i)) ≤ λ_q without, and the deep-level bound. For pairs: (D) P(G), counted exactly over both signings, against Lemma D with the TRUE h, x, y, z of the two multisets, and against the crude product.

- Exhaustive (every multiset containing 0; `test-q1.out`): six elements on Z_9 (1,287), Z_15 (11,628), Z_27 (169,911), Z_45 (1,906,884); eight on Z_9 (6,435), Z_15 (116,280); ten on Z_9 (24,310). 2,236,735 multisets, no failure.
- Random and structured (`test-q2.out`; kinds: random residues, few residues, pairs, residues chosen prime by prime with a full group of 5 or 7, and "aligned": a full group whose subclasses are placed in the tree of 3 so that the slices can be equal): 20,000 each for n = 6, 8, 10 on Z_45, Z_135, Z_105, Z_315, Z_225, Z_75; 4,000 each for n = 12 on Z_45, Z_135, Z_315, Z_225; 600 each for n = 14 on Z_45, Z_225, Z_315. 377,800 multisets, no failure.
- In the 2,614,535 multisets together: x > 0 in 367,923; y > 0 in 1,414; h > 0 in 685,623; depth ≥ 1 in 116,152; 429,127 live levels of a prime ≥ 5, of which 43,527 with P(L) > 0.
- Largest values met: n = 10: x = 19/512, x̄ = 5/128, y = 1/512, h = 35/256 = c_8/2; n = 12: x = 19/512, x̄ = 77/2048, y = 1/512, h = 63/512; n = 14: x = 141/4096, x̄ = 9/256, y = 1/512, h = 231/2048. Rule (S) is met with equality: 1/32 for sizes (2,1,1,1,1) (n = 6), 3/128 for (3,2,1,1,1) (n = 8), 5/256 for (6,1,1,1,1) (n = 10); for (5,2,1,1,1) the largest met is 5/256 against the rule's 11/512.
- Pairs (`test-q3.out`): 20,000 pairs each from pools of 60 multisets (most with x > 0) for sizes (6,6) on Z_9, Z_27, Z_45, Z_135, Z_315; (6,8) on Z_45; (8,8) on Z_135; (6,10) on Z_45, Z_135; (10,10) on Z_45, Z_315; (10,12) on Z_225; (12,12) on Z_45; (4,6), (2,10) on Z_45. 300,000 pairs, no failure; P(G) > 0 in 216,191; equality with Lemma D's bound in 112,112. Largest P(G) for (6,6): 7/512 (Lemma D: 15/1024; crude: 21/1024).
- `values68.py` → `values68.out`: the values of (x, x̄, y) for six elements (Z_15, Z_27 exhaustive; 20,000 structured ones, as said in the proof of Theorem 5, on Z_45, Z_135, Z_315: only (0,0,0) and (1/32,1/32,0)) and for eight (Z_15 exhaustive, 20,000 on Z_45, 10,000 on Z_315).
- `wall_check.py 30 100 U` → `wall_check-30-U0183225.out`, `wall_check-30-U0422.out` (statement 7 and the paragraph on the brief's error); `wall_check-U0183225.out` is the same with Theorem 6 used up to n = 26 only (least room then 0.0005 at (2, 28)).
- Later runs, all checks as above (`test-rnd-*.out`; the loop that prepares x̄*(n) in `test_w1.py` was extended from 14 to 20 for them, nothing else changed): sixteen elements: 300 on Z_45, 120 and 600 on Z_315, 600 on Z_225; eighteen: 200 on Z_45, 100 on Z_315; twenty: 40 on Z_45. 1,960 multisets, no failure; largest x̄: 137/4096, 243/8192, 3809/131072.
- The deep-level rule (`count_met.py` → `count_met.out`; `test_deep.py` → `test-deep-*.out`). In the random runs of `run_tests.sh` that I recounted (Z_225, Z_75 with ten, Z_225 with twelve and fourteen elements) a prime had two live levels in 34 multisets and the event of the deeper level was empty in all of them, so those runs did not test the rule. `test_deep.py` builds multisets on Z_225 in which levels 1 and 2 of 5 are live and the deeper event can hold (one class modulo 5 with a full group of level 2 placed in the tree of 3, the four others with two or more elements at one residue modulo 25): 300 of fourteen elements (deeper event with positive share in 82, largest 1/512), 360 of sixteen (in 28, largest 3/2048), 170 of eighteen (in 5, largest 5/4096); the bound is 1/256 each time; no failure of any check.
- Full groups without single elements: in the runs recounted by `count_met.py` they occur for q = 5 (824 groups) and once for q = 7. So an aimed test, `test_extra.py ns7` → `test-extra-ns7.out`: seven subclasses modulo 7 with two or more elements each, on Z_63 and Z_315, 500 multisets of fourteen and 300 of sixteen elements; 800 such groups, P(L) > 0 in 599, no failure. For seven pairs P(L) = 65/8192 and P(L, σ ≠ 0) = 1/8192, equal to rule (E2) (500 times); for sizes (4,2,2,2,2,2,2) the largest met is 49/8192 against the rule's 33/2048.
- The last term of Lemma D, `test_extra.py ypairs` → `test-extra-ypairs.out`: pools of 50 multisets of depth ≥ 1, those of ten or twelve elements built on five pairs modulo 5 (y > 0); sizes (10,10) and (6,10) on Z_45, (10,12) on Z_225, (8,10) on Z_135; 80,000 pairs, no failure; the last term is positive in 60,833 of them, P(G) > 0 in 64,010, equality in 30,768.
- **By the referee's report** (`../report-referee-w1.md`, its §4; programs of its own, exact counts over every signing; I ran none of them and give its counts with their kinds as it gives them):
    - *Theorem 6, sixteen to twenty-two elements: 11,300 multisets*, by kind: `ns5` (full group of 5, no single element, subclasses of two to eight) 2,050; `ns7` (the same for 7, subclasses of two to six) 2,050; `tri` (no single element, subclasses of three or five and one even subclass at the cube classes) 900; `two` (5 and 7 live at once) 2,050; `deep2` (two live levels of 5) 2,050; `deep3` (three live levels of 5 on Z_375, twenty-two elements) 150; `heavy` (single elements and one heavy subclass in the shape of Theorem A's equality) 2,050. By size: 5,300 of sixteen, 3,300 of eighteen, 1,700 of twenty, 1,000 of twenty-two. In them: 15,700 live levels, P(L) > 0 in 11,449; 2,350 deeper live levels, P(L) > 0 in 1,187; 15,700 full groups, 11,650 of them without a single element; two primes live in 2,050 multisets, both events positive in all of them. And ten to fourteen elements: 16,000 multisets in eight runs of 2,000 (`ns5` and `heavy` at ten, twelve, fourteen; `two` and `deep2` at fourteen). Checked on each multiset: P(bad at some 3^i, i ≥ 1, σ ≠ 0) ≤ ξ*(n); x̄ ≤ x̄*(n); Lemma P's cover; for every live level of a prime ≥ 5 and every full group there, P(L, σ ≠ 0) ≤ λ with σ and P(L) ≤ λ without; for every deeper live level the deep-level bound; x̄ ≤ the sum of the bounds used. No failure.
    - *How close each rule comes* (largest P/bound met, and where): (S) at q = 5: 1 (equality), sizes (12,1,1,1,1): 231/16384, also (14,1,1,1,1), (16,1,1,1,1); (E2), all pairs, σ ≠ 0: 1 (equality), five pairs: 1/512, seven pairs: 1/8192; (M3) with σ ≠ 0: 0.78, sizes (5,3,3,3,2): 135/16384 against 347/32768; (S) at q = 7: 0.75, sizes (4,1,…,1), ten elements: 3/512 against 1/128; deeper level: 0.53, eighteen elements: 17/8192 against 1/256; (P) at q = 7: 0.05, sizes (3,3,3,3,3,3,2): 729/524288 against 121/4096. In its words: "The crude rules for q = 7 without single elements are far from the truth in everything I built, as the author says."
    - *Lemmas A to D and Theorem 5* (the second instance's programs; counts from its report). Single multisets: 2,236,735 exhaustive (six on Z_9, Z_15, Z_27, Z_45; eight on Z_9, Z_15; ten on Z_9) and 165,100 random or structured; checks on each: Lemma A level by level, z = c_n at depth ≥ 1, y = 0 for n ≤ 8, Lemma C for each u, x ≤ 1/32 and x = x̄ for six and eight; for six elements x = 1/32 exactly when a recogniser written from the wording of (α), (β), (γ) says so: 241,005 / 6,778 / 1,505 met, never two at once. Pairs, Lemma D with the true h, x, y, z: 20,162,400 pairs in 111 runs, sizes from (2,6) to (12,12), on eleven moduli; both depths 0: 3,585,494; one 0: 9,579,372; both ≥ 1: 6,997,534; the last term positive in 1,373,197. *Negative controls:* under the wrong naming the inequality fails in 2,423,153 pairs, and without the last term in 285,648 (counted in its second run only). In the referee's words: "So the tests can see a wrong statement."
    - *What this adds to the reach of my tests.* Mine reach twenty elements for Theorem 6 (2,790 multisets of sixteen to twenty), two live levels of one prime, and at q = 7 without single elements only seven pairs and the sixteen-element shapes; my pair tests have 380,000 pairs and no negative control. The referee's reach twenty-two elements, three live levels (150 multisets), full groups without single elements at q = 5 and q = 7 with subclasses up to eight and six, two primes live at once, 20,162,400 pairs, and they show that a wrong naming or a missing last term in Lemma D would have been seen. Still untested, in its words: "Theorem 6 is not tested from twenty-four elements on; nor for full groups of 11 or 13; nor for three live levels other than the 150 multisets of `deep3`."
- NOT tested by my programs (for what the referee's tests add, see the item above): Theorem 6 from twenty-two elements on; three live levels of one prime; shapes without single elements at q = 7 other than seven pairs and the sixteen-element shapes that `test_extra.py` makes (two more elements added to seven pairs), whereas the largest terms of q = 7 for n ≥ 20 come from shapes with several subclasses of three or four; none at q = 11, 13; Lemma B's number 0.014671 beyond the y met (largest 1/512); the tail by hand.

## 4. What is used from the texts, and whether I read its proof

- `quarter/one/result.md`: Theorems A, B (ξ*, the largest bad shares on powers of 3), Theorem Q's table b(m) and its bounds 1/4, 47/128, β(6) = 11/32 with its proof, Lemma R (as the source of rule (M3)), the file `rec3-240.out` (read by my program). I read the whole text, its proofs once, and did not rerun its recursion. (Of this text itself: Lemma C's table h*(n) uses Theorem 6, through bb(r) for even 10 ≤ r ≤ 30, and not only the texts' bounds; the "Given" of statement 3 as returned did not say so.)
- `quarter/three/result.md`: (F1), (F2), (F3), Lemma P, Lemma G, Proposition 5 (read with their proofs, §1 to §3 and the head of §4), Remark 6.1 (read). β(8) = 39/128: used; its proof was NOT read when this text was written, and neither was its proof of β(6). So I did not know the two places the referee names: in the proof of β(6), "x has order 3^j (3 is the only prime below 5)"; in the proof of β(8), case (a) of L_5, "Given v the share of such ε|T is at most c(5) + E3(5) = 3/16 (bad at a power of 3; Proposition 3)", which is rule (S) with t3. I HAD read Proposition 5 with its exception for five pairs and the proof line of its Theorem 6 ("Induction on m; the hypothesis BB(r) ≤ 1/2 for r < m of Proposition 5 holds by the table"), and still listed the induction on n and the use of σ ≠ 0 for five pairs as mine: wrong, corrected in §5. After the referee's report I read these places (the proof of β(6); the proof of β(8) as far as case (a) of L_5; Theorem 6's proof line; Proposition 5's statement and its case of five pairs again). The rest of the proof of β(8), its Theorem 7 and §7 on: not read.
- `kconst/three/result.md`: §1 to §8 read (Lemmas 1 to 5, (X6), Theorem 1); used: (X6), the plan of Lemmas 4, 5, the bound t_1 ≤ c_2(1 − c_1) of its §4.
- `keven/e1/result.md` (the refereed text is `result.final.md`; the two files are identical by `cmp`): read §1 and the proofs of Lemmas 1, 2, 3a and of Theorem A (a); used: Lemma 1's and Lemma 3's root computations (repeated above), Lemma 2, Lemma 3a (its proof read once, not checked line by line).
- `kconst/one/result.md`: only the statement of Theorem 2 (0) (K_same < 1.014671 when 3 ∤ L); proof NOT read; whether it is conditional I did not check. It enters only through y* in Lemma D's last term.
- Not opened: `kconst/two`, `kconst/combination.md`, `keven/e2` (the brief names it; so Lemma A was not looked for there, as the referee notes), `keven/e3`, `quarter/two`; no file named `expect…` or `score…`; not the other two roles' folders (I looked up the working directory of two processes that were not mine, to be sure they were not; they belong to role W3).

## 5. Whose is what

- *The brief's:* the setting; the translation of a class to B = (T − t)/3 and x ≤ β(n) − c_n (lead (a)); the rough recursion, P(Z) ≤ c_1c_2 and the crude product for P(G) (lead (b)); the advice to use the third text's depth.
- *The third text's:* the depth, with its (D1) and (D2), and Lemmas 4, 5 on powers of 3. Lemma A extends its (D1) and the step "H(B) = U(B′)" of its (D2) to every odd modulus. Lemma D's proof follows its Lemma 5; new are the events N away from 3 (they do not exist on powers of 3) and the last term. Lemma C's statement replaces its Lemma 4; the proof is different (not sums modulo 3, which fail on a general modulus, but "the signing (ε|B_s, −ε|B_t) of B_s ∪ B_t is bad", which is Lemma G (i) of `quarter/three` applied to the classes modulo 3) and the bound is c_(n−2)/2 instead of min(1/4, c_n).
- *`quarter/three`'s:* the frame of Theorem 6 (Lemma P, one full group per live level, rules (S) and (P), "two subclasses of two have equal sums", Remark 6.1). From `quarter/three`: also the bound on powers of 3 for the subclasses at q = 5 (its proof of β(8), case (a) of L_5), the induction on the number of elements (its Theorem 6), and for q = 5 the case of five pairs with R = 0. (My addition from the record: Proposition 5's statement leaves out "bad at 1" in two cases, sizes (2,2,2,2,2) and (4,2,2,2,2) with R = 0; so the use of σ ≠ 0 when R = 0 is its idea in those two shapes.) *`quarter/one`'s:* the congruence modulo 3 of rule (M3) (its Lemma R). Mine: the outside as one bad multiset; t3 made a rule for every shape at q = 5; (M3) with σ ≠ 0; (E2) for every q; the bound for deeper levels; the induction carried to thirty elements for the event σ ≠ 0; the table. (Neither the referee nor I searched the other texts for "the outside is a bad multiset".)
- *Mine:* Lemma A as stated for every odd modulus (an extension of the third text's (D1) and (D2), as said above; not looked for in `e2`, which the brief names and I did not open); Lemmas B, C, D as stated (in Lemma B the step for n ≤ 8, "Lemma 3a, then Σ a_y is odd, but it is ≡ n", is the argument of `e1`'s proof of its Lemma 3, "The layer event", applied to one multiset: the second instance's finding; I looked the place up after the report); the remark y ≤ K_same − 1; Theorem 5's list of shapes (read off the two texts' proofs); the correction of lead (b); programs and tests.

## 6. What I am least sure of, in the order in which a referee should attack

1. Theorem 6's numbers came from one program when the text was returned (since then the referee's own program gives the same eleven values) (x̄*(10) and x̄*(12) I also worked out shape by shape by hand before the program ran: the same (19 + 11 + 4)/512 and (72 + 39 + 14 + 1)/2048; nothing beyond twelve). Attack the rule for deeper levels, rule (M3) with σ ≠ 0, and the use of my own x̄*(r) inside bb(r) for even r; then recompute x̄*(10) = 17/256 by hand (the largest terms are, for q = 5, sizes (5,2,1,1,1): (1/4)(11/32)(1/4), and for q = 7, sizes (4,1,…,1): (1/32)(1/4)).
2. Theorem 6 is thinly tested above fourteen elements (2,790 multisets of sixteen to twenty: 1,960 random or structured, 530 of the kind of `test_deep.py`, 300 of `test_extra.py ns7`) and not at all from twenty-two on; for n ≥ 16 its largest term at q = 7 comes from shapes without single elements, which were tested with fourteen and sixteen elements only (`test_extra.py ns7`).
3. Lemma D's bookkeeping of depths (which multiset is s when the depths are equal: either naming is allowed; the tests take the smaller bound then).
4. Lemma B's 0.014671: a quoted theorem whose proof I did not read. Without it (y* = x*) Lemma D's last term grows; the crude product, which needs neither, still passes all 1275 pairs for both values of U.
5. Statement 7 uses the brief's rough form of the recursion; the true form is W3's. The tail beyond 100 is a hand estimate with room 0.0003.
6. ξ*(m) is taken from another text's output (`quarter/one/rec3-240.out`): since the referee's report, for the table of Theorem 6, the exact fractions of its lines "t_m <=" up to m = 30 (as returned: the decimals of its lines "xi =" for m ≥ 25, with 10⁻⁸ added); beyond thirty, where only the check of statement 7 uses them, still those decimals. β(8) = 39/128 is used without its proof (read since the report only as far as case (a) of L_5).

## 7. What I tried that failed, and what is not done

- **Exact x_n for n ≥ 10: not found.** The union bound adds the worst shapes of the tree of 3, of 5 and of 7, which are different multisets (for six and eight the texts show the events exclude one another; for ten I did not try).
- **No concentration bound for a slice.** I wanted P(s_T = w) ≤ c_|T| for the last subclass of a group without single elements (Sperner). It holds for a fixed root x, but x depends on the signing, and the union over x is not bounded this way. Hence the crude rules (P), (E2) for q ≥ 7, which carry 0.016 to 0.032 of x̄*(n) for n ≥ 16.
- **A recursion on the tree of 3 with values in ℤ[η]** (the analogue for every odd modulus of the recursion of `quarter/one`): the first-level event Q_0(η) = Q_1(η) = Q_2(η) with m > 1 already has share 1/32 for six elements (classes of sizes 4, 1, 1); I did not find a closed rule and took the sorting by the largest prime instead.
- Sums modulo 3 for a prime q ≥ 7 (false, example in rule (M3)).
- The run of the table to n = 40 did not end within ten minutes and was stopped; no result. The table ends at 30.
- My first fallback for ξ*(m) at sizes that `rec3-240.out` does not list (c_m/2) made two false failures at (2, 42), (2, 44); replaced by min(c_m/2, 309/8192).
- A run of `test_deep.py` with thirteen elements stopped at my check z = c_n, which is written for even n only; not a failure of a lemma (the lemmas are for even n).
- Not done: the cases of equality for eight elements; x_n for n ≥ 32 other than ξ* + 0.118569; any joint bound for P(G) better than the product form.

## 8. Files (all in `/home/agent3/lean/lift-check/even/kwall/w1/`)

`w1_bounds.py` (Theorem 6, h*; `bounds-30.out`), `test_w1.py`, `run_tests.sh` (`test-q1.out`, `test-q2.out`, `test-q3.out`, `test-done.txt`), the later runs `test-rnd-*.out`, `test_deep.py` (`test-deep-*.out`), `count_met.py` (`count_met.out`), `test_extra.py` (`test-extra-ns7.out`, `test-extra-ypairs.out`), `values68.py` (`values68.out`), `wall_check.py` (`wall_check-30-U0183225.out`, `wall_check-30-U0422.out`, `wall_check-U0183225.out`), `result.md`. After the referee's report: `after_referee.py` (`after_referee-U0183225.out`, `after_referee-U0422.out`), `apply_referee.py`, `apply_referee2.py`, `apply_referee3.py` (the edits of §9, made from lists of old and new wordings; they ran once and are kept as a record), `result.as-returned.md` (the text as returned, read-only, not mine to write). Commands: `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python <program> <arguments>`. Nothing of mine is left running.

## 9. Changes after the referee's report (28 November 2026, made between 23:57 and 23:59 UTC; the list of files in §8 completed at 00:00 UTC on 29 November)

The referee's report is `../report-referee-w1.md`; its nine required changes are made, under its numbers, word for word where it gives words. No statement, constant or proof step is changed beyond them, with these exceptions that the changes themselves bring: the three values of Theorem 6's table at 26, 28, 30 are now exact fractions (they are slightly BELOW the values my program had, see change 3; statement 7's numbers do not change); in Lemma D the deeper multiset is called e instead of d; the row of decimals is rounded up throughout. What I checked myself before writing: the three places of `quarter/three` (change 1); the three exact fractions, the counts 78 and 45, the example on Z_45 and "c_r + x̄*(r) ≤ 5/16" (`after_referee.py`); that `keven/e1/result.md` and `result.final.md` are identical; the place "The layer event" in `e1`. What I took from the report without repeating it: its recomputation of h* with the texts' bounds alone (change 2); "h*_s ≤ c_s for every even n ≤ 100" (change 5); its larger values of x̄ (change 8); all the counts of its tests (§3). The programs (`w1_bounds.py`, `wall_check.py`, the tests) are untouched: they still call the deeper multiset d and still read the decimals of ξ*. Each change below: place, old wording, new wording. The referee read them at a second look on 29 November 2026 (by its own diff of the text as returned against the changed text, 23 places by its count). Its verdict, in its words: "pass with sentences to replace. All nine required changes are in, in my words where I gave words, and right. No statement, constant or proof step is changed beyond them and the three exceptions the author names. Three sentences need replacing, one of them my own, and two "not yet read" lines are out of date once this look is recorded." Its replacements are made and listed at the end of this section ("After the referee's second look"); it has not read them as made.

**1. Three credits in §5, and §4 on what I had read.**

1.1 *Place:* §5, the item on `quarter/three` and "Mine in Theorem 6". *Old:*

> *`quarter/one`'s:* the congruence modulo 3 of rule (M3) (its Lemma R). Mine in Theorem 6: the whole outside O is a bad multiset (bb(R) for its 1/2); t3 for q = 5; (M3) and (E2) used together with σ ≠ 0 when R = 0; the bound for deeper levels; the induction on n; the table.

*New:*

> From `quarter/three`: also the bound on powers of 3 for the subclasses at q = 5 (its proof of β(8), case (a) of L_5), the induction on the number of elements (its Theorem 6), and for q = 5 the case of five pairs with R = 0. (My addition from the record: Proposition 5's statement leaves out "bad at 1" in two cases, sizes (2,2,2,2,2) and (4,2,2,2,2) with R = 0; so the use of σ ≠ 0 when R = 0 is its idea in those two shapes.) *`quarter/one`'s:* the congruence modulo 3 of rule (M3) (its Lemma R). Mine: the outside as one bad multiset; t3 made a rule for every shape at q = 5; (M3) with σ ≠ 0; (E2) for every q; the bound for deeper levels; the induction carried to thirty elements for the event σ ≠ 0; the table. (Neither the referee nor I searched the other texts for "the outside is a bad multiset".)

1.2 *Place:* §4, the item on `quarter/three`. *Old:*

> Remark 6.1 (read). β(8) = 39/128: used; proof NOT read. Its Theorem 7 and §7 on: not read.

*New:*

> Remark 6.1 (read). β(8) = 39/128: used; its proof was NOT read when this text was written, and neither was its proof of β(6). So I did not know the two places the referee names: in the proof of β(6), "x has order 3^j (3 is the only prime below 5)"; in the proof of β(8), case (a) of L_5, "Given v the share of such ε|T is at most c(5) + E3(5) = 3/16 (bad at a power of 3; Proposition 3)", which is rule (S) with t3. I HAD read Proposition 5 with its exception for five pairs and the proof line of its Theorem 6 ("Induction on m; the hypothesis BB(r) ≤ 1/2 for r < m of Proposition 5 holds by the table"), and still listed the induction on n and the use of σ ≠ 0 for five pairs as mine: wrong, corrected in §5. After the referee's report I read these places (the proof of β(6); the proof of β(8) as far as case (a) of L_5; Theorem 6's proof line; Proposition 5's statement and its case of five pairs again). The rest of the proof of β(8), its Theorem 7 and §7 on: not read.

**2. Lemma C's "Given".**

2.1 *Place:* statement 3 (Lemma C), "Given". *Old:*

> *Given:* nothing for the inequality; the texts' values and bounds of β for the numbers.

*New:*

> *Given:* nothing for the inequality; for the table, the texts' values of β(r) for r ≤ 8 and bounds for odd r, and Theorem 6 of this text for even 10 ≤ r ≤ 30 (without it the equality holds for n ≤ 20 and fails for 22 ≤ n ≤ 36). (By the referee's recomputation, which I did not repeat: with the texts' bounds alone the table equals c_(n−2)/2 for n ≤ 20 and not for 22 ≤ n ≤ 36, and beyond 36 it depends on which of the texts' bounds is taken for 28 and 30; with 47/128 for every even r ≥ 10 it is equal only for n ≤ 14.)

2.2 *Place:* §4, the item on `quarter/one` (a sentence added after it). *Old:*

> I read the whole text, its proofs once, and did not rerun its recursion.

*New:*

> I read the whole text, its proofs once, and did not rerun its recursion. (Of this text itself: Lemma C's table h*(n) uses Theorem 6, through bb(r) for even 10 ≤ r ≤ 30, and not only the texts' bounds; the "Given" of statement 3 as returned did not say so.)

**3. The table of Theorem 6 at 26, 28, 30.**

3.1 *Place:* statement 6, table, row of exact values. *Old:*

~~~
| x̄*(n) | 17/256 | 63/1024 | 289/4096 | 631/8192 | 10659/131072 | 24421/262144 | 96611/1048576 | 812941/8388608 | | | |
~~~

*New:*

~~~
| x̄*(n) | 17/256 | 63/1024 | 289/4096 | 631/8192 | 10659/131072 | 24421/262144 | 96611/1048576 | 812941/8388608 | 3232973/33554432 | 12892379/134217728 | 53795249/536870912 |
~~~

3.2 *Place:* statement 6, table, row of decimals. *Old:*

~~~
| decimal | 0.066406 | 0.061523 | 0.070557 | 0.077026 | 0.081322 | 0.093159 | 0.092135 | 0.096910 | 0.096350 | 0.096056 | 0.100201 |
~~~

*New:*

~~~
| decimal, rounded up | 0.066407 | 0.061524 | 0.070557 | 0.077027 | 0.081322 | 0.093159 | 0.092136 | 0.096911 | 0.096351 | 0.096056 | 0.100202 |
~~~

3.3 *Place:* statement 6, the sentence after the table. *Old:*

> (26, 28, 30: decimals rounded up, because ξ*(m) for m ≥ 26 is read as a decimal from `quarter/one/rec3-240.out`.)

*New:*

> (The decimals of the second row are now rounded up in the sixth place, all eleven. As returned, the text gave for 26, 28, 30 only the decimals 0.096350, 0.096056, 0.100201 and called them "rounded up"; they were rounded to the nearest, and the first and the third lie below what is proved. What my program had done: `w1_bounds.py` read ξ*(m) for m ≥ 25 as decimals from the lines "xi =" of `quarter/one/rec3-240.out` and added 10⁻⁸, so its own values were above the exact ones by about 10⁻⁸, and `bounds-30.out` prints them to six places, to the nearest. The same file has t_m (= c_m + ξ*(m) for even m, = ξ*(m) for odd m) as exact fractions in its lines "t_m <=": ξ*(26) = 65153/2097152, ξ*(28) = 995547/33554432, ξ*(30) = 7715581/268435456. With them the three values are the exact fractions of the table: the referee's, and recomputed by me (`after_referee.py` → `after_referee-U0183225.out`, `after_referee-U0422.out`). No number of statement 7 changes: with the exact values `wall_check.py 30 100 U` prints the same 27 lines as before for both values of U; besides `bounds-30.out`, the output `wall_check-U0183225.out` (the run with Theorem 6 up to 26 only) uses the value at 26; both stand as they ran and were not rerun.)

3.4 *Place:* §8, the list of files. *Old:*

> `wall_check.py` (`wall_check-30-U0183225.out`, `wall_check-30-U0422.out`, `wall_check-U0183225.out`), `result.md`.

*New:*

> `wall_check.py` (`wall_check-30-U0183225.out`, `wall_check-30-U0422.out`, `wall_check-U0183225.out`), `result.md`. After the referee's report: `after_referee.py` (`after_referee-U0183225.out`, `after_referee-U0422.out`), `apply_referee.py`, `apply_referee2.py`, `apply_referee3.py` (the edits of §9, made from lists of old and new wordings; they ran once and are kept as a record), `result.as-returned.md` (the text as returned, read-only, not mine to write).

3.5 *Place:* §6, item 6 (a sentence that leaned on the old fact; found by grep after the changes above). *Old:*

> 6. ξ*(m) for m ≥ 26 is read as a decimal from another text's output; β(8) = 39/128 is used without its proof.

*New:*

> 6. ξ*(m) is taken from another text's output (`quarter/one/rec3-240.out`): since the referee's report, for the table of Theorem 6, the exact fractions of its lines "t_m <=" up to m = 30 (as returned: the decimals of its lines "xi =" for m ≥ 25, with 10⁻⁸ added); beyond thirty, where only the check of statement 7 uses them, still those decimals. β(8) = 39/128 is used without its proof (read since the report only as far as case (a) of L_5).

**4. The paragraph on the brief's error.**

4.1 *Place:* head, the paragraph "An error in the brief". *Old:*

> With these numbers lead (b) does not fail at three pairs only: of the 1275 pairs n_1 ≤ n_2 ≤ 100 it fails at 93 (crude product) and still at 63 with the depth lemma below (`wall_check-30-U0183225.out`, lines C, D; worst −0.035 at (16, 16)). So the wall needs

*New:*

> With these numbers, by `quarter/one`'s chain, lead (b) does not fail at three pairs only: of the 1275 pairs n_1 ≤ n_2 ≤ 100 it fails at 93 (crude product; worst −0.035 at (16, 16)) and still at 63 with the depth lemma below (Lemma D; worst −0.024 at (2, 16)) (`wall_check-30-U0183225.out`, lines C, D). For ten and twelve elements the texts have better bounds: Remark 6.1 of `quarter/three` (83/256 and 615/2048, which this text itself quotes in Theorem 6) gives x ≤ 5/64 and 153/2048. With these the failing pairs are 78 (crude product) and 45 (Lemma D), not 93 and 63 (the referee's counts; recounted by `after_referee.py`: the same, with the same two worst pairs). So the wall needs

**5. Lemma D's form with bounds.**

5.1 *Place:* statement 4 (Lemma D), whole. *Old:*

~~~
**4. Lemma D (two classes at a common d; the analogue of the third text's Lemma 5).** Let B_1, B_2 be on Z_M with disjoint signs, n_1, n_2 even, and name them s, d so that δ(B_s) ≤ δ(B_d). Then
 P(G) ≤ h_s·x_d + x_s·(z_d + x_d) + [δ(B_s) ≥ 1]·(c_(n_s) − h_s)·y_d,
with h, x, y, z the numbers of §0 of each multiset. P(Z) ≤ z_1·z_2 ≤ c_(n_1)c_(n_2); P(Z) = c_(n_1)c_(n_2) if both depths are ≥ 1 (and 3 | M), and P(Z) ≤ h_s·c_(n_d) if δ(B_s) = 0. So with bounds x ≤ x*, h ≤ h*, y ≤ y* ≤ x*:
 **P(G) ≤ max over the two ways to name s, d of x*_s·c_d + x*_s·x*_d + h*_s·x*_d + (c_s − h*_s)·y*_d**,
against the crude x_1c_2 + c_1x_2 + x_1x_2 of the brief; the gain is (c_s − h*_s)(x*_d − y*_d), about half of one of the two main terms. *Given:* Lemmas A, C; nothing else.
~~~

*New:*

~~~
**4. Lemma D (two classes at a common divisor; the analogue of the third text's Lemma 5).** Let B_1, B_2 be on Z_M with disjoint signs, n_1, n_2 even, and name them s, e so that δ(B_s) ≤ δ(B_e) (as returned the second was called d, a letter that also names a divisor; it is e now, here and in the proof). Then
 P(G) ≤ h_s·x_e + x_s·(z_e + x_e) + [δ(B_s) ≥ 1]·(c_(n_s) − h_s)·y_e,
with h, x, y, z the numbers of §0 of each multiset. P(Z) ≤ z_1·z_2 ≤ c_(n_1)c_(n_2); P(Z) = c_(n_1)c_(n_2) if both depths are ≥ 1 (and 3 | M), and P(Z) ≤ h_s·c_(n_e) if δ(B_s) = 0. So with bounds x ≤ x*, h ≤ h*, y ≤ y*, where h*_s ≤ c_s (true for Lemma C's h*: checked by the referee for every even n ≤ 100; in general take min(h*, c_n)):
 **P(G) ≤ max over the two ways to name s, e of x*_s·c_e + x*_s·x*_e + h*_s·x*_e + (c_s − h*_s)·y*_e**,
against the crude x_1c_2 + c_1x_2 + x_1x_2 of the brief; the gain is (c_s − h*_s)(x*_e − y*_e), about half of one of the two main terms. The case δ(B_s) = 0 has no last term in the true bound; the form with bounds covers it only because (c_s − h*_s)·y*_e ≥ 0 is added. The maximum over the two ways to name cannot become a minimum: under the wrong naming the inequality fails. Example (found by the referee's second instance; evaluated by me, `after_referee-U0183225.out`: the same three numbers): on Z_45, {39, 10, 37, 38, 42, 35} (depth 0) and {27, 24, 33, 15, 12, 6} (depth 1) have P(G) = 40/4096; the bound is 60/4096 with the first as s and 20/4096 with the second. *Given:* for the inequality with the true h, x, y, z: Lemma A only; for the form with bounds also Lemma C (h*), Lemma B (y*) and Theorems 5, 6 (x*).
~~~

5.2 *Place:* §2, proof of Lemma D, whole (the deeper multiset is e; the last sentences rewritten). *Old:*

~~~
**Lemma D.** Let δ_s ≤ δ_d and let both be flat at d = 3^i·m, i ≥ 1, 3 ∤ m. If i ≤ δ_s: both are flat at m (Lemma A); if m = 1 both sums are 0 and the signing is not in G; if m > 1 it is in N_s ∩ N_d, and δ_d ≥ δ_s ≥ 1 gives N_d ⊆ F_d. If i > δ_s: it is in H_s ∩ F_d. With Z_0 = {σ_s = σ_d = 0}:
 G ⊆ ((H_s ∩ F_d) ∖ Z_0) ∪ (((N_s ∖ H_s) ∩ N_d) ∖ Z_0), the second set only if δ_s ≥ 1.
 P of the first = (h_s + χ_s)(z_d + x_d) − h_s·z_d = h_s·x_d + χ_s·(z_d + x_d). P of the second ≤ P(N_s ∖ H_s, σ_s ≠ 0)·P(F_d) + P(σ_s = 0, not H_s)·P(N_d, σ_d ≠ 0) = y′_s·(z_d + x_d) + (c_s − h_s)·y_d. And χ_s + y′_s = P((H_s ∪ N_s), σ_s ≠ 0) = x_s when δ_s ≥ 1; χ_s = x_s when δ_s = 0. This is the claim. P(Z) ≤ P(F_1, σ_1 = 0)·P(F_2, σ_2 = 0) = z_1z_2; z = c or z = h by Lemma A; if both depths are ≥ 1 both are flat at 3 whenever both sums are 0. For the form with bounds: the right side is h_s(x_d − y_d) + c_s·y_d + x_s(z_d + x_d), increasing in each of h_s, x_s, x_d, y_d, z_d because y_d ≤ x_d (when δ_d ≥ 1) and h*_s ≤ c_s. ∎
~~~

*New:*

~~~
**Lemma D.** Let δ_s ≤ δ_e and let both be flat at d = 3^i·m, i ≥ 1, 3 ∤ m. If i ≤ δ_s: both are flat at m (Lemma A); if m = 1 both sums are 0 and the signing is not in G; if m > 1 it is in N_s ∩ N_e, and δ_e ≥ δ_s ≥ 1 gives N_e ⊆ F_e. If i > δ_s: it is in H_s ∩ F_e. With Z_0 = {σ_s = σ_e = 0}:
 G ⊆ ((H_s ∩ F_e) ∖ Z_0) ∪ (((N_s ∖ H_s) ∩ N_e) ∖ Z_0), the second set only if δ_s ≥ 1.
 P of the first = (h_s + χ_s)(z_e + x_e) − h_s·z_e = h_s·x_e + χ_s·(z_e + x_e). P of the second ≤ P(N_s ∖ H_s, σ_s ≠ 0)·P(F_e) + P(σ_s = 0, not H_s)·P(N_e, σ_e ≠ 0) = y′_s·(z_e + x_e) + (c_s − h_s)·y_e. And χ_s + y′_s = P((H_s ∪ N_s), σ_s ≠ 0) = x_s when δ_s ≥ 1; χ_s = x_s when δ_s = 0. This is the claim. P(Z) ≤ P(F_1, σ_1 = 0)·P(F_2, σ_2 = 0) = z_1z_2; z = c or z = h by Lemma A; if both depths are ≥ 1 both are flat at 3 whenever both sums are 0. For the form with bounds, in this order. If δ_s ≥ 1 (then δ_e ≥ 1 and the true y_e ≤ x_e, because N_e ⊆ F_e): the right side is h_s(x_e − y_e) + c_s·y_e + x_s(z_e + x_e); first replace h_s by h*_s (the true x_e − y_e is ≥ 0); then, because h*_s ≤ c_s, the expression h*_s·x_e + (c_s − h*_s)·y_e + x_s(z_e + x_e) is increasing in each of x_s, x_e, y_e, z_e, which are replaced by x*_s, x*_e, y*_e, c_e. The hypothesis "y* ≤ x*" of the text as returned is not needed. If δ_s = 0: the true bound h_s·x_e + x_s(z_e + x_e) has no last term and is at most h*_s·x*_e + x*_s(c_e + x*_e); the form with bounds adds (c_s − h*_s)·y*_e ≥ 0 to it. ∎
~~~

**6. Theorem 5's wording.**

6.1 *Place:* statement 5 (Theorem 5), first sentence. *Old:*

> sup x(B) = sup x̄(B) = 1/32 for n = 6 and for n = 8, on every odd modulus; y = 0 and x = x̄ for n ≤ 8.

*New:*

> x(B) ≤ x̄(B) ≤ 1/32 for n = 6 and for n = 8 on every odd modulus, and 1/32 is attained only when 3 | M (for 3 ∤ M, x = 0); so sup x(B) = sup x̄(B) = 1/32 over the odd moduli; y = 0 and x = x̄ for n ≤ 8.

6.2 *Place:* statement 5, the three shapes. *Old:*

> (α) for some i ≥ 1 all six elements in one class modulo 3^(i−1), two in each class modulo 3^i; (β) two classes modulo 3^(i−1) with three elements each, one in each class modulo 3^i; (γ) for some j ≥ 1 the six elements in one class modulo 5^(j−1) with sizes (2, 1, 1, 1, 1) modulo 5^j, the four single elements congruent modulo some 3^i, i ≥ 1, and the pair

*New:*

> (α) for some i ≥ 1 with 3^i | M all six elements in one class modulo 3^(i−1), two in each class modulo 3^i; (β) for some i ≥ 1 with 3^i | M two classes modulo 3^(i−1) with three elements each, one in each class modulo 3^i; (γ) for some j ≥ 1 with 5^j | M the six elements in one class modulo 5^(j−1) with sizes (2, 1, 1, 1, 1) modulo 5^j, the four single elements congruent modulo some 3^i, i ≥ 1, 3^i | M, and the pair

6.3 *Place:* §2, proof of Theorem 5, the parenthesis on the test. *Old:*

> and on 20,000 random ones on each of Z_45, Z_135, Z_315.)

*New:*

> and on 20,000 structured ones (the kinds of `test_w1.py`'s generator; about a quarter of them have x > 0) on each of Z_45, Z_135, Z_315.)

6.4 *Place:* §3, the item on `values68.py`. *Old:*

> (Z_15, Z_27 exhaustive; 20,000 random on Z_45, Z_135, Z_315: only (0,0,0) and (1/32,1/32,0))

*New:*

> (Z_15, Z_27 exhaustive; 20,000 structured ones, as said in the proof of Theorem 5, on Z_45, Z_135, Z_315: only (0,0,0) and (1/32,1/32,0))

**7. Wording in the proof of Theorem 6.**

7.1 *Place:* §2, Theorem 6, rule (S). *Old:*

> (ε|T, −v) is a bad signing of T ∪ {b_0}, bad at d″; given v its share is at most bq(r + 1)

*New:*

> (ε|T, −v) is a bad signing of T ∪ {b_0}, bad at d″ (for q = 5: bad at a power of 3, 1 included); given v its share is at most bq(r + 1)

7.2 *Place:* §2, Theorem 6, rule (M3). *Old:*

> x has order 3^k, and X ↦ 1 is a ring homomorphism ℤ[x] → F_3 (Φ_(3^k)(1) = 3); it maps s_T to σ_T mod 3.

*New:*

> x has order 3^k. For k ≥ 1, X ↦ 1 is a ring homomorphism ℤ[x] → F_3 (Φ_(3^k)(1) = 3 holds for k ≥ 1); it maps s_T to σ_T mod 3. For k = 0, x = 1 and the slices are the sums themselves.

7.3 *Place:* §2, Theorem 6, a deeper live level, the classes C_s. *Old:*

> so ε|C_s is a bad signing of C_s: |C_s| ≥ 2 and probability ≤ 1/2, for each s.

*New:*

> so ε|C_s is a bad signing of C_s, for each s: if some C_s has one element the event is empty (Remark 6.1 of `quarter/three`), and otherwise the share is at most β(|C_s|) ≤ 1/2.

7.4 *Place:* §2, Theorem 6, a deeper live level, λ and Top. *Old:*

> the signs of C_t give at most λ_q(sizes of G′; |C_t| − |G′|) with |C_t| ≤ n − 2(q − 1). If G′ lies outside the C_s: 2^(−q)·Top_q(n − 2q). So P(L_(q,i′))

*New:*

> the signs of C_t give at most λ_q(sizes of G′; |C_t| − |G′|), taken without the use of σ ≠ 0, with |C_t| ≤ n − 2(q − 1). If G′ lies outside the C_s: 2^(−q)·Top_q(n − 2q). Top_q(k) is non-decreasing in k by its definition; this is used twice (for |C_t| ≤ n − 2(q − 1) and for n − 2q ≤ n − 2(q − 1)). So P(L_(q,i′))

7.5 *Place:* §2, Theorem 6, "The numbers". *Old:*

> min(c_r + x̄*(r), 47/128) for even r ≥ 10, by induction on n (every bb used for n has an argument < n).

*New:*

> min(c_r + x̄*(r), 47/128) for even r ≥ 10, by induction on n (every bb used for n has an argument < n). Up to thirty elements the bound 47/128 is never the smaller one: c_r + x̄*(r) ≤ 5/16 for every even 10 ≤ r ≤ 30 (the referee's remark; `after_referee.py` finds the same, with equality at r = 10).

**8. The status line and the row "largest x̄ seen".**

8.1 *Place:* head, the status paragraph of the text as returned. *Old:*

> **Status.** One instance, begun 22:03 UTC by the clock of the machine, closed 22:57 UTC. Not refereed, not in Lean, read by no person, nothing searched in print (no network). Proofs by hand; Theorem 6 is a computed maximum over finitely many shapes (one program, no second implementation; the values for ten and twelve elements also by hand).

*New:*

> **Status (of the text as returned).** One instance, begun 22:03 UTC by the clock of the machine, closed 22:57 UTC. Not refereed when it was returned (since then by one fresh instance: the paragraph above), not in Lean, read by no person, nothing searched in print (no network). Proofs by hand; Theorem 6 is a computed maximum over finitely many shapes (as returned: one program of mine, no second implementation, the values for ten and twelve elements also by hand; since then a second program, written from the text's rules by the referee, gives the same eleven values).

8.2 *Place:* statement 6, table, the row "largest x̄ seen". *Old:*

~~~
| largest x̄ seen in my tests | 5/128 | 77/2048 | 9/256 | 137/4096 | 243/8192 | 3809/131072 | | | | | |
~~~

*New:*

~~~
| largest x̄ seen in my tests | 5/128 | 77/2048 | 9/256 | 137/4096 | 243/8192 | 3809/131072 | | | | | |
| largest x̄ seen in the referee's tests (its report) | | | | 277/8192 | 4123/131072 | 16167/524288 | 27669/1048576 | | | | |
~~~

8.3 *Place:* statement 6, the sentence "Not proved". *Old:*

> and more beyond, where my tests are few.

*New:*

> and more beyond, where my tests are few. The referee's aimed tests met larger values of x̄ than mine for sixteen, eighteen and twenty elements, and one for twenty-two (the table's last row); in its words: "These are all below 0.44·x̄*(n)."

8.4 *Place:* §6, item 1. *Old:*

> 1. Theorem 6's numbers come from one program (x̄*(10)

*New:*

> 1. Theorem 6's numbers came from one program when the text was returned (since then the referee's own program gives the same eleven values) (x̄*(10)

**9. Lemma B and the smaller credits.**

9.1 *Place:* statement 2 (Lemma B). *Old:*

> For n = 10 the value 1/512 is attained (five pairs in the five classes modulo 5). *Given:* for the number 0.014671, Theorem 2 (0) of `kconst/one/result.md` (K_same < 1.014671 on a modulus prime to 3); for n ≤ 8, Lemma 3a of `keven/e1/result.md`.

*New:*

> For n = 10 the value y = 1/512 occurs (five pairs in the five classes modulo 5). *Given:* for the number 0.014671, Theorem 2 (0) of `kconst/one/result.md` (K_same < 1.014671 on a modulus prime to 3); for n ≤ 8, Lemma 3a of `keven/e1/result.md` (the refereed text is `keven/e1/result.final.md`; the two files are identical by `cmp`).

9.2 *Place:* §5, the item on the third text. *Old:*

> - *The third text's:* the depth, and Lemmas 4, 5 on powers of 3. Lemma D's proof follows its Lemma 5;

*New:*

> - *The third text's:* the depth, with its (D1) and (D2), and Lemmas 4, 5 on powers of 3. Lemma A extends its (D1) and the step "H(B) = U(B′)" of its (D2) to every odd modulus. Lemma D's proof follows its Lemma 5;

9.3 *Place:* §5, "Mine". *Old:*

> - *Mine:* Lemmas A, B, C, D as stated;

*New:*

> - *Mine:* Lemma A as stated for every odd modulus (an extension of the third text's (D1) and (D2), as said above; not looked for in `e2`, which the brief names and I did not open); Lemmas B, C, D as stated (in Lemma B the step for n ≤ 8, "Lemma 3a, then Σ a_y is odd, but it is ≡ n", is the argument of `e1`'s proof of its Lemma 3, "The layer event", applied to one multiset: the second instance's finding; I looked the place up after the report);

9.4 *Place:* §4, the item on `keven/e1`. *Old:*

> - `keven/e1/result.md`: read §1 and the proofs of Lemmas 1, 2, 3a and of Theorem A (a);

*New:*

> - `keven/e1/result.md` (the refereed text is `result.final.md`; the two files are identical by `cmp`): read §1 and the proofs of Lemmas 1, 2, 3a and of Theorem A (a);

9.5 *Place:* §4, "Not opened". *Old:*

> - Not opened: `kconst/two`, `kconst/combination.md`, `keven/e2`, `keven/e3`, `quarter/two`;

*New:*

> - Not opened: `kconst/two`, `kconst/combination.md`, `keven/e2` (the brief names it; so Lemma A was not looked for there, as the referee notes), `keven/e3`, `quarter/two`;

**Additions asked for by the coordinator (not among the nine).**

+.1 *Place:* §3, a new item before "NOT tested" (addition asked for by the coordinator, point (3)). *Old:*

> (nothing)

*New:*

> (the item "By the referee's report", four sub-items; not repeated here)

+.2 *Place:* head, a new first paragraph "Status after the referee's report" (addition asked for by the coordinator, point (2)). *Old:*

> (nothing)

*New:*

> (the paragraph; not repeated here)

+.3 *Place:* §3, the item "NOT tested" (it describes my tests only, and now stands after the referee's). *Old:*

> - NOT tested: Theorem 6 from twenty-two elements on;

*New:*

> - NOT tested by my programs (for what the referee's tests add, see the item above): Theorem 6 from twenty-two elements on;

**After the referee's second look (made at 00:09 UTC on 29 November 2026).** The second look is `../report-referee-w1-2.md`. Its verdict, in its words: "pass with sentences to replace. All nine required changes are in, in my words where I gave words, and right. No statement, constant or proof step is changed beyond them and the three exceptions the author names. Three sentences need replacing, one of them my own, and two "not yet read" lines are out of date once this look is recorded." Below are its five replacements under its numbers, made by `apply_second_look.py` from the strings shown; the line numbers are those of the text as it stood at the second look (kept by the coordinator as `result.as-at-second-look.md`). Where the same words also stood in an entry of this section, they are replaced there too, as the referee asks, so entries 2.1 and 3.3 above show the corrected words. Nothing else is changed. The referee has not read these replacements as made.

S1.1 *Place:* statement 3 (Lemma C), "Given" (line 26); the same words in entry 2.1 "New" of this section (line 180). *Whose sentence it corrects:* a sentence of the referee's own first report (the "Right wording" of its change 2, which I had copied word for word), corrected by the referee at its second look: in its words, it "contradicted the list beside it". *Old:*

> (without it the equality holds for n ≤ 20 only)

*New:*

> (without it the equality holds for n ≤ 20 and fails for 22 ≤ n ≤ 36)

S2.1 *Place:* statement 6, the note after the table (line 46); the same words in entry 3.3 "New" of this section (line 222). *Whose sentence it corrects:* mine. Before making it I looked at the head of `wall_check-U0183225.out` (and the program checks it): its first line has NMAX = 26 and its line of x*(n) has 26: 0.09635, so that run does use the value at 26; my list was not complete. The file was not rerun. *Old:*

> no other output of mine uses these three values except `bounds-30.out`, which stands as it ran

*New:*

> besides `bounds-30.out`, the output `wall_check-U0183225.out` (the run with Theorem 6 up to 26 only) uses the value at 26; both stand as they ran and were not rerun

S3.1 *Place:* the same note (line 46) and the same entry 3.3 "New" (line 222). *Whose sentence it corrects:* mine. *Old:*

> The same file has t_m = c_m + ξ*(m) as exact fractions

*New:*

> The same file has t_m (= c_m + ξ*(m) for even m, = ξ*(m) for odd m) as exact fractions

S4.1 *Place:* the head paragraph (line 3). *Whose sentence it corrects:* mine; not an error, out of date once the second look is recorded. *Old:*

> **The referee has not yet read them.**

*New:*

> The referee read them at a second look on 29 November 2026 (`../report-referee-w1-2.md`; by its own diff of the text as returned against the changed text, 23 places by its count). Its verdict, in its words: "pass with sentences to replace. All nine required changes are in, in my words where I gave words, and right. No statement, constant or proof step is changed beyond them and the three exceptions the author names. Three sentences need replacing, one of them my own, and two "not yet read" lines are out of date once this look is recorded." Its replacements are made (the end of §9, "After the referee's second look"); it has not read them as made.

S4.2 *Place:* the head of this section (line 152). *Whose sentence it corrects:* mine; out of date in the same way. *Old:*

> The referee has not read them.

*New:*

> The referee read them at a second look on 29 November 2026 (by its own diff of the text as returned against the changed text, 23 places by its count). Its verdict, in its words: "pass with sentences to replace. All nine required changes are in, in my words where I gave words, and right. No statement, constant or proof step is changed beyond them and the three exceptions the author names. Three sentences need replacing, one of them my own, and two "not yet read" lines are out of date once this look is recorded." Its replacements are made and listed at the end of this section ("After the referee's second look"); it has not read them as made.

S5.1 *Place:* the head paragraph, the account of the referee's limits (line 3): the second fragment that it names, added where it stands in its first report, after the sentence on `quarter/one`. *Whose sentence it corrects:* mine (my shortening; an addition the referee asks for). *Old:*

> "`quarter/one`: I read the statements of Theorems A, B, Q and Lemma R and the two output files; not their proofs";

*New:*

> "`quarter/one`: I read the statements of Theorems A, B, Q and Lemma R and the two output files; not their proofs. ξ* and t_m are taken from `rec3-240.out` as they stand";

S5.2 *Place:* the head paragraph, the account of the referee's limits (line 3): the first fragment that it names (it stands in its first report in the paragraph "How the work was split", not in its section 5; said so). *Whose sentence it corrects:* mine (the same shortening). *Old:*

> "Statement 7: arithmetic only. The recursion's form and the bound t_1 ≤ c_2(1 − c_1) were not checked." What its tests add to mine is in §3

*New:*

> "Statement 7: arithmetic only. The recursion's form and the bound t_1 ≤ c_2(1 − c_1) were not checked." And, from its paragraph on how the work was split, of the part that the second instance did: "I reread the proofs of Lemmas C and D line by line and recomputed h* myself, but did not rerun its tests". What its tests add to mine is in §3

S+.1 *Place:* the head paragraph, the time in its title (line 3). *Whose sentence it corrects:* mine; not among the referee's five: the time would be false once 4 and 5 are made. *Old:*

> wording last touched 23:59 UTC).

*New:*

> wording last touched 00:09 UTC on 29 November 2026, after the referee's second look).
