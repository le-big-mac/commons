*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

## 3. The tests

All counts are exact: integers, all 2^18 signings with first sign + (a signing and its negative are bad together), every divisor of the modulus. The counter is `lib19.py`, written for this text: "bad at d" is decided by slices, one prime power of d after the other (the tower Z[ζ_d] = Z[ζ_(d/p^a)][X]/(Φ_p(X^(p^(a−1)))); this is the recursion of (F1), so the counter does not test (F1) itself); the survivors are carried as a list, so that nineteen elements on Z_4849845 (128 divisors) take about a second. The tests are random, not exhaustive. Every run named here ended without a failure, except the one run that found my error in Lemma Z (part 7), which is named as such. For each clause I say whether a program ASSERTS it.

**The counter** (`check_lib19.py 1 60`; `check-lib19.out`): the brief's two multisets, and random multisets of 4 to 13 elements on seventeen small moduli against T17's `lib17.badvecs` (Kronecker products of the vectors of X^b modulo the cyclotomic polynomials; copied unchanged as `ref17.py`), divisor by divisor and signing by signing:

@@FILE check-lib19.out

**Lemma K′** (`test_k19.py 31 240`). Random multisets of nineteen elements with the single structure at 3, 5, 7 at random levels (moduli 3^a·5^b·7^c or times 11, a ≤ 3, b, c ≤ 2; the single elements pairwise disjoint or not), random sub-multisets A of 2 to 19 elements, every P ⊂ {3, 5, 7}: the exact set of the signings of A bad at D(P) against the set that (a), (b), (c) predict ("cut": A meets some S_p, p ∈ P, without containing it: empty; "not disjoint": empty; otherwise the formula of (b) for P′). ASSERTED: (a), (b), (c), as equality of sets.

@@FILE test-k19-31.out

Not asserted by this program: (K1), (K2) of Lemma K (exponents other than i_p); they enter the next test through W(B) and Z_q(B), which are counted over all divisors of the modulus.

**The setting M: Propositions M1, M2, Lemma Z, Theorems 1 (last two cases) and 2** (`test_m19.py SEED SECONDS [top]`). Random multisets of nineteen elements in the setting M, built by `setm19.build`: the single structure at 3, 5, 7 at random levels (moduli with 3, 5, 7, 11, 13 to the first or second power, 17 to the power 0, 1 or 2, 19 to the power 0 or 1), single elements pairwise disjoint (about 70 per cent; 90 in the mode "top") or drawn at random; at each of 11, 13, 17, 19 a random structure at level 1 or 2 (a full group with single elements and larger subclasses, elements outside it in subclasses, sometimes of one element), the sets S_3 ∪ S_5, S_3 ∪ S_7, … put into one piece in more than half of the cases; in the mode "top" mostly the single structures of 11, 13, 17. The description is then READ FROM THE MULTISET (`setm19.predict`: first split levels, classes, live levels), not from the builder's plan. ASSERTED in every multiset (second version of the program, seeds 13, 14 and 15): the exact W(B) (all divisors 3^a·5^b·7^c of the modulus) equals E_3 ∪ E_5 ∪ E_7 ∪ E_357 and has 64922 + 252·[pairwise disjoint] signings (Proposition M1); for q = 11, 13, 17, 19 the exact Z_q(B) (all divisors with largest prime q and all levels live) equals the union of the admissible F_q(P; v, e) (Proposition M2 (b), both directions); Bad(B) is the union of W and the Z_q (M2 (a)); (seed 15 only) |F_q(P)| equals the formula of M2 (c) for every admissible P; (Z0); (Z17) and (Z19) with their cases of equality and "otherwise at most 4"; when S_3, S_5, S_7 are pairwise disjoint: (Z11), (Z13) with their cases of equality and "otherwise at most 258", "at most 70", and (Zu) (346 and 352); count ≤ 65526, and ≤ 65284 when not pairwise disjoint (Theorem 1); count = 65526 if and only if (iv) to (viii) hold, and = 65524 with (iv) to (vii) and without (viii) (Theorem 2); with (iv), (v), (vi): |Z_11 ∪ Z_13| = 346 − 2·[not (viii)]. The first version (seed 11) asserted the equality of the whole set of bad signings with the predicted set, not of W and the Z_q one by one, and the bounds; its lines below still name 272 and 65278 for all multisets, the numbers of my first draft, which that run did not break (the run of seed 12 did: part 7).

@@FILE test-m19-11.out

@@FILE test-m19-13.out

@@FILE test-m19-14top.out

@@FILE test-m19-15.out

Not asserted: the sentences of the proof of Theorem 2 one by one (which sets are disjoint from which); only the counts that they give. No structure of a prime ≥ 11 at a level above 2 was built. The largest count met when the single elements are not pairwise disjoint is in the lines above; the bound 65284 of Theorem 1 for that case is not claimed to be attained.

**The multiset at which the first form of Lemma Z failed** (`example278.py`; found by `test_m19.py 12 600 top` in its first version, whose error file is `test-m19-12top.failed-on-272.err`):

@@FILE example278.out

**Theorem 1's fourth case by hand-built systems** (`nondisjoint19.py`): systems of the kind in which the single elements of 3, 5, 7 overlap in nine ways, with as much as fits put into the class of nine of 11 and the class of seven of 13. ASSERTED: the exact set equals the predicted set; |W| = 64922; |Z_11| ≤ 278; |Z_13| ≤ 76; count ≤ 65284. The bound 65284 is not met (the largest count is in the last line); I do not claim that it is attained.

