# K′ < 1.009809 on moduli prime to 3 (before: 1.014671), by a joint bound for a prime power pattern and the two-prime patterns that contain it; from below 1.0088354 by the second text's Theorem A with 𝒫 = {5, 7, 11}; nothing exact (role P2, a fresh instance, 29 November 2026)

**Status after the referee's report (added 29 November 2026, 03:08 UTC).** One fresh instance, briefed as a referee and, by the message that told me of it, briefed to assume that the text is wrong, has read the text as it was returned, on 29 November 2026 (the date of its report file, `../report-referee-p2.md`; its programs are in `../referee-p2/`; the returned text is kept as `result.as-returned.md`). By its report it worked with two copies of itself: "Main copy: every proof of §2 by hand; the attack on Lemma J." "Copy A: the sums and grouping of Theorems 1 and 2." "Copy B: Statement 3, the §7 examples, Lemma E7 by enumeration, credits." Its verdict, in its words: "I found no gap in any proof, no wrong number in a statement, and no decoration that breaks a bound. The nearest I came to Lemma J's bounds is a factor 8 where cells are not constant (the author had 16) and a factor 32 where all are constant. I require one overclaim to be withdrawn, one missing line in Lemma J′, one false side clause in Lemma J, and some wording and credits; none changes a theorem's number." In its table of verdicts: Statement 3 (d), hill-climb half: "Not reproduced."; Conjecture: "Not assessed." Not read or not checked, in its words (its section 5, whole): "The author's programs: none read or run. Its §3 counts agree with its `counts.out`, which I did read." "`first-version/` and the brief to the author; so the credits "from the brief" in §5 are unchecked." "Proofs in the quoted texts: only statements were used. I read the first text's Lemmas N, R, C, §5, §6, §7." "Lemma J with four or more cells, with a ≥ 3 or b ≥ 3, with primes above 11. Nothing in print." "Theorem 2 by counts (logic and arithmetic only); the hill-climb half of Statement 3 (d); the conjecture and its 10⁻¹⁶ expectation." "Copy B grepped the `keven` and `kwall` texts for the credit questions; nobody read them whole." And of its own tests with the prime 3, which are outside the claim: "The engine was not validated against the definitions for the prime 3." **Its eight required changes are made, and its three offered points are taken; they are listed, each with its place, the old wording and the new wording, in the new last section "Changes after the referee's report". No number of a statement, no constant and no step of an existing proof is changed.** Added to statements and proofs: the line for case (β) in the proof of Lemma J′ and the corrected side clause of Lemma J (both required), and the converse in Lemma J (i) with its proof in §2.2 (offered by the referee; not used in Theorems 1 and 2). Withdrawn: one sentence on the pattern 25. What its tests add to mine is in §3, "By the referee's report". **The referee read the changes at a second look and passed the text with sentences to replace; they are made.** The paragraph "Status" below is that of the text as returned, with change 4 made in it.