@@FILE nondisjoint19.out

**The top of the kind, by types** (`kind19.py 600`): all systems of the kind on Z_4849845 with A_3, A_5, A_7 pairwise disjoint and A_11, A_13 outside A_3 ∪ A_5, up to the symmetries that fix A_3, A_5, A_7 and for one triple T_17 of each kind: every number j = 3, …, 6 of single elements of 7 among the ten of A_11; the element z (the one outside A_3 ∪ A_5 ∪ A_13) in or outside A_11, a single element of 7 or not; the class of three of 17 with its elements of each kind (single element of 3, of 5, of 7, other); the single elements of 19 are the same eighteen elements throughout. Counted exactly. ASSERTED for every system: the count is 65526 − 2·[z is not in A_11], that is Theorem 2's "if" with its formula, and that neither the position of T_17 nor that of the single elements of 7 matters. (The systems of the kind in which A_11 or A_13 meets A_3 ∪ A_5 are not gone through here, nor those in which A_3, A_5, A_7 are not pairwise disjoint; for them the proofs give at most 65174 + 258 + 76 + 8, or 65174 + 272 + 70 + 8, or 65284.)

@@FILE kind19.out

**The crude lemmas B19, C18, L7, D19, S19 and Theorem 1's first three cases** (`test_c19.py SEED SECONDS`). Random multisets of nineteen elements of four kinds: random trees at every prime (T17's generator `random_tree_multiset`, on nineteen moduli built from 3, 9, 27, 5, 25, 125, 625, 7, 49, 343, 11, 121, 13, 169, 17, 19); multisets of the setting M with one to three elements redrawn modulo one prime power; the 3-split (17,1,1) with the eighteen elements D in classes of even sizes modulo 5 and in classes of at least two modulo 7; and (third run only) two live levels of 7 with the classes (7,2^6). ASSERTED in every multiset: the line "asserted in every one" below, that is: |N(B)| ≤ 16668 and N(B) = ⋃ N_q(B); (B5) whole (one level; 12870; = 12870 and heavy; ≤ 10296 otherwise; each level ≤ the first tool's number for its structure); (B7) (≤ the table's number for the structure of the first live level, the least over its full groups; ≤ 2796 if not heavy at 7); (B11) to (B19) (≤ the table's number for the structure); Lemma S19 (count ≤ the row of its 3-split; |Bad \ N| ≤ II + III); Lemma D19 (|X| = 48620; |Bad| ≤ 48620 + |N(B)| + |N′(D)|; |Bad \ (X ∪ N)| ≤ |N′(D)|); Lemma C18 for D = B less u_2 (each level of 5 ≤ the first tool's number outside F_0, together ≤ 2048; at 7 ≤ the table's number for the structure and ≤ 330; ≤ 26 at 11; ≤ 8 at 13; nothing at 17; (E5)); Theorem 1's clauses 65126 and 64982; (third run) Lemma L7 (a second level of 7 with signings only when the first is ((7,2^6); 0), one such level, at most 128).

@@FILE test-c19-21.out

@@FILE test-c19-22.out

@@FILE test-c19-23.out

Not asserted: that the eighteen elements have signings outside F_0 at no more than one level of 5 (I do not claim it; the lemma allows four levels; the runs count how often two levels occurred); the one-to-one map of Lemma D19 as a map (only the two inequalities that it gives); Lemma C18 for eighteen elements that are not of the form B less u_2. The largest numbers met are in the lines "the largest met": the bounds 16668, 3466 (at 7), 2796 (at 7, not heavy), 254 (at 11), and for the eighteen 2048 (at 5), 330 (at 7) and 8 (at 13) were not met; 12870, 10296, the 26 of the eighteen at 11, the per-level 512 and the 128 of Lemma L7 were. (Added after the third referee's report, its change 4: this paragraph is about the runs as returned. They never met two levels of 5 with signings outside sum 0 for the eighteen elements (all three lines say 0), so the 4·512 was tested at one level only; and their lines do not show whether the clause "all sizes even" was ever met above 0. The run added after the reports meets two such levels, signings of the eighteen outside sum 0 at a full group of 7 without a single element, and 2796: the end of this part.)

**The tables** (`tab19.py` → `tab19.out`, `zq19.py` → `zq19.out`): printed in part 2. The program asserts that the two sums of the cases outside the setting M and every row are below 65526.

**Named multisets** (`named19.py` → `named19.out`): the brief's multiset with the sets of Theorem 2 read from it, its reductions (Proposition 3: 65520, 65452, 65258 are the counts without 17, 13, 11), and nine systems built by hand around Theorem 2 (V1 to V9). ASSERTED: the counts named in the lines (65526 for the brief's multiset on both moduli, for V1, V2, V4, V5; 65524 for V3; 65520 for V9), the equality of the exact set with the predicted set wherever the multiset is in the setting M, and "65526 if and only if the conditions hold".

@@FILE named19.out

**A search outside the kind** (the brief's `oddsearch/srchodd.py`, unchanged; a count by a test modulo a prime, checked with a second prime; random starts, 3000 steps a start, 840 seconds each; moduli that the brief's runs did not use). It came to nothing above 65526 and says little (the starts and their best counts are in the lines below).

@@FILE srch-a.out|best count of each start|M 19 seed 1901: starts

@@FILE srch-b.out|best count of each start|M 19 seed 1902: starts