**Status (of the text as returned).** Written by one fresh instance between 01:02 and 02:02 UTC (clock of the machine). Not refereed, not in Lean, read by nobody. Proofs by hand. Tested by exact counts over all signings, with programs written here from the definitions (§3): Lemma J (i); Lemma J (ii) with J′, on planted and hand-built decorations (the exhaustive run of J (ii) has no positive case, so it tests (i) only); the values of Statement 3 (a), (c), (d). Not tested by counts: Lemma E7 (through its constant only) and Theorem 2 (by arithmetic only). Nothing searched in print (no network). **Not reached:** the exact value of K′; a recursion through the first layer of the least prime; anything for one prime (S_5 is role P1's). The tests of Lemma J (ii) never come nearer than a factor 16 to its bounds (§6, point 1): its constants are proved, not confirmed sharp, and a wrong constant inside that factor would not have been seen. The weights of Lemma J were sharpened once in the last quarter of an hour (the items "g constant" of §2.3); the text and outputs before that are in `first-version/` (there Theorem 1 had 1.010010), and the passage changed is the least reread.

Notation of the brief and of the first text (`kconst/one/result.md`): D a decoration of r elements on Z_L, L odd, B = D with one element 0 added, v_d, "new at d", cells of d (classes modulo d₀ = d/rad(d) occupied by B, the zero cell that of 0), k(d) their number, patterns d*, G(d*), N(d*). I write **N_d := { v_d is new at d and v_d ≡ r (mod 2) }** (an event of the signing), P_n(u) for the probability that n signs add up to u, c*_n = max over u ≠ 0 of P_n(u) (≤ 1/4 for even n ≥ 2). K′ := sup of K_same over the decorations on moduli prime to 3.

## 1. What is claimed

For a prime p and a ≥ 1 with p^a | L: the **blocks** of p^a are the classes modulo p^(a−1) occupied by B (the cells of p^a), the zero block is that of 0; the **subclasses** of a block are its p classes modulo p^a.

**Property NS(p, a)** (a property of D alone: "the level a of p is not silenced by parities"): (1) in every block other than the zero block the p subclasses hold numbers of elements of D of one parity; (2) the p − 1 subclasses of the zero block other than the class of 0 hold numbers of elements ≡ F_o (mod 2), where F_o is the number of blocks other than the zero block with an odd number of elements.

> **Lemma J (joint bound).** Let L be odd, p ≠ q primes ≥ 5, p^a·q^b | L (a, b ≥ 1), d = p^a·q^b, k = k(d), ε := 2^(−(p−2)).
> (i) If NS(p, a) fails, no signing has v_(p^a) existing with the parity of r; in particular N_(p^a) is empty. (Conversely, if NS(p, a) holds, some signing has v_(p^a) existing with the parity of r: NS is exactly that condition. The converse is the referee's offered point; it is not used in Theorem 1 or 2.)
> (ii) If NS(p, a) holds, then
> P(N_d) ≤ W_α(k) := (p − 1)·2^(−(p−2))·4^(−(q−2))·2^(−(k−1))·( 1 + [k ≥ 2]·ε + (k − 1)(1 + ε)/2 ).
> W_α is largest at k = 1: W_α(1) = (p − 1)·2^(−(p−2))·4^(−(q−2)) (1/2048 for p = 5, q = 7, where Lemma C of the first text has 1/256), W_α(2) = (3/4)(1 + ε)·W_α(1), and it decreases from there. More exactly: call a cell of d *constant* if its p rows (its parts in the p subclasses of its block) hold numbers of elements of one parity, r being added to the row of the class of 0 in the zero cell; if all cells are constant the bound is W_α(k); if not, it is W_β(k) := 2^(−(k−1))·2^(−(p−2))·4^(−(q−2)) ≤ W_α(k), and k ≥ 2.
> *Given:* the first text's (1.1) to (1.3), Lemma N, Lemma R, the bounds for one cell in the proof of its Lemma C (§4), (5.1) of its §5, and c*_n ≤ 1/4. The proof of the inequality does not use p, q ≥ 5; the monotony in k uses p ≥ 5. (For p = 3: W_α(2) = (9/8)·W_α(1), `checks_ref.out`.) Nothing with the prime 3 was tested by me, so I do not claim it.
>
> **Lemma J′ (p = 5, q = 7).** In (ii) with p = 5, q = 7: P(N_d) ≤ W′_α(k) := (1/2)·( H_6·2^(−(k−1))·(1 + [k ≥ 2]/8) + (9/8)(k − 1)·H_7·2^(−(k−2)) ), with H_6 = 4097/8388608, H_7 = 16385/134217728 (the largest values of Σ_(w ≠ 0) P_n(w)^6 and Σ_(w ≠ 0) P_n(w)^7 over even n ≥ 2, both at n = 4). W′_α(1) = 4097/16777216 = 0.000244… (the largest), W′_α(2) = 442449/2147483648 = 0.000206…, W′_α(3) = 294957/2147483648, decreasing. *Given:* Lemma J (ii) with the events (F1) to (F4) of its proof, and so all that Lemma J is given; Hölder's inequality for six and for seven sequences; c*_m = P_m(2) for even m, not increasing from m = 4 on. (This line "Given" is the referee's wording, given at its second look in answer to a question of mine; checked against the proof before it was added.)
>
> **Lemma E7.** For d = 7^i of pattern 7 (the first live level of 7): P(N_d) ≤ H_6 = 4097/8388608 (the first text's Lemma E°: 1/1024). *Given:* the first text's Lemma E°, Lemma N and (5.1); this is its Lemma E5 with 7 in place of 5.
>
> **Theorem 1.** For every decoration D on a modulus prime to 3: **K_same(D) < 1.009809.** So K′ ≤ 1.009809 (the first text's Theorem 2 (0): 1.014671). With Lemma J and E7, without J′: 1.010152; with J and J′ but the pattern 7 at the first text's 1/1024: 1.010297; with Lemma J alone: 1.010640.
> *Given:* the first text's §6 (K_same ≤ 1 + Σ over fully live d of P(N_d); a fully live d has k(d) ≥ G(d*) cells; different d have different patterns; its base weights, that is its Lemmas C, E°, E5; the tail 5.5·10⁻⁵ for the patterns with N ≥ 63, which is the bound of `root/one` §4) and Lemmas J, J′, E7 here. The sum: `sums_joint2.out`.
>
> **Theorem 2 (with a hypothesis on one prime).** Hypothesis H(q, c): K_same ≤ 1 + c for every decoration on Z_(q^A), every A. Under H(5, c₅) with 1/120 ≤ c₅ ≤ 0.0088: K′ ≤ 1 + c₅ + 0.000946710; for c₅ = 1/120 (the value if the chains of pairs are best for the prime 5): **K′ < 1.009281**. Adding H(7, 1/2016): 1.009273; adding H(11, κ_11) and H(13, κ_13): 1.009271. Without any hypothesis this is Theorem 1. *Given:* the hypotheses H(q, c_q) named in each line; beyond them only what Theorem 1 is given, with M_d in place of N_d. The sum: `sums_joint2.out`. (This line "Given" is the referee's wording, given at its second look in answer to a question of mine; checked against the proof before it was added.)
>
> **Statement 3 (from below; exact values).** (a) The product of the chains of pairs of depth 1 for 5 and 7 (20 elements on Z_35) has K_same = 264321/262144 = (129/128)(2049/2048) = 1.0083046 (all signings). (b) By the second text's Theorem A with 𝒫 = {5, 7, 11}: K′ ≥ (1 + κ_5)(1 + κ_7)(1 + κ_11) = 11621040299/11519262720 = **1.0088354247…** (*Given:* that theorem, in `kconst/two/result.md`: for a finite set 𝒫 of odd primes no nonempty subset of which has a vanishing signed sum, the product of the chains of pairs of depth a for the primes of 𝒫 has K_same = ∏ (1 + κ_p(a)) exactly, κ_p(a) = 2·4^(−(p−1))·(1 − 2^(−(p−1)a))/(1 − 2^(−(p−1))); here and in Theorem 2, κ_q is its limit 2·4^(−(q−1))/(1 − 2^(−(q−1))): κ_5 = 1/120, κ_7 = 1/2016, κ_11 = 1/523776, κ_13 = 1/8386560; the third text's Proposition C is then not needed. What I read of it, the statement and the lemma on the chain once more after the referee's report: its statement, its lemma on the chain with the proof, and its own proof, a few sentences on top of Proposition P; the proof of Proposition P I did not read.) By all signings I checked the formula only for 5 at depths 1 and 2 (129/128, 2065/2048), 7 at depth 1 (2049/2048) and the product (a). (c) An overlay of 5 and 7 loses against the product: the analogue of the third text's Proposition O (the four pairs that serve 5 in one class modulo 7, pairs in five other classes; 18 elements) has K_same = 132153/131072 = 1.0082474 < 1.0083046; it has 1/131072 at 35 (the product: 1/262144) and 7/16384 at 7 (the product: 8/16384). (d) No decoration that differs from the product (a) by moving one pair (340 decorations) or one element (340) has a larger K_same; among the 1,680 decorations on Z_35 with at most 20 elements met in a hill climb (which aimed at P(N_35), not at K_same) the largest K_same is again that of (a).
>
> **Conjecture.** K′ is the supremum over the products of chains of pairs for the primes ≥ 5. That supremum lies between 1.0088354247 (statement 3 (b)) and ∏ over q ≥ 5 of (1 + κ_q) < 1.0088355456. I have not determined it: with the prime 13 the relation 5 + 13 = 7 + 11 produces coincidences, so the second text's Theorem A does not apply as it stands; they concern signings at which the four chains for 5, 7, 11, 13 have two values at once, a share of κ_5κ_7κ_11κ_13 < 10⁻¹⁷, and I expect, without having checked it, that the supremum over products differs from ∏(1 + κ_q) by less than 10⁻¹⁶. Evidence for the conjecture: (c), (d); and that under NS the term at 35 is small (Lemma J) while without NS the term at 5 vanishes. It is thin: nothing above 22 elements was computed, nothing on three primes, and whether S_5 = 121/120 is P1's question, on which this conjecture depends.

**Not proved, said plainly.** K′ itself. Between 1.0088354 and 1.009809 lie 0.00097. Under H(q, κ_q) for q = 5, 7, 11, 13 there remain 0.00044 above ∏(1 + κ_q), of which: the pattern {5, 7} 0.000244 (W′_α(1); in the product (a) the term at 35 is 1/262144), the patterns {25, 7} 0.000052, {5, 49} 0.000018 and {25, 49} 0.000018 (the same weight as {5, 49}; `checks_ref.out`), the patterns with three primes 0.000011, the tails 0.000057 (the first text's allowance, not mine to lower), the rest in small two-prime patterns. Without the hypothesis the weight of the pattern 25 is 1/1024 where the chain has 1/2048: P(N_25) = 1/1024 is attained (level 1 silent), but there the divisor 25 adds 1/2048 to K_same, as in the chain; whether P(M_25) can exceed 1/2048 is open here (§7; M_d as in §2.7).

## 2. Proofs

### 2.1 The additive form (known; restated for use)

Let d = p^a q^b, g = pq, d₀ = p^(a−1) q^(b−1), and identify a place y ∈ Z_g of a cell with (i, x) = (y mod p, y mod q); with the first text's η, θ (orders p, q) ω^y = η^i θ^x. For a ∈ Q^(Z_g): **a ∈ K_g iff a_(i,x) = f_i + g_x for some f ∈ Q^p, g ∈ Q^q.** (By (1.3) for the prime p, a ∈ K_g iff the slices Σ_x a_(i,x) θ^x agree for all i; so Σ_x (a_(i,x) − a_(0,x)) θ^x = 0, and a rational relation among the powers of a primitive q-th root has constant coefficients: a_(i,x) − a_(0,x) = α_i. Take f = α, g_x = a_(0,x); integers if a is integral. The converse is Σ_i η^i = Σ_x θ^x = 0.) This is the first lines of the first text's proof of Lemma P′ (there g = 3p) and the second text's Lemma C2 ("the additive form"). The pair (f, g) is determined up to (f + t, g − t); "f constant", "f constant modulo 2", the differences f_i − f_j and the class φ_i := f_i + Σ_x g_x (mod 2) do not depend on t (q is odd).

By (1.2), v_d = v exists iff every cell c has κ^c_(i,x) = f^c_i + g^c_x (κ^c = s^c for c ≠ 0, κ^0 = s^0 + v at the place (0,0)). The q-common value of κ^c is Σ_i f^c_i η^i (zero iff f^c is constant), its p-common value Σ_x g^c_x θ^x (zero iff g^c is constant). So by Lemma N:

(2.1) on N_d some cell has f^c not constant, and some cell has g^c not constant.

**Rows.** An element b of the cell c at the place y has b ≡ c + d₀·y (mod d), so b mod p^a = (c mod p^a) + p^(a−1)·(q^(b−1)·y mod p): the row i = y mod p of a cell is its part in one subclass of its block, rows and subclasses in bijection, and the row 0 of the zero cell is its part in the class of 0 modulo p^a. Let n^c_i be the number of elements in the row i of the cell c. Summing κ^c over the row i:

(2.2) φ^c_i ≡ q·f^c_i + Σ_x g^c_x ≡ n^c_i + v·[c = 0, i = 0] (mod 2).

So on { v_d exists, v_d ≡ r } the cell c is constant (as defined in Lemma J) iff f^c is constant modulo 2, and which cells are constant is decided by D.

### 2.2 Lemma J (i)

For a prime power p^a (first text, §5): v_(p^a) exists iff every block c ≠ 0 has all its p subclass sums equal (to u_c) and the p − 1 subclasses of the zero block other than the class of 0 have equal sums (w); and (5.1): v ≡ r iff w ≡ F_o. A sum of n signs is ≡ n, so the numbers in the subclasses of a block c ≠ 0 are all ≡ u_c, and those of the zero block are ≡ w ≡ F_o: NS(p, a). ∎ (The zero-block half is, for p = 3, the first text's criterion for silence, §6b; the half for the other blocks is the parity line of its §5, "n^c_y ≡ u_c for all y".) *The converse.* Let NS(p, a) hold. Sign every subclass of a block other than the zero block, and every subclass of the zero block other than the class of 0, so that its sum is 1 if it holds an odd number of elements and 0 if an even number. By NS (1) every block c ≠ 0 has equal subclass sums; by NS (2) the zero block has the common sum w ∈ {0, 1} with w ≡ F_o; so v_(p^a) exists and v ≡ r by (5.1). (In the exhaustive and the planted runs every pair (D, p^a) with NS had such a signing: 10,889 pairs in the exhaustive run, 10,313 and 25,609 in the planted ones, the lines "NS true and the level not silent" of the outputs.)

### 2.3 Lemma J (ii)

Let NS(p, a) hold. *Step 1: in every block the vectors add up to a constant one.* Fix a block C and a subclass ρ of it; let N^C_ρ be the number of elements of D in ρ. Each such element lies in exactly one cell c ⊆ C of d, in the row that corresponds to ρ. By (2.2), on { v_d exists }: Σ over the cells c ⊆ C of φ^c_ρ ≡ N^C_ρ + v·[C the zero block, ρ the class of 0]. For C ≠ 0 this is the same for all ρ by NS (1). For the zero block: r ≡ N^0_0 + (p − 1)F_o + F_o ≡ N^0_0 + F_o (NS (2); the blocks C ≠ 0 add F_o), so if v ≡ r the sum at the class of 0 is N^0_0 + r ≡ F_o, the same as at the other subclasses by NS (2). So on { v_d exists, v_d ≡ r }, **in every block the vectors φ^c ∈ F_2^p of its cells add up to a constant vector.** A constant cell has a constant vector; hence no block has exactly one cell that is not constant. Either (α) all cells of d are constant, or (β) at least two cells are not; D decides.

*Step 2: case (β).* Two cells c₁, c₂ have f not constant modulo 2, hence not constant: on the event κ^(c₁), κ^(c₂) are relations with a nonzero q-common value, so q ∈ A(O_(c₁)), A(O_(c₂)) (A(O_0*) for the zero cell), and by (2.1) p lies in A of some cell. With the first text's count in the proof of Lemma C (P(v_d exists) ≤ 2^(−E), E = Σ_(c ≠ 0) rk(O_c) + rk(O_0*) − 1) and Lemma R: E ≥ (k − 1) + 2(q − 2) + (p − 2). So P(N_d) ≤ 2^(−(k−1))·2^(−(p−2))·4^(−(q−2)) = W_β(k), and k ≥ 2.

*Step 3: case (α).* On N_d every f^c is constant modulo 2, and by (2.1) some cell c* has f^(c*) not constant: f^(c*)_i − f^(c*)_0 = a for some row i ≠ 0 and some even a ≠ 0 (the row "0" of a cell c* ≠ 0 is any fixed row). I bound the event for each pair (c*, i) and add up: p − 1 rows i, k cells c*. The p − 2 rows of c* other than 0 and i are its *further rows*; let e be the number of them that hold at least one element.

(F1) *Two rows.* Since κ_(i,x) − κ_(0,x) = a for every column x (for c* = 0: every x ≠ 0, the place (0,0) carrying v), the differences s_(i,x) − s_(0,x) of the sums at the two places of a column are all equal to a; they are independent over the columns, the one of column x being distributed as a sum of m_x = n_(i,x) + n_(0,x) signs, and P_m(a) ≤ 1/4 for even a ≠ 0 (zero unless m is even and ≥ 2). So this has probability at most Σ_(a ≠ 0) ∏_x P_(m_x)(a) ≤ 4^(−(Q−1)), Q the number of columns used: **4^(−(q−2)) for the zero cell, 4^(−(q−1)) for another cell.** It concerns the signs of the rows 0 and i of c* only.

(F2) *A further row that is occupied costs 1/2.* Let j be such a row. Given the signs of the rows 0 and i, the additive form needs an integer a_j with s_(j,x) = τ_x + a_j for all x ∈ Z_q, where τ is fixed by those signs (τ_x = s_(0,x); for c* = 0: τ_x = s_(0,x) for x ≠ 0 and τ_0 = s_(i,0) − a). Its conditional probability is Σ_a ∏_x P_(n_(j,x))(τ_x + a) ≤ 1/2: if two places x₀, x₁ of the row are occupied, it is at most Σ_a P_(n_(j,x₀))(τ_(x₀) + a)·P_(n_(j,x₁))(τ_(x₁) + a) ≤ max_u P_(n_(j,x₁))(u) ≤ 1/2; if only x₀ is, the empty places allow at most one a, and the term is at most max_u P_(n_(j,x₀))(u) ≤ 1/2. Different rows carry different signs, so the e occupied further rows cost 2^(−e) together, whatever g is.

(F3) *If a further row is empty, g^(c*) is constant* (0 = f_j + g_x for all x; in the zero cell the further rows are not the row 0, so the place of v is not in them). So "g^(c*) not constant" is possible only if e = p − 2.

(F4) *The other cells.* Every cell c ≠ 0 needs κ^c ∈ K_g, of probability at most 2^(−rk(O_c)) ≤ 1/2, and at most 2^(−(p−1)) if p ∈ A(O_c) (Lemma R); the zero cell costs at most 2^(−(rk(O_0*) − 1)), which is at most 2^(−(p−2)) if p ∈ A(O_0*) (first text, §4). The cells are independent. (As in the first text's Lemma C: an event that requires a cell with g not constant among certain cells is contained in { κ^c ∈ K_g for those cells }, and IF it is not empty, p lies in A of one of them and the ranks are as said; if it is empty there is nothing to bound.)

 - *c* = 0, g^0 not constant* (only if e = p − 2): (F1)·(F2)·(the k − 1 other cells) ≤ 4^(−(q−2))·2^(−(p−2))·2^(−(k−1)).
 - *c* = 0, g^0 constant:* by (2.1) some cell c′ ≠ 0 has g^(c′) not constant (so k ≥ 2), and the cells other than 0 cost at most 2^(−(p−1))·2^(−(k−2)) together: ≤ 4^(−(q−2))·2^(−e)·2^(−(p−1))·2^(−(k−2)).
 Together, for the pair (0, i): if e = p − 2, at most 4^(−(q−2))·2^(−(p−2))·2^(−(k−1))·(1 + [k ≥ 2]·ε); if e < p − 2 only the second item, at most 4^(−(q−2))·2^(−(p−2))·2^(−(k−1)). In both cases at most the former.
 - *c* ≠ 0, g^(c*) not constant* (only if e = p − 2): ≤ 4^(−(q−1))·2^(−(p−2))·2^(−(k−2)) (the zero cell: at most 1; the k − 2 other cells: 1/2 each).
 - *c* ≠ 0, g^(c*) constant:* some other cell (the zero cell or a c′) has g not constant, so the cells other than c* cost at most 2^(−(k−2))·2^(−(p−2)) together: ≤ 4^(−(q−1))·2^(−e)·2^(−(p−2))·2^(−(k−2)).
 Together, for a pair (c*, i), c* ≠ 0: at most 4^(−(q−1))·2^(−(p−2))·2^(−(k−2))·(1 + ε).

Adding up over the p − 1 rows i, the zero cell and the k − 1 other cells, with 4^(−(q−1))·2^(−(k−2)) = 4^(−(q−2))·2^(−(k−1))/2: P(N_d) ≤ (p − 1)·2^(−(p−2))·4^(−(q−2))·2^(−(k−1))·(1 + [k ≥ 2]ε + (k − 1)(1 + ε)/2) = W_α(k). Since W_β ≤ W_α, (ii) holds in both cases. Monotony: W_α(2)/W_α(1) = (3/4)(1 + ε) < 1 for p ≥ 5, and for k ≥ 2, W_α(k) is proportional to 2^(−k)(k + 1), ratio (k + 2)/(2(k + 1)) < 1. ∎

### 2.4 Lemma J′

In (F1) use Hölder's inequality for Q sequences instead of P ≤ 1/4: Σ_(a ≠ 0) ∏_x P_(m_x)(a) ≤ ∏_x (Σ_(a ≠ 0) P_(m_x)(a)^Q)^(1/Q) ≤ max over even m ≥ 2 of h_Q(m), h_Q(m) := Σ_(a ≠ 0) P_m(a)^Q (only even m_x ≥ 2 give a nonzero product). For q = 7: Q = 6 in the zero cell and Q = 7 in another cell. h_6(2) = 1/2048, h_6(4) = 4097/8388608, h_6(6) < 3.33·10⁻⁴, h_6(8) < 2.23·10⁻⁴, and for m ≥ 10: h_6(m) ≤ (c*_m)^5 ≤ (c*_10)^5 = (210/1024)^5 < 3.63·10⁻⁴; so H_6 = h_6(4). h_7(2) = 1/8192, h_7(4) = 16385/134217728, h_7(6) < 7.8·10⁻⁵, h_7(8) < 4.9·10⁻⁵, and (c*_10)^6 < 7.5·10⁻⁵; so H_7 = h_7(4) (`consts_p2.out`; c*_m = P_m(2) decreases from m = 4 on: the second text's line "P_(n+2)(2)/P_n(2) = (n+2)(n+1)/(n(n+4)) < 1 for n ≥ 4", checked here to m = 400). With H_6 in place of 4^(−(q−2)) and H_7 in place of 4^(−(q−1)), p = 5, ε = 1/8: P(N_d) ≤ 4·(1/8)·( H_6·2^(−(k−1))·(1 + [k ≥ 2]/8) + (k − 1)·H_7·2^(−(k−2))·(9/8) ) = W′_α(k); this is case (α). In case (β), W_β(k) = 2^(−(k−1))/8192 < (9/16)·H_6·2^(−(k−1)) ≤ W′_α(k) for k ≥ 2. (Checked here by exact fractions for k = 2, …, 200, `checks_ref.out`; for every k ≥ 2 it follows because the three terms carry the factor 2^(−(k−1)): 1/8192 < (9/16)·H_6 = 36873/134217728 does not depend on k, and W′_α(k) − (9/16)·H_6·2^(−(k−1)) = (9/16)(k − 1)·H_7·2^(−(k−2)) ≥ 0.) W′_α(2) < W′_α(1), and for k ≥ 2, W′_α(k) is proportional to 2^(−(k−1))·(H_6 + 2(k − 1)H_7), ratio (H_6 + 2kH_7)/(2H_6 + 4(k − 1)H_7) < 1. ∎

### 2.5 Lemma E7

d = 7^i of pattern 7 with k cells. If k ≥ 2, Lemma E° gives 2^(−1)·4^(−5) = 1/2048 < H_6. If k = 1: F_o = 0, so by (5.1) and Lemma N the event is "the six subclass sums of the zero cell are equal to an even w ≠ 0", of probability Σ_(w ≠ 0) ∏_(y=1..6) P_(n_y)(w) ≤ H_6 (Hölder, as in §2.4). ∎

### 2.6 Theorem 1

By the first text (§6): K_same(D) ≤ 1 + Σ over the fully live d > 1 of P(N_d); each such d has a pattern without 3 (3 ∤ L), different d have different patterns, k(d) ≥ G(d*), and P(N_d) ≤ ω(d*), the base weight. Group the patterns: to a prime power pattern (p, j) attach the two-prime patterns {(p, j), (q, j′)} with q > p. For the divisor p^a of pattern (p, j) (a the j-th live level of p) and the divisors d = p^a q^b of the attached patterns Lemma J applies with this p and a:
 - if NS(p, a) fails: P(N_(p^a)) = 0 and P(N_d) ≤ ω;
 - if NS(p, a) holds: P(N_(p^a)) ≤ ω(p, j) (H_6 for the pattern 7) and P(N_d) ≤ min(ω, W(G)), W = W_α, and W′_α for p = 5, q = 7 (W decreases in k and k ≥ G; the program takes the maximum over twelve values of k from G on).

So each group costs at most max( Σ ω over its two-prime patterns, ω(p, j) + Σ min(ω, W) ). The patterns with three primes or more keep ω. `sums_joint.py`, `sums_joint2.py` do this for the 1,961 patterns without 3 with N(d*) ≤ 33 (24 prime powers, 153 with two primes, 1,784 with three or more; the patterns of a group with N > 33 are left to the tail at their first-text weight), add the first text's weights 2^(−(N−2)) of ALL patterns with 33 < N ≤ 61 (2.4·10⁻⁶, more than needed) and its 5.5·10⁻⁵ for N ≥ 63, and give 0.009808026 (the exact fraction is in `sums_joint2.out`). In all 24 groups the second branch is the larger (`checks_ref.out`): for (5, 1): 0.004279 against 0.008107; (5, 2): 0.000326 against 0.001047; (7, 1): 0.000078 against 0.000490. With the base weights alone the same enumeration gives the first text's number (its `sums3.out`: 0.014670; here 0.0146695, `sums_p2.out`). ∎ (A remark of the referee's copy A, under its table; it is a lead and has not been refereed; its program counts the patterns without 3 with 35 ≤ N ≤ 61 by the product formula of `root/one` §4 with the prime 3 left out, a count it checked against a plain list for N ≤ 33 only, and it keeps the 5.5·10⁻⁵ for N ≥ 63: "The text's 2.4·10⁻⁶ is the tail over all patterns; without 3 it is 2.24·10⁻⁷, so Theorem 1's sum could be 0.009805933." Theorem 1 and its numbers are not changed.)

### 2.7 Theorem 2

Let M_d := { v_d exists, v_d ≡ r, v_d ≠ v_(d′) for every proper divisor d′ of d } ⊆ N_d. Every value of V_ε other than v_1 is v_d for a d minimal for divisibility, so #{v ∈ V_ε, v ≡ r} ≤ 1 + Σ_d [M_d], and Lemma J and the weights bound P(M_d) as they bound P(N_d). For a prime q with q^A ∥ L the events M_(q^i), i = 1, …, A, count the values of D mod q^A other than v_1 with the parity of r, each once; D mod q^A is a decoration of r elements on Z_(q^A), so Σ_i P(M_(q^i)) = K_same(D mod q^A) − 1 ≤ c_q under H(q, c_q). With S the set of ranks j of q whose level has NS, the powers of q cost at most min(c_q, Σ_(j ∈ S) ω(q, j)), and the attached two-prime patterns as in §2.6 (min(ω, W) for j ∈ S, ω otherwise). The program maximises over all sets S of ranks (the prime 5 has 8 ranks with N ≤ 33, no prime has more than ten). For 1/120 ≤ c₅ ≤ 0.0088 the whole sum is at most c₅ + 0.000946710 (as in §1; the program has c₅ + 0.0009467087…; `sums_joint2.out`: 0.009280042 at 1/120, 0.009346709 at 0.0084, 0.009746709 at 0.0088). The argument is the same for every prime q with its own hypothesis; the caps of different primes concern different divisors and different groups, so the sets S are maximised prime by prime. With c₅ = 1/120 and c_7 = 1/2016 the sum is 0.009272208; with c_11 = κ_11 and c_13 = κ_13 as well, 0.009270181 (`sums_joint2.out`). ∎

### 2.8 Statement 3

(a), (c), (d): `search35.out`, `climb35_seed31.out`, `examples.out`, all signings. (b): for the set {5, 7, 11} no signed sum of a nonempty subset vanishes (5 ± 7, 5 ± 11, 7 ± 11, 5 ± 7 ± 11 are 12, −2, 16, −6, 18, −4, 23, 1, 9, −13 up to sign), which is the hypothesis of the second text's Theorem A; the depths go to infinity.

## 3. Tests (exact counts over all signings; `eng.py` reduces the signed polynomial modulo Φ_d in integers; it reproduces 129/128, 2065/2048, 9/8 and the brief's 257/256 for ten single elements on Z_35)

Counts are from `counts.out` (added up by `counts.py` from the outputs); a decoration is counted once in each run, and the random runs may overlap. A "case" is a triple (D, p^a, q^b) with NS(p, a); a "pair" is (D, p^a). No failure in any run. The runs with one cell (exhaustive, planted, hand) were made with the first version of W_α, which is equal to the present one for k = 1, and they have no positive case with k ≥ 2; the runs with 22 elements were made again with the present weights.

- **Lemma J (i)**: 164,412 pairs in all runs below; NS false in 117,433 of them, and there the level was silent every time.
- **Lemma J (ii), exhaustive** (`test_J.py exh`): every multiset of nonzero residues with at most 3 elements on Z_35 (7,769), 4 on Z_25 (20,474), 2 on Z_55 (1,539), 2 on Z_175 (15,399): 45,181 decorations, 10,240 cases; P(N_d) > 0 in none. This run tests (i) only.
- **Lemma J (ii), planted** (`test_J2.py`, seeds 11 and 12; cells built from additive templates, at most 20 and 18 elements, on Z_35, 55, 175, 245, 275, both orders of the two primes): 25,975 decorations, 39,648 cases, P(N_d) > 0 in 2,972, all of them with one cell and all cells constant. Largest share 1/131072 against W_α(1) = 1/2048 (ratio 1/64; against W′_α(1) = 4097/16777216: 128/4097, about 1/32).
- **Two and three cells** (`test_k2.py`, seed 21; `test_k2c.py`, seeds 41, 42; 22 elements, all 2^22 signings in blocks; structures built by hand on Z_245 = 5·49 and Z_175 = 7·25: A, the zero cell with pairs in one row and another cell with two columns of single elements; B, a cell with pairs in a whole row and the zero cell with pairs in a column; C, C′, two cells with a row of single elements each in one class modulo p; each also with one pair moved or removed): 81 decorations, 233 cases, P(N_d) > 0 in 106: 64 with all cells constant (36 with two cells, 28 with three), **42 with cells that are not constant** (22 with two cells, 20 with three). Largest ratios: 1/16 of W_β (1/262144 against 1/16384, two cells; 1/524288 against 1/32768, three cells); 8192/442449 (about 1/54) of W′_α(2) and 4096/294957 (about 1/72) of W′_α(3). (In `test_k2.py` structure C was built with the same row label in two cells, which is not the same class modulo p; NS failed there, and the case with nonconstant cells is met only in `test_k2c.py`.)
- **An attack on (ii) for one cell** (`climb35.py`): hill climbing for a large P(N_35) among decorations on Z_35 with NS(5, 1) and at most 20 elements: 1,680 decorations evaluated, largest share 1/131072 (the start), bound W′_α(1) = 4097/16777216: nothing within a factor 32.
- **Hand** (`test_J.py hand`): 3 decorations of 18 to 20 elements on Z_35, 6 cases, all positive, shares 1/131072 and 1/262144.
- **The constants** (`consts_p2.py`): h_4, h_6, h_7 exactly for even n ≤ 60 (largest at n = 4: 257/32768, 4097/8388608, 16385/134217728), c*_n decreasing for 4 ≤ n ≤ 400.
- **The sums**: §2.6; `sums_p2.out` (the base weights: 1,961 patterns without 3 with N ≤ 33, sum 0.0146121 before the tails, the powers of 5 at 0.0088847, the largest terms), `sums_joint.out` (Lemma J without J′), `sums_joint2.out` (with J′).
- **Theorem 1 as a whole**: the largest K_same met in any run is 264321/262144 = 1.0083046 (the product of statement 3 (a)), below 1.009809; the sum is far from tight, so this tests nothing beyond the lemmas.
- **Single decorations** (`examples.out`): those of §7 and of statement 3.

Not tested: Lemma J (ii) with q = 11 by a positive case that I counted (Z_55 and Z_275 are among the planted moduli, but the positive cases were not counted by modulus, so I claim none); k ≥ 4 (no positive case); positive cases with a ≥ 2 occur (the lists of largest ratios show (5, 2, 7, 1) and (7, 2, 5, 1)), but their number was not counted separately; Lemma E7 by enumeration (only its constant); Theorem 2 (arithmetic only).

**By the referee's report** (`../report-referee-p2.md`, its §3 and §4; its programs are in `../referee-p2/main/` and `../referee-p2/copyB/`; I ran none of them; every count and ratio in this part is the report's, in its words where quoted, except the one recount marked as mine).

- *Its method* (main copy): "`jeng.py` computes exactly, without listing signings, the probability that v_d exists with the parity of r and some cell has f not constant and some cell g not constant. This event contains N_d and is what the proof bounds. Cells are independent; inside a cell the rows are independent given one base row."
- *The validation of that engine against the definitions* (copy B's engine, all signings): "904 planted decorations on Z_35, Z_175, Z_245, both orders of the primes (`t2_seed3.out`): the two engines agree in all 904, of which 130 are positive. By cells: 751 with one, 138 with two, 15 with three." And: "Lemma J (i) on the same 904: NS false in 312, all silent; NS true in 592, none silent." And: "11 hand-built and 29 random small cases (`t1.out`), 3 hand-built with cells not constant (`t3.out`), 5 recounts of the largest ratios (`t4.out`): all equal."
- *The attack on the constants*: "(hill climbing from planted and from hand-built starts, on Z_35, Z_55, Z_77, Z_175, Z_245, Z_275, Z_605, Z_1225). There were 5,772,622 evaluations, which are not distinct decorations; 4,264,444 had NS, 3,162,221 of them positive. None exceeded W_α, W_β or W′_α." Its table:

| Cells | Kind | Positive evaluations with NS | Largest ratio |
|---|---|---|---|
| 1 | all constant | 364,003 | 1/32 of W′_α(1); 0.015629 of W_α(1) |
| 2 | all constant | 1,391,400 | 0.018520 of W′_α(2); 0.009262 of W_α(2) |
| 2 | not all constant | 283,283 | **1/8 of W_β(2)** |
| 3 | all constant | 827,084 | 0.013887 of W′_α(3); 0.006944 of W_α(3) |
| 3 | not all constant | 296,451 | **1/8 of W_β(3)** |

- *The nearest cases, as the report gives them, and what was recounted from the definitions.* One cell: "P = 4097/536870912 on Z_35, 30 elements, recounted from the definitions. On Z_55 with (5, 11) the ratio is 1/64 of W_α(1)." (the report does not list those 30 elements; by the referee's second look they are {2, 3, 5, 5, 5, 5, 9, 10, 10, 10, 15, 15, 15, 15, 16, 17, 20, 20, 20, 20, 23, 24, 25, 25, 25, 25, 30, 30, 30, 31} on Z_35). Two cells, not constant: "two cells of ten single elements on Z_245, P(N_d) = 1/131072 against 1/16384, recounted from the definitions: {1, 15, 35, 49, 70, 85, 98, 99, 105, 120, 140, 147, 148, 155, 175, 190, 196, 197, 210, 225}." Three cells, not constant: "the same with the pair {2, 2}, 1/262144 against 1/32768, recounted." Two cells, all constant: "the 0.018520 case was not recounted from the definitions; the recounted one is 1/262144, ratio 8192/442449 = 0.018515." The largest ratio with three cells, all constant (0.013887 of W′_α(3)), was recounted from the definitions, by the referee's second look: it is one of the "5 recounts" of its `t4.out`, 22 elements on Z_245 with P(N_245) = 1/524288. And: "Z_385 was not run separately: a divisor 35, 55 or 77 sees only D modulo itself." *My recount of one of them* (`checks_ref2.out`, all 1,048,576 signings, my engine): the 20 elements on Z_245 have NS(5, 1), two cells of 245, not all constant, and P(N_245) = 1/131072, which is 1/8 of W_β(2) = 1/16384, as the report says.
- *Why nothing came nearer where all cells are constant*, in its words: "The loss is in the method, not an error: the union over the p − 1 rows costs 4, and (F2) allows 1/2 per further row where rows of even size cost 1/4, which is 8 for p = 5."
- *Outside the claim*: "the same search with 3 as one prime ran 1,190,953 evaluations, 555,330 positive with NS, none above W_α or W_β. The engine was not validated against the definitions for the prime 3."
- *Copy B's tests*: "Lemma E7 one-cell formula on 12,376 multisets of six even sizes: largest is H_6 exactly." "Lemma E7 from the definition on 997 decorations of Z_7 and 367 of Z_49: none above H_6." "Statement 3 (d): the 340 + 340 neighbours, none above the product." And of the values (its §3): "(`referee-p2/copyB/`, own engine `engB.py`): confirmed 129/128, 2065/2048, 2049/2048, 264321/262144 (1/262144 at 35), 132153/131072, 11621040299/11519262720 = 1.0088354247554, ∏ = 1.0088355455466, both §7 examples, and κ_5 to κ_13."
- *What this adds to the reach of my tests.* Where cells are not constant: 1/8 of W_β with two and with three cells (mine: 1/16). Where all cells are constant: 1/32 of W′_α(1) with one cell, 0.018520 of W′_α(2) and 0.013887 of W′_α(3) against my 128/4097 = 0.031242…, 8192/442449 = 0.018515… and 4096/294957 = 0.013886…: the same to within 0.00001, the first two a little nearer than mine, and the second of them, not recounted at the first look, was recounted from the definitions at the second: P(N_245) = 4097/1073741824. The moduli Z_77, Z_605 and Z_1225, and a stated ratio for the pair (5, 11) (1/64 of W_α(1) on Z_55), which my counts do not have. Lemma E7 tested by enumeration (I had only its constant). The first half of Statement 3 (d) reproduced. Not in its reach, by its section 5: "Lemma J with four or more cells, with a ≥ 3 or b ≥ 3, with primes above 11. Nothing in print." "Theorem 2 by counts (logic and arithmetic only); the hill-climb half of Statement 3 (d); the conjecture and its 10⁻¹⁶ expectation."

## 4. What is used from the texts, and whether I read its proof

- `kconst/one/result.md`: read from the top to the head of its §9. Used: (1.1) to (1.3) (quoted there from `quarter/two`, which I did not open); Lemma N (proof read); Lemma R (proof read once, not rederived); the proof of Lemma C (read); §5 with (5.1), Lemmas E°, E5 (read); §6 (read); §7, Lemma P′ (read: it is the model of Lemma J). Its `sums3.py` was read and its enumeration of patterns and base weights written again in `sums_p2.py`.
- `root/one/result.md`: only the lines with the definitions (live level, fully live, rank, pattern, G, N, (T5), (T6)); no proof read; the tail 5.5·10⁻⁵ is taken from it through the first text.
- `kconst/two/result.md`: the lines of Lemma S, Corollaries S1, S2, Proposition P, the proof of Theorem A, the statement and the first lines of the proof of Lemma C2. Used: Theorem A with 𝒫 = {5, 7, 11}, for statement 3 (b) only (its statement, its lemma on the chain with the proof, and its own proof read; the proof of Proposition P, on which it rests, not read).
- `kconst/three/result.md`: not opened for the text as returned (Proposition C as the brief states it; since change 5 it is not needed). After the referee's report: the remark on Hölder's inequality in its §8, three lines.
- `keven/e1/result.final.md`: its statement 7, (L3), one paragraph.
- `kwall/w2/result.final.md`: after the referee's report, its statement 3 (Lemma 2) and the proof of its Lemma 2, one paragraph each; used for a credit only, in no proof.
- The other texts: not opened.

## 5. Whose is what

- The brief's (agent3's) leads: (b) "joint bounds for the patterns {5}, {5, 7}, …", the question whether primes ≥ 5 can be overlaid with gain, the hypothesis with a parameter. E1's (L3) says the same need: "this part needs a joint bound for the patterns {5}, {5,7}, …, which I do not have".
- Lemma J is the first text's Lemma P′ carried from (3, p) in type EE to (p, q) under NS(p, a): the parity vectors φ, constant cells, the two cases and the use of Lemma R in the second are its. New here, as far as I found in the texts I opened: the property NS at any level a (blocks, the sum of the φ over a block), the factor 2^(−(p−2)) from the further rows or from the prime p (which is what makes the bound useful: without it the term at 35 with one cell would be 4·4^(−5) = 1/256 in the form W_α, which is Lemma C's weight, and 4·H_6 = 4097/2097152, about 1/512, in the form of Lemma J′), and the use as a dichotomy with the prime power pattern (silent: the level costs nothing; not silent: the two-prime patterns are small). Of (i): the first text's criterion for silence (its §6b) is the zero-cell half, there for 3; the other blocks' half is the parity line of its §5. The additive form is in the first and second texts.
- Lemma E7: the first text's Lemma E5, for 7. The Hölder step with the tail by a power of c* is in `kwall/w2/result.final.md`, Lemma 2 (a), for q sequences, q a prime ≥ 5 (read after the referee's report, its statement and its proof; its proof's line does not use that q is prime: "By Hölder for q sequences, Σ_(w ≠ 0) ∏_x P_(n_x)(w) ≤ max_x h_q(n_x), h_q(n) := Σ_(w ≠ 0) P_n(w)^q, and h_q(n) ≤ (1/4)^(q−5)·h_5(n)", with the constant 4^(−(q−5))·1025/524288). For seven sequences its statement has Ĥ_7 = 1025/8388608; read for six, which is not a case of its statement, its proof's line gives 1025/2097152; H_6 = 4097/8388608 and H_7 = 16385/134217728 here are smaller, by 3/8388608 and by 15/134217728 (`checks_ref.out`): here the sixth and seventh powers are summed, there a power of 1/4 times the fifth. There is also the remark of `kconst/three` §8 ("by Hölder's inequality for p − 1 functions, the main term … is at most the largest of its diagonal values"). So of the Hölder step of J′ only the two constants are new here.
- Statement 3: (b) is the second text's Theorem A with 𝒫 = {5, 7, 11}; the overlay is the third text's Proposition O moved to (5, 7); the computations are mine.
- Not searched in print.

## 6. What I am least sure of, in the order in which a referee should attack

1. **Lemma J (ii), Step 3**: the four items and how they are added, above all the two with "g constant" (rewritten late: (F2) used for the occupied further rows also when g is constant, the sum per pair (c*, i) bounded by the case e = p − 2), and (F4): a bound for the other cells that is conditional on the event being nonempty, multiplied with (F1) and (F2) for c*. The tests have 106 positive cases with two or three cells, none nearer than 1/16 to its bound (1/54 where all cells are constant; the referee's tests came to 1/8 where cells are not constant, §3), and for one cell none nearer than 1/32: an error by a constant factor in W_α would not show. What the tests do confirm is the structure: (i) in 117,433 pairs; that positive cases under NS exist in both cases (α) and (β); the sizes of the planted events.
2. **(F2)**, the conditional probability at most 1/2 for an occupied further row, and **(F3)** (for the zero cell the row 0 is not a further row: it holds the place of v).
3. **Step 1 for a ≥ 2**: rows of a cell against subclasses of its block, and the zero block's class of 0 (the term r). Tested with a = 2 only on Z_175, Z_245, Z_275.
4. **The grouping in Theorem 1** (each two-prime pattern attached to its smaller prime; the maximum of the two branches; what is left to the tail), and that the tail of the first text may be used unchanged.
5. **Lemma J′ and E7**: Hölder with six and seven sequences; the bound for n ≥ 10.
6. **Theorem 2**: that Σ_i P(M_(q^i)) is exactly K_same(D mod q^A) − 1, and the replacement of N_d by M_d throughout.
7. **Statement 3 (b)** is the second text's Theorem A for {5, 7, 11}; I read its proof, not the proof of Proposition P behind it. The conjecture is a guess.

## 7. What I tried that failed, and what is left

- **First road: squarefree against the rest.** After dividing D by p whenever D ⊆ pZ_L, a d that is not squarefree has k(d) ≥ 2 and Lemma C halves its weight; for d = pq a dichotomy on the parities of the classes modulo p. This gives about 1.0125 and stops at d = 5^a·7^b with a ≥ 2, where only the halving was available. Replaced by NS at any level, which needs no division.
- **Second road: the recursion through the first layer of 5** (the second text's Corollary S2: for 25 | d, v_d(D) is the value at d/5 of the inner decoration, given that the outer classes are flat at d). It needs the inner decoration in the OTHER parity when the outer layer has an odd number of elements, and a bound for flat odd multisets; I did not carry it out. A remark found on the way, not used and not tested: if a ∈ K_g is integral with an odd sum of coordinates, supported on O, then rk_g(O) ≥ (least prime of g) − 1 (induction over the primes as in the first text's Lemma R: if the p-common value is not 0, Lemma R; if it is 0, some slice has an odd sum and lies in K_(g/p)).
- **What the union bound still loses, with examples** (`examples.out`): (1) P(N_25) = 1/1024 is attained (level 1 silent), but there the divisor 25 adds 1/2048 to K_same, as in the chain; whether P(M_25) can exceed 1/2048 is open here. The example is {5, 10, 15, 20} ∪ {1, 6, 11, 16, 21} ∪ {2, 2, 3, 3, 4, 4} on Z_25 (15 elements, K_same = 2049/2048). What I counted, over all 32,768 signings (`checks_ref.out`): the share of N_25 is 1/1024; the share of the signings of N_25 at which v_25 = v_1 is 1/2048, half of it; the share of M_25 (v_25 exists with the parity of r and differs from v_5 and from v_1) is 1/2048; v_5 exists at no signing. The sentence "so a joint bound for the levels of one prime is needed (P1's subject), not a better weight" is withdrawn. (2) {25, 50, …, 150} ∪ {21, 56, 91, 126, 161} on Z_175 has 1/512 at 175 with two cells (Lemma C's bound, attained with the parity) and NS fails for 5 at both levels and for 7: the dichotomy cannot be dropped. (3) Under NS(5, a) the largest share at a d of pattern {5, 7} that I met is 1/131072, against the proved 4097/16777216: a factor 32 that I could not remove (the sum over the four rows i, and (F2) being 1/2 where the examples have 1/4).
- **Not done:** three primes (the patterns {5, 7, 11}, … keep Lemma C's weights); a search above 22 elements; whether the supremum over products is ∏(1 + κ_q) exactly; anything for K_even. Arithmetic only, on the brief's lead (a), which is NOT proved here or anywhere I read: with s = K′ − 1 the brief's fixed point (4/3)(1/8 + s + 0.003653 + 0.000058) is 0.184693 for s = 0.009809 and 0.183989 for s = 0.009281.

Files (all in this folder): `eng.py`, `test_J.py`, `test_J2.py`, `test_k2.py`, `test_k2c.py`, `climb35.py`, `search35.py`, `examples.py`, `consts_p2.py`, `sums_p2.py`, `sums_joint.py`, `sums_joint2.py`, `counts.py`, `patch_w.py` (the change of the weights), `checks_ref.py`, `checks_ref2.py` (the checks made for the changes after the referee's report) and their `.out` files; `edit_after_referee.py` (the program that made those changes, run from `result.before-referee-changes.md.txt`, a copy of the text as returned; `fix_tbl.py`, `fix2.py`, `fix3.py`, `fix4.py` are corrections of that program made before its last run; `check_changes.py` with its output checks the old and new wordings of §8, the statements' numbers and the quotations of the report); `first-version/` (the text, as `result.first-version.md.txt`, and 6 outputs before the weights were sharpened).

## 8. Changes after the referee's report

Made on 29 November 2026 by the program `edit_after_referee.py`, which requires each old wording to occur exactly once and takes the referee's sentences from its report. The numbers are those of the report's list of required changes; a change with several places has several entries. The referee read them at a second look. The text as returned is `result.as-returned.md`.

- **Change 1; place: "Not proved, said plainly", last sentence.**
    - Old: Without the hypothesis the pattern 25 costs 1/1024 where the chain has 1/2048, and 1/1024 IS attained there (§7).
    - New: Without the hypothesis the weight of the pattern 25 is 1/1024 where the chain has 1/2048: P(N_25) = 1/1024 is attained (level 1 silent), but there the divisor 25 adds 1/2048 to K_same, as in the chain; whether P(M_25) can exceed 1/2048 is open here (§7; M_d as in §2.7).

- **Change 1; place: §7, third item, (1).**
    - Old: (1) the pattern 25 at 1/1024 is attained with the parity of r, by {5, 10, 15, 20} ∪ {1, 6, 11, 16, 21} ∪ {2, 2, 3, 3, 4, 4} on Z_25 (15 elements, K_same = 2049/2048), whose level 1 of 5 is silent: so a joint bound for the levels of one prime is needed (P1's subject), not a better weight.
    - New: (1) P(N_25) = 1/1024 is attained (level 1 silent), but there the divisor 25 adds 1/2048 to K_same, as in the chain; whether P(M_25) can exceed 1/2048 is open here. The example is {5, 10, 15, 20} ∪ {1, 6, 11, 16, 21} ∪ {2, 2, 3, 3, 4, 4} on Z_25 (15 elements, K_same = 2049/2048). What I counted, over all 32,768 signings (`checks_ref.out`): the share of N_25 is 1/1024; the share of the signings of N_25 at which v_25 = v_1 is 1/2048, half of it; the share of M_25 (v_25 exists with the parity of r and differs from v_5 and from v_1) is 1/2048; v_5 exists at no signing. The sentence "so a joint bound for the levels of one prime is needed (P1's subject), not a better weight" is withdrawn.

- **Change 2; place: §2.4, before the sentence on monotony.**
    - Old: ·(9/8) ) = W′_α(k). W′_α(2) < W′_α(1),
    - New: ·(9/8) ) = W′_α(k); this is case (α). In case (β), W_β(k) = 2^(−(k−1))/8192 < (9/16)·H_6·2^(−(k−1)) ≤ W′_α(k) for k ≥ 2. (Checked here by exact fractions for k = 2, …, 200, `checks_ref.out`; for every k ≥ 2 it follows because the three terms carry the factor 2^(−(k−1)): 1/8192 < (9/16)·H_6 = 36873/134217728 does not depend on k, and W′_α(k) − (9/16)·H_6·2^(−(k−1)) = (9/16)(k − 1)·H_7·2^(−(k−2)) ≥ 0.) W′_α(2) < W′_α(1),

- **Change 3; place: Lemma J, the line "Given".**
    - Old: The proof does not use p, q ≥ 5, but nothing with the prime 3 was tested, so I do not claim it.
    - New: The proof of the inequality does not use p, q ≥ 5; the monotony in k uses p ≥ 5. (For p = 3: W_α(2) = (9/8)·W_α(1), `checks_ref.out`.) Nothing with the prime 3 was tested by me, so I do not claim it.

- **Change 4; place: the paragraph "Status" (of the text as returned).**
    - Old: Proofs by hand; every lemma tested by exact counts over all signings with programs written here from the definitions (§3).
    - New: Proofs by hand. Tested by exact counts over all signings, with programs written here from the definitions (§3): Lemma J (i); Lemma J (ii) with J′, on planted and hand-built decorations (the exhaustive run of J (ii) has no positive case, so it tests (i) only); the values of Statement 3 (a), (c), (d). Not tested by counts: Lemma E7 (through its constant only) and Theorem 2 (by arithmetic only).

- **Change 5; place: the title.**
    - Old: from below 1.0088354; nothing exact
    - New: from below 1.0088354 by the second text's Theorem A with 𝒫 = {5, 7, 11}; nothing exact

- **Change 5; place: Statement 3 (b).**
    - Old: (b) *Given* the third text's Proposition C (the chain formula) and the second text's Proposition P with the argument of its Theorem A (products without coincidences): K′ ≥ (1 + κ_5)(1 + κ_7)(1 + κ_11) = 11621040299/11519262720 = **1.0088354247…**; I did not read those proofs, and checked the formula by all signings only for 5 at depths 1 and 2 (129/128, 2065/2048), 7 at depth 1 (2049/2048) and the product (a).
    - New: (b) By the second text's Theorem A with 𝒫 = {5, 7, 11}: K′ ≥ (1 + κ_5)(1 + κ_7)(1 + κ_11) = 11621040299/11519262720 = **1.0088354247…** (*Given:* that theorem, in `kconst/two/result.md`: for a finite set 𝒫 of odd primes no nonempty subset of which has a vanishing signed sum, the product of the chains of pairs of depth a for the primes of 𝒫 has K_same = ∏ (1 + κ_p(a)) exactly; the third text's Proposition C is then not needed. What I read of it, the statement and the lemma on the chain once more after the referee's report: its statement, its lemma on the chain with the proof, and its own proof, a few sentences on top of Proposition P; the proof of Proposition P I did not read.) By all signings I checked the formula only for 5 at depths 1 and 2 (129/128, 2065/2048), 7 at depth 1 (2049/2048) and the product (a).

- **Change 5; place: §4, the item of `kconst/two/result.md`.**
    - Old: Used: Proposition P and Theorem A's argument, for statement 3 (b) only; the proof of Proposition P not read.
    - New: Used: Theorem A with 𝒫 = {5, 7, 11}, for statement 3 (b) only (its statement, its lemma on the chain with the proof, and its own proof read; the proof of Proposition P, on which it rests, not read).

- **Change 5; place: §4, the item of `kconst/three/result.md`.**
    - Old: - `kconst/three/result.md`: not opened; Proposition C (chains) as the brief states it.
    - New: - `kconst/three/result.md`: not opened for the text as returned (Proposition C as the brief states it; since change 5 it is not needed). After the referee's report: the remark on Hölder's inequality in its §8, three lines.

- **Change 5; place: §5, the item on Statement 3.**
    - Old: - Statement 3: the chain formula and the product are the third and second texts'; the overlay is the third text's Proposition O moved to (5, 7); the computations are mine.
    - New: - Statement 3: (b) is the second text's Theorem A with 𝒫 = {5, 7, 11}; the overlay is the third text's Proposition O moved to (5, 7); the computations are mine.

- **Change 5; place: §6, point 7.**
    - Old: 7. **Statement 3 (b)** rests on two texts whose proofs I did not read. The conjecture is a guess.
    - New: 7. **Statement 3 (b)** is the second text's Theorem A for {5, 7, 11}; I read its proof, not the proof of Proposition P behind it. The conjecture is a guess.

- **Change 6; place: Statement 3 (c).**
    - Old: it adds 1/131072 at 35 and loses 1/16384 at 7.
    - New: it has 1/131072 at 35 (the product: 1/262144) and 7/16384 at 7 (the product: 8/16384).

- **Change 7; place: §5, the item on Lemma E7 and Hölder.**
    - Old: - Lemma E7 and the Hölder step of J′: the first text's Lemma E5, for 7.
    - New: - Lemma E7: the first text's Lemma E5, for 7. The Hölder step with the tail by a power of c* is in `kwall/w2/result.final.md`, Lemma 2 (a), for q sequences, q a prime ≥ 5 (read after the referee's report, its statement and its proof; its proof's line does not use that q is prime: "By Hölder for q sequences, Σ_(w ≠ 0) ∏_x P_(n_x)(w) ≤ max_x h_q(n_x), h_q(n) := Σ_(w ≠ 0) P_n(w)^q, and h_q(n) ≤ (1/4)^(q−5)·h_5(n)", with the constant 4^(−(q−5))·1025/524288). For seven sequences its statement has Ĥ_7 = 1025/8388608; read for six, which is not a case of its statement, its proof's line gives 1025/2097152; H_6 = 4097/8388608 and H_7 = 16385/134217728 here are smaller, by 3/8388608 and by 15/134217728 (`checks_ref.out`): here the sixth and seventh powers are summed, there a power of 1/4 times the fifth. There is also the remark of `kconst/three` §8 ("by Hölder's inequality for p − 1 functions, the main term … is at most the largest of its diagonal values"). So of the Hölder step of J′ only the two constants are new here.

- **Change 7; place: §5, the item on Lemma J, the sentence on (i).**
    - Old: (i) is the first text's criterion for silence, there for 3. The additive form is in the first and second texts.
    - New: Of (i): the first text's criterion for silence (its §6b) is the zero-cell half, there for 3; the other blocks' half is the parity line of its §5. The additive form is in the first and second texts.

- **Change 7 and offered, first; place: §2.2, the bracket after the proof (the two halves: change 7; the converse: offered).**
    - Old: (For p = 3 this is the first text's criterion for silence, §6b.)
    - New: (The zero-block half is, for p = 3, the first text's criterion for silence, §6b; the half for the other blocks is the parity line of its §5, "n^c_y ≡ u_c for all y".) *The converse.* Let NS(p, a) hold. Sign every subclass of a block other than the zero block, and every subclass of the zero block other than the class of 0, so that its sum is 1 if it holds an odd number of elements and 0 if an even number. By NS (1) every block c ≠ 0 has equal subclass sums; by NS (2) the zero block has the common sum w ∈ {0, 1} with w ≡ F_o; so v_(p^a) exists and v ≡ r by (5.1). (In my runs every pair (D, p^a) with NS had such a signing: 10,889 pairs in the exhaustive run, 10,313 and 25,609 in the planted ones, the lines "NS true and the level not silent" of the outputs.)

- **Change 7; place: §5, the item on Lemma J, the bracket on the factor 2^(−(p−2)).**
    - Old: (which is what makes the bound useful: without it the term at 35 would be 1/512 again)
    - New: (which is what makes the bound useful: without it the term at 35 with one cell would be 4·4^(−5) = 1/256 in the form W_α, which is Lemma C's weight, and 4·H_6 = 4097/2097152, about 1/512, in the form of Lemma J′)

- **Change 7; place: §4, the last item (the text of W2 added).**
    - Old: - `keven/e1/result.final.md`: its statement 7, (L3), one paragraph. The other texts: not opened.
    - New: - `keven/e1/result.final.md`: its statement 7, (L3), one paragraph. ⏎ - `kwall/w2/result.final.md`: after the referee's report, its statement 3 (Lemma 2) and the proof of its Lemma 2, one paragraph each; used for a credit only, in no proof. ⏎ - The other texts: not opened.

- **Change 8; place: §2.7, the constant of Theorem 2.**
    - Old: the whole sum is c₅ + 0.000946709 (`sums_joint2.out`:
    - New: the whole sum is at most c₅ + 0.000946710 (as in §1; the program has c₅ + 0.0009467087…; `sums_joint2.out`:

- **Change 8; place: the Conjecture, the upper end.**
    - Old: and ∏ over q ≥ 5 of (1 + κ_q) = 1.0088355455. I have not determined it
    - New: and ∏ over q ≥ 5 of (1 + κ_q) < 1.0088355456. I have not determined it

- **Offered, first; place: Lemma J (i).**
    - Old: > (i) If NS(p, a) fails, no signing has v_(p^a) existing with the parity of r; in particular N_(p^a) is empty.
    - New: > (i) If NS(p, a) fails, no signing has v_(p^a) existing with the parity of r; in particular N_(p^a) is empty. (Conversely, if NS(p, a) holds, some signing has v_(p^a) existing with the parity of r: NS is exactly that condition. The converse is the referee's offered point; it is not used in Theorem 1 or 2.)

- **Offered, second; place: §2.6, the sentence on the two branches.**
    - Old: In every group that matters the second branch is the larger: for (5, 1)
    - New: In all 24 groups the second branch is the larger (`checks_ref.out`): for (5, 1)

- **Offered, third; place: "Not proved, said plainly", the list.**
    - Old: the patterns {25, 7} 0.000052 and {5, 49} 0.000018, the patterns with three primes
    - New: the patterns {25, 7} 0.000052, {5, 49} 0.000018 and {25, 49} 0.000018 (the same weight as {5, 49}; `checks_ref.out`), the patterns with three primes

- **The referee's remark (a lead); place: §2.6, last sentences.**
    - Old: (its `sums3.out`: 0.014670; here 0.0146695, `sums_p2.out`). ∎
    - New: (its `sums3.out`: 0.014670; here 0.0146695, `sums_p2.out`). ∎ (A remark of the referee's copy A, under its table; it is a lead and has not been refereed: "The text's 2.4·10⁻⁶ is the tail over all patterns; without 3 it is 2.24·10⁻⁷, so Theorem 1's sum could be 0.009805933." Theorem 1 and its numbers are not changed.)

- **Added, with no old wording:** the paragraph "Status after the referee's report" at the head (the label of the next paragraph changed from "Status." to "Status (of the text as returned)."); the part "By the referee's report" at the end of §3; in the list of files, the programs and copies of this round; this section.
- **Not changed:** the statements and numbers of Theorems 1 and 2, the constants of Lemmas J, J′, E7 and every proof step, beyond the entries above. In particular the referee's remark on the tail is given as a remark (§2.6) and Theorem 1's sum is not lowered.
- **Sentences of the text as returned that the referee's tests go beyond, left as they stand because they describe my tests:** "The tests of Lemma J (ii) never come nearer than a factor 16 to its bounds" (Status) and "none nearer than 1/16 to its bound" (§6, point 1): the referee came to 1/8 where cells are not constant (§3).

### After the referee's second look (29 November 2026, 03:19 UTC)

The referee's second look is `../report-referee-p2-2.md` (the state it read is kept as `result.as-at-second-look.md`). Its verdict, in its words: "Verdict: pass with sentences to replace. All eight required changes are in and right. No statement, constant or proof step is changed beyond them, apart from the converse in Lemma J (i), whose proof is right. Three replacements are required: one because my change 5 removed the text's only pointer to what κ_q is, one correcting a sentence of my own first report on the W2 credit, and one adding to §2.7 the two numbers its proof does not give. A fourth group only brings sentences up to date." Its required replacements 1 to 4 are made word for word, its offered replacements 5 to 8 are taken, and the two lines "Given" that it gave are added; nothing else is changed. They were made by the program `edit_after_second_look.py`, which takes the old and new strings from the report and stops if an old string is not found exactly once in the place named. The entries of the list above give the wording after the first report; where a place is changed again here (Statement 3 (b), §2.2, §2.6, the head), the present wording is the one given here. The referee has not read these last replacements.

- **Required 1; place: Statement 3 (b), the "Given" bracket.**
    - Whose sentence: the author's sentence made for change 5 of the first report; the referee's second look: "Corrects the author's new sentence, caused by my change 5: the mention of Proposition C was the text's only pointer to κ_q, and Theorem 2 uses κ_11 and κ_13 without a value."
    - Old: has K_same = ∏ (1 + κ_p(a)) exactly; the third text's Proposition C is then not needed.
    - New: has K_same = ∏ (1 + κ_p(a)) exactly, κ_p(a) = 2·4^(−(p−1))·(1 − 2^(−(p−1)a))/(1 − 2^(−(p−1))); here and in Theorem 2, κ_q is its limit 2·4^(−(q−1))/(1 − 2^(−(q−1))): κ_5 = 1/120, κ_7 = 1/2016, κ_11 = 1/523776, κ_13 = 1/8386560; the third text's Proposition C is then not needed.

- **Required 2; place: §5, the item on Hölder.**
    - Whose sentence: two sentences of the referee's own first report, which the text had followed; the referee's second look: "Corrects two sentences of my first report ("for any number of sequences"; "its constants for six and seven sequences"). The same wording goes into the matching entry of §8."
    - Old: The Hölder step for any number of sequences, with the tail by a power of c*, is in `kwall/w2/result.final.md`, Lemma 2 (a) (read after the referee's report, its statement and its proof; stated there for a prime q ≥ 5 as the number of sequences:
    - New: The Hölder step with the tail by a power of c* is in `kwall/w2/result.final.md`, Lemma 2 (a), for q sequences, q a prime ≥ 5 (read after the referee's report, its statement and its proof; its proof's line does not use that q is prime:

- **Required 2; place: §8, the entry "Change 7; place: §5, the item on Lemma E7 and Hölder", its line "New".**
    - Whose sentence: two sentences of the referee's own first report, which the text had followed; the referee's second look: "Corrects two sentences of my first report ("for any number of sequences"; "its constants for six and seven sequences"). The same wording goes into the matching entry of §8."
    - Old: The Hölder step for any number of sequences, with the tail by a power of c*, is in `kwall/w2/result.final.md`, Lemma 2 (a) (read after the referee's report, its statement and its proof; stated there for a prime q ≥ 5 as the number of sequences:
    - New: The Hölder step with the tail by a power of c* is in `kwall/w2/result.final.md`, Lemma 2 (a), for q sequences, q a prime ≥ 5 (read after the referee's report, its statement and its proof; its proof's line does not use that q is prime:

- **Required 2; place: §5, the item on Hölder.**
    - Whose sentence: two sentences of the referee's own first report, which the text had followed; the referee's second look: "Corrects two sentences of my first report ("for any number of sequences"; "its constants for six and seven sequences"). The same wording goes into the matching entry of §8."
    - Old: Read for six and seven sequences, the bound of its proof is 1025/2097152 and 1025/8388608;
    - New: For seven sequences its statement has Ĥ_7 = 1025/8388608; read for six, which is not a case of its statement, its proof's line gives 1025/2097152;

- **Required 2; place: §8, the entry "Change 7; place: §5, the item on Lemma E7 and Hölder", its line "New".**
    - Whose sentence: two sentences of the referee's own first report, which the text had followed; the referee's second look: "Corrects two sentences of my first report ("for any number of sequences"; "its constants for six and seven sequences"). The same wording goes into the matching entry of §8."
    - Old: Read for six and seven sequences, the bound of its proof is 1025/2097152 and 1025/8388608;
    - New: For seven sequences its statement has Ĥ_7 = 1025/8388608; read for six, which is not a case of its statement, its proof's line gives 1025/2097152;

- **Required 3; place: §2.7, the end of the proof.**
    - Whose sentence: the author's sentence as returned; the referee's second look: "Corrects the author's sentence as returned, which I passed without saying that the proof gives numbers for the prime 5 only." Before the replacement I read the two numbers in my `sums_joint2.out`: its lines "hypothesis c_5 = kappa_5, c_7 = kappa_7: sum = 0.009272208, K' < 1.009273" and "hypothesis c_q = kappa_q for q = 5, 7, 11, 13: sum = 0.009270181, K' < 1.009271"
    - Old: 0.009746709 at 0.0088). ∎
    - New: 0.009746709 at 0.0088). The argument is the same for every prime q with its own hypothesis; the caps of different primes concern different divisors and different groups, so the sets S are maximised prime by prime. With c₅ = 1/120 and c_7 = 1/2016 the sum is 0.009272208; with c_11 = κ_11 and c_13 = κ_13 as well, 0.009270181 (`sums_joint2.out`). ∎

- **Required 4; place: the head paragraph.**
    - Whose sentence: the author's sentence, true when written (the referee's second look: "Brought up to date (the author's sentences, true when written).")
    - Old: **The referee has not yet read the changes.**
    - New: **The referee read the changes at a second look and passed the text with sentences to replace; they are made.**

- **Required 4; place: §8, its first paragraph.**
    - Whose sentence: the author's sentence, true when written (the referee's second look: "Brought up to date (the author's sentences, true when written).")
    - Old: The referee has not read them.
    - New: The referee read them at a second look.

- **Required 4; place: §3, "By the referee's report".**
    - Whose sentence: the author's sentence, true when written (the referee's second look: "Brought up to date (the author's sentences, true when written).")
    - Old: For the largest ratio with three cells, all constant (0.013887 of W′_α(3)), the report does not say whether it was recounted.
    - New: The largest ratio with three cells, all constant (0.013887 of W′_α(3)), was recounted from the definitions, by the referee's second look: it is one of the "5 recounts" of its `t4.out`, 22 elements on Z_245 with P(N_245) = 1/524288.

- **Required 4; place: §3, "By the referee's report".**
    - Whose sentence: the author's sentence, true when written (the referee's second look: "Brought up to date (the author's sentences, true when written).")
    - Old: and the second of them is the case that the report says was not recounted from the definitions
    - New: and the second of them, not recounted at the first look, was recounted from the definitions at the second: P(N_245) = 4097/1073741824

- **Offered 5; place: §3, "By the referee's report", the nearest case with one cell (30 elements by my count of the list).**
    - Whose sentence: the author's sentence; offered by the referee at its second look.
    - Old: (the report does not list those 30 elements)
    - New: (the report does not list those 30 elements; by the referee's second look they are {2, 3, 5, 5, 5, 5, 9, 10, 10, 10, 15, 15, 15, 15, 16, 17, 20, 20, 20, 20, 23, 24, 25, 25, 25, 25, 30, 30, 30, 31} on Z_35)

- **Offered 6; place: §6, point 1.**
    - Whose sentence: the author's sentence; offered by the referee at its second look.
    - Old: (1/54 where all cells are constant)
    - New: (1/54 where all cells are constant; the referee's tests came to 1/8 where cells are not constant, §3)

- **Offered 7; place: §2.6, the remark on the tail.**
    - Whose sentence: the author's sentence telling the referee's remark; offered by the referee at its second look (how its figure was got)
    - Old: it is a lead and has not been refereed:
    - New: it is a lead and has not been refereed; its program counts the patterns without 3 with 35 ≤ N ≤ 61 by the product formula of `root/one` §4 with the prime 3 left out, a count it checked against a plain list for N ≤ 33 only, and it keeps the 5.5·10⁻⁵ for N ≥ 63:

- **Offered 8; place: §2.2, the bracket after the converse.**
    - Whose sentence: the author's sentence; offered by the referee at its second look.
    - Old: In my runs every pair
    - New: In the exhaustive and the planted runs every pair

- **Added; place: Lemma J′, the end of its statement.**
    - Whose sentence: an addition, in the referee's words (its second look, "(5) Your two questions", (a)); against §2.4: it uses (F1) to (F4) of Lemma J (ii), Hölder for Q = 6 and Q = 7 sequences, and c*_m = P_m(2) with c*_m ≤ c*_10 for m ≥ 10.
    - Old: W′_α(3) = 294957/2147483648, decreasing.
    - New: W′_α(3) = 294957/2147483648, decreasing. *Given:* Lemma J (ii) with the events (F1) to (F4) of its proof, and so all that Lemma J is given; Hölder's inequality for six and for seven sequences; c*_m = P_m(2) for even m, not increasing from m = 4 on. (This line "Given" is the referee's wording, given at its second look in answer to a question of mine; checked against the proof before it was added.)

- **Added; place: Theorem 2, the end of its statement.**
    - Whose sentence: an addition, in the referee's words (its second look, "(5) Your two questions", (a)); against §2.7: it uses the hypotheses, the events M_d ⊆ N_d and, for them, what §2.6 uses.
    - Old: Without any hypothesis this is Theorem 1.
    - New: Without any hypothesis this is Theorem 1. *Given:* the hypotheses H(q, c_q) named in each line; beyond them only what Theorem 1 is given, with M_d in place of N_d. The sum: `sums_joint2.out`. (This line "Given" is the referee's wording, given at its second look in answer to a question of mine; checked against the proof before it was added.)
