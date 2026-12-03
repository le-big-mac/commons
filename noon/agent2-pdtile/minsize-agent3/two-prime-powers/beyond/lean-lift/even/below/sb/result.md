# The heavy step divisor by divisor (author sb), revised after two referees and their second looks: |N′(B)| ≤ 2^m·Σ_d c_(h_d)·P(N_d), its numbers for even m from 26 to 100 in exact arithmetic, and, given the lemmas of the limit texts, S1 for every even m ≥ 34

**Proved here on paper, for every even m, every odd n and every multiset B of m elements of Z_n, GIVEN the lemmas of the limit texts that are named in each "Given" line (Lemma J1 of role J, and from J's text also the evenness of |N′(B)| and its bound for c_h; Lemmas N, R, C, E°, E5 and the sum 0.014671 of the first text on the constant, `kconst/one`; Lemma E7 of P2; the definitions, the step of Lemma 2, Lemma 5 and the one-to-one map d ↦ d* of `quarter/two` and `root/one`; the tail bound of `root/one` §4, which rests on a lemma of a further text and stands under the sum 0.014671 and under the bound that is uniform in m; for that bound also Wallis' limit): the inequality of the lead, |N′(B)| ≤ 2^m·Σ over the fully live d > 1 prime to 3 of c_(h_d)·P(N_d(D′_d)), each term with a largest class modulo d (Lemma 1); for each term three bounds by the pattern of d, its number of cells and its number of occupied classes (Lemmas 2, 3) and sharper ones for the first live level of 5 (Lemma 4); and from them (Theorem 5): |N′(B)| ≤ 0.0034766·2^m for every even m ≥ 34, and |N′(B)| ≤ 0.035·C(m, m/2) for every even m ≥ 24, so the planner's S1 for every even m ≥ 34. NOT proved: S1 for m = 26, …, 32 (my number at 26 is 0.0047851·2^m, above J's 0.0046355·2^m; from 28 on it is below J's); the lead's own arithmetic (it is wrong: taken as it stands the sum is 0.0060·2^m at 40 and grows in the unit C(m, m/2)); any of the given lemmas; anything for odd m; β(m) < 1/√m for any m.** Written by one fresh instance on 2 December 2026 (the text as returned: `result.as-returned.md`); proofs by hand; numbers by programs of my own in exact arithmetic (fractions and integers; the uniform bound of Theorem 5 (iii) with integer square roots rounded to the safe side); tested by counts over every signing (the decision "bad" in floating point; referee sbb repeated such counts in integer arithmetic); read as returned by two referees, a part each, and as revised by the same two at short second looks (part 0, item 7); revised after their reports and once more after their second looks (part 9); what was changed after the second looks has been read by nobody; not in Lean, read by no person.

## 0. In short

1. **The lead's inequality is true, and for prime powers a bound of the same form stands in a text already.** Lemma 1 proves it for every divisor and every class, as an identity for the count A_d(B) of the signings that are bad at d and at no d/p. For d = p^i, `root/one`'s Lemma E ("L any class modulo p^i, with ℓ elements … P(bad at d and not bad at 1) ≤ 2^(−(k+2p−5))·c_ℓ") has c_ℓ for any class modulo p^i with the weight of Lemma E° built in, for the event "bad at d and not bad at 1" (which contains every signing of N′ that is bad at d; it is not the event of A_d when i ≥ 2: a signing counted in A_d may have sum 0, as in the two cells of singles of part 8; for d = p the two events are the same, d/p being 1). It is not the lead's inequality: it has no P(N_d(D′)), so the weights of E5 and E7 do not enter through it (for one cell at 5 it gives 1/64), and it is an inequality proved by cases, no identity. (The wording is referee sba's required change 2, held by me against lines 233 to 254 of `root/one`, with referee sbb's clause on d = p from its second look; the text as returned said "it is `root/one`'s Lemma E", which was wrong. For i ≥ 2 neither event contains the other: for the other direction each referee, alone, gives the example of every residue modulo 25 taken twice with all signs +, which is bad at 25 and at 5 and has sum 50, so it lies in Lemma E's event and is not counted in A_25 (counted by me as well: `sblast.out`, part 7; read by nobody).) The lead's search did not find that lemma (its words do not occur there). The lead's inequality itself, with P(N_d(D′)), I did not find in the texts that I searched (part 6).
2. **Where the lead is wrong: its arithmetic, not its inequality.** The class h_d ≥ m/5 is right for the first live level of 5 with ONE cell only. A fully live d with k cells and radical g can have up to k·g occupied classes, and the weights of the limit texts are by cells, not by classes: for the pattern 5 with two cells the weight 1/128 stands against up to ten classes, for {5, 7} the weight 1/256 against up to 35. Taken as it stands (every term at c_(⌈m/(k·g)⌉) times its weight) the lead gives 0.0060380·2^m at m = 40 where it hoped for 0.0030 and the table needs 0.0034766, and in the unit C(m, m/2) it grows with m (0.048 at 40, 0.060 at 200; `sblead.out`). The weights of P2 for {5, 7} (its Lemmas J, J′) are not weights "for every decoration": they hold under a property NS and enter P2's sum through a choice inside a group of patterns; I did not use them.
3. **What repairs it.** Two things about sizes. (a) Many classes are expensive: the rank of the roots ω^y, y ∈ O, is at least #O·φ(g)/g (Lemma 3 (b); a two-line consequence of a step in the proof of `kconst/one`'s Lemma R), so P(v_d exists) ≤ 2^(1−⌈N_d·φ(g)/g⌉) for N_d occupied classes. (b) The classes that pay hold at least the share φ(g)/g of all elements (a greedy basis), and `root/one`'s product lemma (c4) merges them: A_d ≤ 2^m·2^(−(E−1))·c_(max(1, ⌈φ(g)m/g⌉ − 2(E−1))) (Lemma 3 (d)). For the first live level of 5, the largest term, sizes are used exactly: with one cell the term is the largest sum over five class sizes, F5(m) (the lead's point 5 and the planner's statement 8); with two cells it is the largest value of A₁·A₂ − B₁·B₂ over all lists of class sizes (Lemma 4 (c), by program, in exact integers: it is c_(m−9)/128 at every even m from 10 to 100), and with k ≥ 2 cells Lemma 4 (b) goes through the three parity cases of Lemma E°.
4. **The numbers** (Theorem 5; `sbnum-100.out`, `sbgrid-4000.out`, `sbunix.out`; all in exact arithmetic since the revision, and no number of the text as returned has changed). τ(m): proved for m and, by monotony, for every larger even m. τ*(m): for this m only (it uses F5(m) and Lemma 4).

   | m | 26 | 28 | 32 | 34 | 40 | 56 | 60 | 100 |
   |---|---|---|---|---|---|---|---|---|
   | τ*(m), unit 2^m | 0.0047851 | 0.0040774 | 0.0036213 | 0.0034090 | 0.0029868 | 0.0023271 | 0.0022838 | 0.0016748 |
   | τ*(m)/c_m, unit C(m, m/2) | 0.030876 | 0.027283 | 0.025876 | 0.025097 | 0.023824 | 0.021924 | 0.022264 | 0.021044 |
   | τ(m), unit 2^m | 0.0060991 | 0.0054887 | 0.0051835 | 0.0045426 | 0.0042623 | 0.0034691 | 0.0033609 | 0.0024873 |

   So: 0.0034766·2^m holds at each even m from 34 to 54 by τ*, and for every even m ≥ 56 by τ(56) = 0.0034691 and monotony. 0.035·C(m, m/2) holds for m = 24, …, 32 by τ*, for every even m from 34 to 2418 by τ(m) ≤ 0.035·c_m (computed for each of them), and for every even m ≥ 100 by the uniform bound ν(100) = 0.0328004187895…. **For the table's tail: it may take |N′(B)| ≤ min(0.0034766·2^m, 0.035·C(m, m/2)) for every even m ≥ 34, and |N′(B)| ≤ 0.03281·C(m, m/2) for every even m ≥ 100** (ν(100) = 0.0328004187895…, every digit proved), given what Theorem 5 is given.
5. **Against the counts from below.** My even number 2·⌊τ*(m)·2^(m−1)⌋ is 321124 at 26 where the search has 118578 (2.708 times), 3283992296 at 40 where it has 1415753058 (2.320 times), 2.329 times at 60; for r = 10, …, 24 it is 2.466 to 3.000 times T24's exact NP(r). Never below (asserted by the program). At 26 J's 311082 is smaller than mine.
6. **Tests** (part 4): 5,725 multisets in two runs (10 to 18 elements, and four of 22; 2,857 of them with N′ ≠ ∅), every signing, every divisor prime to 3: no signing new at a divisor that is not fully live; every one of the bounds of Lemmas 2, 3, 4 holds at every fully live divisor (4,886 pairs of a multiset and a fully live divisor in the larger run, 2,155 of them with a signing new at the divisor; the bounds are attained, ratio 1.0000, at the patterns 5, 7, 25 and {5, 7}); |N′| ≤ the sum. The two lemmas of arithmetic and linear algebra were checked apart (`sbchk.out`), and the bound of Lemma 4 (b) for two cells against the exact largest share over all lists of class sizes, m = 10, …, 56 (`sbtwo.out`: never exceeded, 1.23 to 1.33 times the largest at 38 to 56; that largest share is the F2(m) of Lemma 4 (c), and the counts of signings attain it). **The tests by signings met no signing at a pattern with three primes, at 125, 49 or {25, 7}, and nothing above 22 elements.** Added at the revision: Lemmas 2, 3 (c), 3 (d) at the pattern {5, 7} by an exact formula on two families of 26 to 44 elements (`sbcomb.out`; crosses, which are referee sbb's family, and combs with two rows): never exceeded; on the second family, in my draws at most 0.1634 of Lemma 3 (d); a listing of the same family by referee sbb reaches 0.1760 at 44 elements (a row of singles with a corner of 26, a row of pairs with a corner of 1, a column of singles; my formula gives the same); every comb with two rows has at least one independent class more than Lemma 3 (d) counts, so the family cannot come near the bound (referee sbb's reason, with the ranks as my program counts them: part 4).
7. **Who has read it.** The text as returned was read by two referees, two fresh instances, each briefed to assume that the text is wrong, a part each. Referee sba (the proofs, and what makes the bound hold for every m; `../report-referee-sba.md`): "In my part the text stands: I found no step that fails, no configuration that a maximum leaves out, and no number that my own programs do not reproduce." Referee sbb (the numbers, by a program of its own; `../report-referee-sbb.md`): "The text stands in my part, as given: every number of Theorem 5 that I recomputed from the words of Lemmas 2, 3, 4 and Theorem 5 came out the same, and no count exceeded a bound." They required six changes (four and two), none to the value of a statement, and named six items missing among what the statements rest on (four and two); part 9 lists each with what I did. That revision added: the exact form of Lemma 4 (c) with my own integers; the exact numbers of Theorem 5 (iii); the new clauses of the "Given" lines; Remarks (e), (f), (g); the tests `sbf2x.py`, `sbunix.py`, `sbwithout.py`, `sbcomb.py`; and parts 0, 5, 6, 7 and 9. *Second looks.* Both referees then took a second look at the revised text (`result.as-at-second-look.md`), each also reading as new what I had made of the other's findings. Referee sba (`../report-referee-sba-2.md`): "The revision stands: no statement's value is touched, my four changes are made, and every number I formed again came out as the text has it." It read the new line of proof for the count of the patterns as new and found it right (its own list agrees for every N up to 45), and required five changes. Referee sbb (`../report-referee-sbb-2.md`): "The numbers stand: every stated digit of ν(100), ν(400), ν(2000), the count of patterns without 3 and Remark (e) came out the same by my own exact programs." Its own program, in rational arithmetic with integer square roots, puts each of the three numbers ν(100), ν(400), ν(2000) inside my interval; it required ten changes, three of them, as it says, to wording that came from its own first report. Neither required a number or a bound of a numbered statement to change. Each second look was short (by the coordinator's files the reports came back 10 and 14 minutes after the referees were asked), and each report says at its end what was not read. **What I changed after the second looks (part 9, second list) has been read by nobody, and will be read by nobody unless a further look reads it**; the lines that take up what the referees drew at their second looks are each marked "read by nobody" where they stand.
8. **What carries what** (referee sbb's finding, formed again by my program; Remark (e)): without Lemma 3 (d) the number 0.0034766·2^m is missed at every even m up to 44 and τ reaches it only at 106, so S1 at 34 to 44 rests on Lemma 3 (d) at the pattern {5, 7} (of the 0.000396729 lost at 34, 0.000396729; at 40, 0.000583649 of 0.000598907; `sblast.out`, part 3), where its bound is the constant 1/512 up to 26 elements, so no count of signings of ten to eighteen elements reaches its dependence on the size there (the narrower wording is referee sbb's at its second look); without Lemma E7 it is missed at 34, without Lemma 4 (c) at 34 and 36; leaving out Lemma 3 (c) changes none of τ*(34), …, τ*(60) and τ(56).

## 1. Setting and words

*From J's final text (`below/j/result.final.md`, part 1, which takes them from `limit/limits.md`, the brief of kpairs and T24).* n is odd, B a multiset of m elements of Z_n, a signing ε gives each element a sign ±1, S_ε(X) = Σ_b ε_b X^b; ε is **bad at d** (d | n) if Φ_d divides S_ε, that is if S_ε(ζ) = 0 for a primitive d-th root of unity ζ (J's (F1)). F_0(B) = "the signs add up to 0" (bad at 1). **N′(B)** is the set of the signings that are not in F_0(B) and are bad at some divisor e > 1 of n with 3 ∤ e. **L** is the part of n prime to 3. c_r = C(r, ⌊r/2⌋)/2^r for r ≥ 1; I put c_0 = 1. P_n(u) is the probability that n independent signs add up to u; P_n(u) ≤ c_n. A **class modulo M** (M | n) is the sub-multiset of the elements of B that are ≡ x (mod M), counted with repetitions. A **decoration** is a finite multiset D of elements of Z_M (M odd), r = |D|; for a signing η of D, Q_η(X) = Σ η_b X^b. Beside a class H of h elements modulo M: r = m − h, and **D′** is the decoration on Z_M made of the other elements, each lowered by x and read modulo M; T is the sum of the signs on H, η the signing of D′.

*From `kconst/one/result.md` ("What is claimed" and §1), for a decoration D on Z_M and d | M, d > 1.* **v_d(η)** is the integer with Q_η(ζ_d) = −v_d when there is one ("v_d exists"; it does not depend on the primitive root). g = rad(d), d₀ = d/g; a **cell** of d is a class modulo d₀ occupied by D ∪ {0}; the **zero cell** is the class of 0; **k(d)** is the number of cells; an element b in the cell c has the **place** y = ((b mod d) − c)/d₀ ∈ Z_g. "**v_d is new at d** if v_d exists and v_d ≠ v_(d/p) for every prime p | d (v_(d/p) not existing counts as different)." The event of P2 (`kpairs/p2/result.final.md`), with the parity: **N_d(D)** := { η : v_d(η) exists, v_d(η) ≡ r (mod 2), v_d is new at d }; P(N_d(D)) is its share among the 2^r signings.

*From `root/one/result.md` §1, §4 and `quarter/two/result.md` §1 (for a multiset B).* A cell of d seen through a prime p | d is **p-full** if its p classes by the place modulo p are all occupied; d is **fully live** "if for every prime p | d some cell of d is p-full". A level i of p is live "if some class modulo p^(i−1) has all its p subclasses modulo p^i occupied"; for a fully live d the **rank** j_p(d) is the position of v_p(d) among the live levels of p. The **pattern** of d is d* = the primes of d with their ranks; "G(d*) := max_p (1 + (j_p − 1)(p − 1))", P(d*) its largest prime, "N(d*) := G(d*) + P(d*) − 1". (T5): a fully live d has at least G(d*) cells. (T6): "A fully live d is determined by its primes and their ranks".

*Mine, for this text.* For d | n, d > 1: **A_d(B)** is the number of the signings of B that are bad at d and at no d/p, p a prime of d. **N_d** (when no decoration is named) is the number of the occupied classes of B modulo d, **h_d** the size of a largest class modulo d, H_d such a class and D′_d the decoration on Z_d beside it. φ is Euler's function, s(d*) := Σ over the primes p of d* of (p − 2). **FL′(B)** is the set of the fully live divisors d > 1 of n that are prime to 3. Cells, places, p-full, fully live, live levels, ranks and patterns depend only on which classes modulo the divisors of d are occupied, and are not changed by adding a constant to every element; so they are the same for B and for D′_d ∪ {0} (which is B lowered by x and read modulo d, with H_d shrunk to the one element 0): **the words of the two families of texts agree, and the class H_d is the place 0 of the zero cell, which the limit texts count as occupied.**

## 2. The statements, each with its "Given"

**Lemma 1 (the heavy step, divisor by divisor).** *Given: Lemma J1 (i) of J's text (an identity, proved there from the definitions); for (i) the step in the proof of `quarter/two`'s Lemma 2, as J's Remark R (second way) uses it: if ε is bad at d > 1, p | d and no cell of d is p-full, then ε is bad at d/p (read by me in J's text, where it "rests on that text's Lemma 1 and its statement (1)"; its proof in `quarter/two` not read by me; referee sba read it).* Let m be even, n odd, B a multiset of m elements of Z_n.

- (i) Every signing of N′(B) is bad at some d ∈ FL′(B) and at no proper divisor of that d. So |N′(B)| ≤ Σ over d ∈ FL′(B) of A_d(B).
- (ii) For every divisor d > 1 of n (prime to 3 or not, fully live or not) and every class H of h elements of B modulo d, with D′ the decoration on Z_d beside it and r = m − h:

  A_d(B) = Σ over η ∈ N_d(D′) of C(h, (h + v_d(η))/2) ≤ c_h·2^m·P(N_d(D′)).

- (iii) **|N′(B)| ≤ 2^m·Σ over d ∈ FL′(B) of c_(h_d)·P(N_d(D′_d)).**

**Lemma 2 (the weights; they are the texts').** *Given: `kconst/one`'s Lemma E° ("For d = p^i: P(v_d new at d, v_d ≡ r mod 2) ≤ 2^(−(k(d)−1))·4^(−(p−2))"), Lemma E5 ("for d = 5^i of pattern 5 the bound is 257/32768"), Lemma C ("any D, any d > 1 … P(v_d is new at d) ≤ 2^(−(k(d)−1)) · ∏ over the primes p | d of 2^(−(p−2))"); P2's Lemma E7 ("For d = 7^i of pattern 7 (the first live level of 7): P(N_d) ≤ H_6 = 4097/8388608"); (T5). The first three I read with their proofs; E7 in its statement only.* Let d ∈ FL′(B) have the pattern d* and k = k(d) cells, and let D′ be the decoration on Z_d beside any class modulo d. Then k ≥ G(d*) and P(N_d(D′)) ≤ ω(d*, k), where

  ω(d*, k) = 2^(−(k−1))·4^(−(p−2)) for d* = p^j; the smaller of this and 257/32768 for d* = 5; the smaller of this and 4097/8388608 for d* = 7; 2^(−(k−1))·2^(−s(d*)) for two primes or more.

**Lemma 3 (classes).** *Given: for (b) the step (i) in the proof of `kconst/one`'s Lemma R ("rk_g(O) = Σ_x u_x − m"); this step stands there for a prime p ∈ A(O) and nonempty O (the paragraph of that proof begins "Let p ∈ A(O), g′ = g/p"); its proof (the map ⊕U_x → Q(ω) and (1.3)) uses neither, and it is used here for every prime p | g, an empty slice having U_x = 0 (referee sba's clause, held by me against the source); for (c), (d) its (1.2) and the proof of its Lemma C (the events for the cells are independent; a cell needs s^c ∈ K_g ∩ Q^(O_c); if some signing has v_d new at d then Σ_(c ≠ 0) rk_g(O_c) + rk_g(O_0*) − 1 ≥ (k − 1) + Σ_(p | d) (p − 2), which rests on its Lemmas N and R); for (d) the product lemma (c4) and (c1), (c2) of `root/one` §2, proved again in part 3.* Let d ∈ FL′(B), g = rad(d), d* its pattern, k its number of cells, N_d its number of occupied classes, P the largest prime of d.

- (a) k − 1 + P ≤ N_d ≤ k·g, and h_d ≥ ⌈m/N_d⌉.
- (b) (the rank lemma) For g odd and squarefree, ω a primitive g-th root of unity and O ⊆ Z_g: dim_Q span{ω^y : y ∈ O} ≥ #O·φ(g)/g.
- (c) A_d(B) ≤ 2^m·c_(h_d)·2^(1 − ⌈N_d·φ(g)/g⌉).
- (d) A_d(B) ≤ 2^m·2^(−(E−1))·c_(max(1, A − 2(E−1))) with E = max(⌈N_d·φ(g)/g⌉, k + s(d*)) and A = ⌈φ(g)·m/g⌉.

**Lemma 4 (the first live level of 5, with sizes).** *Given: `kconst/one` §5 for d = 5^i ("v_d exists iff every cell c ≠ 0 is flat … and in the zero cell s^0_y = w for all y ≠ 0; then v = w − s^0_0"; (5.1): "v_d ≡ r (mod 2) iff w ≡ F_o (mod 2)"), its Lemma N, the Hölder step in the proof of its Lemma E5 (Σ_(w ≠ 0) ∏_(y=1..4) P_(n_y)(w) ≤ 257/32768 for even n_y ≥ 2) and c*_n ≤ 1/4; (c4).* Let m be even and d = 5^i ∈ FL′(B) of pattern 5, with k cells.

- (a) If k = 1: A_d(B) ≤ F5(m) := the largest value of Σ_(w ≠ 0) ∏_(y=0..4) C(n_y, (n_y + w)/2) over the lists of five even sizes n_y ≥ 2 with sum m. (Such a d has a signing only if m ≥ 10.)
- (b) If k ≥ 2: A_d(B) ≤ 2^m·max(Φ_A(m, k), C₀(m, k) + Φ_C(m, k)), where

  Φ_A(m, k) = 2^(−(k+5))·c_(max(1, ⌈4m/5⌉ − 2(k+5))),
  Φ_C(m, k) = c_(⌈m/(5k)⌉)·(k − 1)·2^(−(k−2))·257/131072,
  C₀(m, k) = max over even z, 10 ≤ z ≤ m − 2(k − 1), of Ĝ(z)·2^(−(k−2))·c_(max(1, ⌈4(m−z)/5⌉ − 2(k−2))),
  Ĝ(z) = max of c_h·Σ_(w ≠ 0) ∏_(y=1..4) P_(n_y)(w) over even h ≥ n_1 ≥ … ≥ n_4 ≥ 2 with h + n_1 + … + n_4 = z.

- (c) If k = 2: A_d(B) ≤ 2^m·F2(m), where F2(m) is the largest value of A₁·A₂ − B₁·B₂ over all lists of the class sizes of two cells with m elements together, at most five classes in each and five in at least one; for a cell with the sizes n_y: B = ∏_y P_(n_y)(0), and A = Σ_u ∏_y P_(n_y)(u) if it has five classes, A = B if not. **F2(m) = c_(m−9)/128 for every even m from 10 to 100**, at five singles beside (m − 9, 1, 1, 1, 1): a computed fact over all lists, for the sizes computed, in exact integers (2^m·(A₁·A₂ − B₁·B₂) is an integer; `sbf2x.out`); not a formula proved for every m.

**Theorem 5 (the numbers).** *Given: Lemmas 1 to 4 and all that they are given; (T6); for the patterns outside the list: the sum of the base weights of all patterns without 3, "< 0.014671" (`kconst/one`, §6b, row (0), and its Theorem 2 (0); a sum by its programs ("`sums3.py` lists the 16,581 patterns with N ≤ 33 one by one, with the weights of each shape, and bounds those with 35 ≤ N ≤ 61 by the first text's weights (2.4·10^(−6) in all)") with `root/one`'s tail; my own list of the 1,961 patterns with N(d*) ≤ 33 gives 0.0146121 for them, as P2's text has it); for (ii) the evenness of |N′(B)| (J's text, (J3): "N′(B) is closed under negating all signs and no signing is its own negative, so |N′(B)| is even"; proved there in its part 3 from the definitions, so it does not rest on that text's Theorem V); for (iii) also: c_h < √(2/(π(h + 1/2))) for h ≥ 1 (J's text, proof of Corollary J5: "c_h < √(2/(π(h + 1/2))) for every h ≥ 1"; that proof takes Wallis' limit); `root/one` §4: "cnt(N)·√N·2^(−(N−2)) ≤ 2·√(2u + 1)·(u + 1)·x^u" with its "u = (N − 1)/2, x < 0.5783", which that text takes from a further one ("A(N − 1) ≤ 2^(N−1)·(u + 1)·x^u, u = (N − 1)/2, x < 0.5783 (proof of Lemma W there)", "there" being `sign-four-result.md`, which the same passage names; neither checked by me; by its report referee sbb checked the bound with a count of its own for odd N from 63 to 399); `root/one`'s product formula with the prime 3 left out (J(P, g)·∏ over the primes q with 5 ≤ q < P of (1 + J(q, g)): a pattern without 3 is a rank for P and a rank or absence for each smaller prime from 5 on; proved in a line in the proof of (iii), and equal to my list of the patterns for every N ≤ 41); and Wallis' limit k·C(2k, k)²/16^k → 1/π (classical; not proved here). The numbers are outputs of `sbnum.py`, `sbgrid.py` (exact fractions; F2(m) in exact integers) and `sbunix.py` (rational arithmetic, integer square roots rounded to the safe side; `sbuni.py` is the first version, in floating point).* Let 𝓛 be the list of the eighteen patterns 5, 7, 25, {5, 7}, 125, {25, 7}, {5, 11}, 11, 49, {5, 49}, {5, 13}, {7, 11}, 625, {125, 7}, 13, {5, 7, 11}, {25, 11}, {25, 49}. For a pattern d*, k ≥ G(d*) and N ≥ 1 let t(m; d*, k, N) be the least of c_(⌈m/N⌉)·ω(d*, k), c_(⌈m/N⌉)·2^(1−⌈Nφ/g⌉) and the bound of Lemma 3 (d), and

  T(m; d*) = max over k ≥ G(d*) and k − 1 + P ≤ N ≤ k·g of t(m; d*, k, N),  ρ = (0.014671 − Σ over 𝓛 of the base weights)/2 = 0.000056938,
  **τ(m) = Σ over d* ∈ 𝓛 of T(m; d*) + ρ**,  τ*(m) = τ(m) with T(m; 5) replaced by max(F5(m)/2^m, max over k ≥ 2 of the smaller of max_N t(m; 5, k, N) and the bound of Lemma 4 (b), and for k = 2 also of F2(m)).

- (i) For every even m ≥ 10 and every B: |N′(B)| ≤ τ(m)·2^m. τ does not increase with m; so |N′(B)| ≤ τ(m₀)·2^m for every even m ≥ m₀. τ(56) = 0.0034691: **|N′(B)| ≤ 0.0034766·2^m for every even m ≥ 56.**
- (ii) For every even m ≥ 10 and every B: |N′(B)| ≤ τ*(m)·2^m, and, |N′(B)| being even, |N′(B)| ≤ 2·⌊τ*(m)·2^(m−1)⌋. The table of part 4 has τ*(m) for m = 26, …, 100; τ*(m) ≤ 0.0034766 for every even m from 34 to 100 (at 32: 0.0036213). With (i): **|N′(B)| ≤ 0.0034766·2^m for every even m ≥ 34.**
- (iii) For every even m ≥ M₀ and every B: |N′(B)| ≤ ν(M₀)·C(m, m/2), with 0.032800418789526 < ν(100) < 0.032800418789527, 0.032087186114398 < ν(400) < 0.032087186114399, 0.031933419497962 < ν(2000) < 0.031933419497963 (ν is defined in the proof; `sbunix.out`: rational arithmetic, each root an integer square root rounded up for the upper and down for the lower number, which differ by less than 10⁻³⁰, so every printed digit is proved). The first version, in floating point with each term multiplied by 1 + 10⁻⁹, printed 0.032800419, 0.032087186, 0.031933420: no digit that the text as returned stated has moved, and its bounds ν(100) < 0.032801, ν(400) < 0.032088, ν(2000) < 0.031934 hold. τ(m) ≤ 0.035·c_m for every even m from 34 to 2418, and τ*(m) ≤ 0.035·c_m for m = 24, …, 32 (at 24, which table (D) does not have: τ*/c_m = 0.030340). So **|N′(B)| ≤ 0.035·C(m, m/2) for every even m ≥ 24, and ≤ 0.03281·C(m, m/2) for every even m ≥ 100** (m = 24, …, 32 by τ*, 34 ≤ m ≤ 98 by τ, m ≥ 100 by ν(100); the range of τ up to 2418 is true and not needed).
- (iv) **The planner's S1, |N′(B)| ≤ min(0.0034766·2^m, 0.035·C(m, m/2)), holds for every even m ≥ 34.** Not shown for m = 26, …, 32.

**Remarks.** (a) *It does not see "spread" or "heavy".* Nothing in Lemmas 1 to 4 asks that a class be large or small; the searcher's lift to a spread multiset changes nothing in them. (b) *A prime above m/2.* For d = p^i fully live and m even, A_d(B) > 0 needs m ≥ 2p; so a power of a prime above m/2 has no term. (A count of elements in the three cases of the proof of Lemma E°: an odd full cell beside the p − 1 occupied other classes of the zero cell and H_d; two odd full cells; or even classes of at least 2 elements, p of them in a cell c ≠ 0, or p − 1 in the zero cell beside H_d, where h_d is even if k = 1 and a further cell holds at least 2 elements if k ≥ 2. By hand only; the tests have the case p = 7, m = 14 and p = 11, m = 22.) For a composite d with such a prime I have no such remark. (c) *The modulus prime to 3* is used in the choice of the divisors only: Lemma 1 (ii), Lemmas 2 and 3 hold for every divisor of an odd n (with `kconst/one`'s weight 17/128 for the pattern 3); the sums of Theorem 5 are over the patterns without 3. (d) *Odd m.* Lemma 1 (ii) fails for odd m in its inequality (the parity that counts is the other one, as J's Remark J6 (a) says); the identity for A_d holds with the event "v_d ≢ r". (e) *What carries what (referee sbb's finding; formed again by my `sbwithout.py`, part 4; at its second look referee sba formed the five lines again by a program of its own, by its report).* With Lemma 3 (d) left out, τ*(m) is above 0.0034766 at every even m from 26 to 44 and τ(m) reaches 0.0034766 only at m = 106; with Lemma 3 (c) left out, τ*(34), …, τ*(60) and τ(56) do not change; with Lemma E7 left out (the pattern 7 at Lemma E°'s weight), τ* is above at 34 and at or below from 36 to 60, and τ reaches it at 60; with Lemma 4 (c) left out, τ* is above at 34 and 36. So S1 at 34 to 44 rests on Lemma 3 (d). (f) *A cross that attains Lemma 2 (the best of all crosses up to 24 elements, of those listed or drawn beyond; referee sbb's; formed again by my `sbcomb.py`; referee sba at its second look: "The argument is right.").* On Z_35 the multiset with the column (m − 9, 1, 1, 1, 1, 1) on the coset of order 7, four singles on the coset of order 5 and an empty corner has A_35(B)/2^m = c_(m−9)/256 for every even m ≥ 10 by the argument (computed for m = 10 to 60): the sums of the row are α = ±1, those of the column β = −α, so the share of the signings bad at 35 is 2·2^(−4)·2^(−5)·P_(m−9)(1); none of them is bad at 5 or at 7 (modulo 5 the column has the sum −6α against α; modulo 7 the row has 4α against −α; referee sba's clause, checked by hand). So Lemma 2 with the true h_d is attained at the pattern {5, 7} at each of these sizes. *(Referee sbb's listing at its second look, formed again by my `sblast.py`, part 6; read by nobody.)* Among all crosses of 10 to 24 elements (1, 8, 38, 135, 400, 1043, 2465, 5390 crosses at the eight sizes) the largest share is c_(m−9)/256 at each size; the cross with the heavy class on the coset of order 5 ties, and so does the one with the heavy class at the corner (the last from my listing). *Given:* the comb formula of part 4. *It does not reach:* that this cross is the best beyond 24 elements; there it is the best only among the crosses listed or drawn. (g) *Two leads not taken (marked as leads; nothing of them is proved here).* Both referees computed the exact largest share for k cells at the first live level of 5, each alone (by their reports: sba for k up to 8 and m up to 60, with "For k = 3 the exact value is 0.4446 to 0.5272 of Lemma 4 (b) at m = 26, …, 60"; sbb for k = 2 to 6 and every even m up to 100); such maxima could stand in the place of Lemma 4 (b) and would make τ* smaller where the term of the pattern 5 comes from three cells or more (m = 30, 50 to 60, 68 to 100: referee sba's report, and my `sblast.out`, part 1), not at 26, 28, 32 to 48 or 62 to 66, where it comes from one cell. I formed only the case k = 2 (Lemma 4 (c)). And referee sba's consequence not drawn: "P2's weights could enter as a maximum over the group {5, {5, 7}} for B, as in P2's own sum"; I did not try it. *(Referee sba's estimate at its second look; its arithmetic formed again by my `sblast.py`, part 2; a lead, not a statement; read by nobody.)* If, for a multiset with a signing bad at 5^a, P2's weight W′_α(k) may be taken for every d = 5^a·7^b beside H_d (and the term of 5^a is 0 if there is no such signing), the two terms of 5 and {5, 7} become max(T(m; {5, 7}), term of 5 + min(T(m; {5, 7}), W′_α(1)/2)), and in the place of τ* there would stand 0.0031694, 0.0027346, 0.0026201, 0.0025227 at m = 26, 28, 30, 32, all below 0.0034766: S1 would follow at 26 to 32 as well. *Given, if it were proved:* P2's Lemma J (i), (ii) and J′, which the referee used in their statements only, and Lemma J1 (i). *It does not reach:* any statement of this text; nothing of it is proved, by the referee or by me, and no statement is changed for it.

## 3. The proofs

**Proof of Lemma 1.** (ii) Let d | n, d > 1, H a class of h elements modulo d, and ε a signing with its part η on D′ and the sum T of its signs on H. Lemma J1 (i) with M = d: for every divisor d′ of d and a primitive d′-th root of unity ζ, ε is bad at d′ iff T = −Q_η(ζ) (its words, with d′ for its d and d for its M), that is, iff v_(d′)(η) exists and equals T. So ε is bad at d and at no d/p exactly if v_d(η) exists, T = v_d(η), and for every prime p | d the value v_(d/p)(η) does not exist or is not T = v_d(η): that is, v_d is new at d, and T = v_d(η). For a fixed η the number of signings of H with sum v is C(h, (h + v)/2), read as 0 unless v ≡ h (mod 2) and |v| ≤ h. m is even, so h ≡ r (mod 2): only the η with v_d(η) ≡ r contribute, and these are the η ∈ N_d(D′). This is the equality. Each binomial coefficient is at most c_h·2^h, and |N_d(D′)| = 2^r·P(N_d(D′)), with 2^h·2^r = 2^m.

(i) Let ε ∈ N′(B): it is bad at some e | L, e > 1, and not at 1. Among the divisors of e at which ε is bad let d be minimal for divisibility; d > 1. If for a prime p | d no cell of d were p-full, ε would be bad at d/p by the step of `quarter/two`'s Lemma 2, against the choice of d. So d is fully live and prime to 3, and ε is bad at no proper divisor of d, in particular at no d/p: ε is counted in A_d(B). (A signing may be counted at two divisors; my tests met no such multiset.) (iii) is (i) and (ii) with H = H_d. ∎

**Proof of Lemma 2.** D′ ∪ {0} is B lowered and read modulo d (part 1), so d is fully live for it, with the same cells, k and pattern (the live levels of p up to v_p(d) are seen modulo d). The lemmas of `kconst/one` are stated for every decoration D on every odd modulus divisible by d, with cells, ranks and patterns "for the multiset B" = D ∪ {0}, and with no condition on the parity of r = |D|: in Lemma E° the parity enters through (5.1), which is about r as it is. Lemma E5 for k ≥ 2 is Lemma E°'s 1/128, and for k = 1 its event forces the four class sizes to be even. Lemma C has no parity. E7 is used as stated. k ≥ G(d*) is (T5). ∎

**Proof of Lemma 3.** (a) Some cell is P-full: its P classes by the place modulo P are occupied, each holds an occupied class modulo d; every other cell holds one. A cell has g places. The N_d classes hold m elements.

(b) By induction on the number of primes of g. For g = 1 the rank is #O ∈ {0, 1}. Let p | g, g′ = g/p, and in the notation of `kconst/one` §3 let O_x ⊆ Z_(g′) be the slices of O, U_x their spans, u_x = dim U_x and m′ = dim ∩_x U_x (over all x ∈ Z_p; an empty slice has U_x = 0). Its step (i): rk_g(O) = Σ_x u_x − m′. Now m′ ≤ min_x u_x ≤ (1/p)·Σ_x u_x, so rk_g(O) ≥ (1 − 1/p)·Σ_x rk_(g′)(O_x) ≥ (1 − 1/p)·(φ(g′)/g′)·Σ_x #O_x = #O·φ(g)/g.

(c), (d) Take H_d as the class of 0. In a cell c let O_c be its occupied places (for the zero cell O_0*, with the place 0 of H_d), and n_y the number of elements of B at the place y. Sort the places of the cell by n_y, largest first (in the zero cell the place 0 first: h_d is the largest of all), and let 𝔅_c be the greedy basis: a place is taken if its ω^y is not in the span of those taken before. Then 𝔅_c meets the first t places in exactly as many places as their rank, which is at least tφ(g)/g by (b). With n_(t) the t-th size and n_(T+1) = 0, Abel's summation gives

  Σ_(y ∈ 𝔅_c) n_y = Σ_t (n_(t) − n_(t+1))·#(𝔅_c ∩ first t) ≥ (φ(g)/g)·Σ_t (n_(t) − n_(t+1))·t = (φ(g)/g)·(the number of elements in the cell).

The relations supported on 𝔅_c are 0, so the map that forgets the places of 𝔅_c is one to one on W_c = K_g ∩ Q^(O_c): given the sums at the other places, at most one point of W_c is possible, and it prescribes the sum at each place of 𝔅_c (in the zero cell: at each place of 𝔅_0 other than 0, and the value v). The sums at different places are independent, and a sum of n signs takes a given value with probability at most c_n. So, by (1.2) and the independence of the cells, P(v_d exists) ≤ ∏ over the cells and the places y ∈ 𝔅_c other than the place of H_d of c_(n_y), and by Lemma 1 (ii)

  A_d(B)/2^m ≤ c_(h_d)·P(v_d exists and is new) ≤ ∏ over all places of all 𝔅_c of c_(n_y)  (∗)

a product of R = Σ_c rk_g(O_c) factors whose sizes add up to at least φ(g)m/g. R ≥ N_d·φ(g)/g by (b). Each factor other than c_(h_d) is at most 1/2: this is (c). If A_d(B) > 0 some signing has v_d new at d, and then R ≥ k + s(d*) by the proof of Lemma C. The product lemma (below) bounds (∗) by 2^(−(R−1))·c_(max(1, A′ − 2(R−1))), A′ ≥ A the sum of the sizes; this does not increase when R grows or A′ grows (below); with R ≥ E it is (d).

*The product lemma, `root/one`'s (c4), in the form used.* For integers a_1, …, a_E ≥ 1 with sum A: ∏ c_(a_j) ≤ 2^(−(E−1))·c_(max(1, A − 2(E−1))). For t, b ≥ 1: c_t·c_b ≤ (1/2)·c_(max(1, t+b−2)). (If b = 1 this is c_t ≤ c_(max(1, t−1)); c does not increase. If t, b ≥ 2, replace an odd index by the next even one, which does not change c; f(j) = c_(2j) has f(j+1)/f(j) = (2j+1)/(2j+2), increasing in j, so f(i)·f(j) ≤ f(1)·f(i+j−1), and f(1) = 1/2.) Induction on E: the product of the first E − 1 is at most 2^(−(E−2))·c_t with t = max(1, A − a_E − 2(E−2)), and c_t·c_(a_E) ≤ (1/2)·c_(max(1, t + a_E − 2)) ≤ (1/2)·c_(max(1, A − 2(E−1))). *Monotony:* when E grows by 1 the bound is multiplied by (1/2)·c_(max(1, X−2))/c_(max(1, X)) ≤ (1/2)·(4/3) (`root/one`'s (c2): the quotient is 2j/(2j − 1) ≤ 4/3 for X = 2j or 2j − 1 ≥ 3, and 1 for X ≤ 2). Also c_a·c_b ≤ c_(a+b), from the first inequality and (1/2)·c_(max(1, n−2)) ≤ c_n. ∎

**Proof of Lemma 4.** D′ = D′_d beside H_d, the place 0 of the zero cell; n_1, …, n_4 are the sizes of the other places of the zero cell, z the number of elements of B in the zero cell. By `kconst/one` §5 the event N_d(D′) needs: every cell c ≠ 0 flat with a value u_c, the zero cell with s_y = w for y = 1, …, 4, w ≡ F_o (mod 2), and (Lemma N) not all of w, u_c equal to 0; then v_d = w.

(a) k = 1: all of B lies in the five classes of one cell, F_o = 0, and by Lemma 1 (ii) the signings counted are those with T = w and four sums equal to w ≠ 0: five equal class sums other than 0. Their number is Σ_(w ≠ 0) ∏_(y=0..4) C(n_y, (n_y + w)/2), which is 0 unless the five sizes have one parity; m is even, so they are even, and at least 2.

(b) k ≥ 2. Which case holds is decided by B. *Case A: F_o odd.* Then w is odd, n_1, …, n_4 are odd, and Σ_w ∏_(y=1..4) P_(n_y)(w) ≤ the product of c_(n_y) over the three largest of them. An odd cell is full and flat, with probability at most the product of c over its four largest classes; any other cell c ≠ 0 is flat with probability at most the product of c over all its classes if it is not full (each sum is 0) and over its four largest if it is. With c_(h_d) this is a product of c's over a set of classes that holds, in every cell, the four largest classes or all of them, hence at least 4m/5 elements; their number is at least 1 + 3 + 4·F_o + (k − 1 − F_o) ≥ k + 6. By the product lemma and its monotony: at most Φ_A(m, k). *Case B: F_o even, at least 2.* Two odd full cells give eight factors, the zero cell its three largest other classes or all (if one of the four places is empty, w = 0 and every occupied one has sum 0), the k − 3 other cells at least one each: again at least k + 6 factors with H_d, on at least 4m/5 elements: Φ_A(m, k). *Case C: F_o = 0.* Every cell c ≠ 0 has an even number of elements, so u_c is even, and w is even; z is even. The event lies in the union of C_0 = {w ≠ 0, all cells flat} and the C_c = {u_c ≠ 0, all cells flat}, c ≠ 0. For C_0: the four sizes n_y are even and at least 2, so h_d = z − Σ n_y is even, and c_(h_d)·Σ_(w ≠ 0) ∏ P_(n_y)(w) ≤ Ĝ(z); each of the k − 1 other cells is flat with probability at most c_(⌈4|c|/5⌉) (the product of c over its four largest classes, or all, and c_a·c_b ≤ c_(a+b)), and at least 2 elements lie in each; the product lemma for these k − 1 factors gives 2^(−(k−2))·c_(max(1, ⌈4(m−z)/5⌉ − 2(k−2))). For C_c: the five classes of c are even and at least 2, and Σ_(u ≠ 0) ∏_(y ∈ Z_5) P_(n_y)(u) ≤ c*_(n) · Σ_(u ≠ 0) ∏ over four of them ≤ (1/4)·(257/32768); the k − 2 further cells c′ ≠ 0 cost at most 1/2 each, the zero cell at most 1; summed over c: (k − 1)·2^(−(k−2))·257/131072, times c_(h_d) ≤ c_(⌈m/(5k)⌉) by Lemma 3 (a).

(c) k = 2. By Lemma 1 (ii), A_d(B)/2^m is the sum over the η ∈ N_d(D′) of 2^(−r)·P_(h_d)(v_d(η)). Such an η has the second cell flat with a value u, the zero cell with s_y = w for y = 1, …, 4, and (w, u) ≠ (0, 0); then v_d = w. So A_d(B)/2^m ≤ Σ over (w, u) ≠ (0, 0) of ∏_(y=0..4) P_(n⁰_y)(w)·∏_(y=0..4) P_(n¹_y)(u), with n⁰_0 = h_d and P_0(u) = 1 for u = 0 and 0 otherwise; this is A₁·A₂ − B₁·B₂ (a cell with an empty class allows only the value 0, so its A is its B). One of the two cells has five occupied classes, because d is fully live. ∎

**Proof of Theorem 5.** By Lemma 1 (i), |N′(B)| ≤ Σ over d ∈ FL′(B) of A_d(B), and by (T6) different d have different patterns, none with the prime 3.

(i) For d with pattern in 𝓛, k cells and N_d classes: A_d(B)/2^m is at most each of the three numbers of t(m; d*, k, N_d), by Lemma 1 (ii) with Lemma 2 and h_d ≥ ⌈m/N_d⌉, by Lemma 3 (c), and by Lemma 3 (d); and (k, N_d) is in the range of the maximum by (T5) and Lemma 3 (a). For d with pattern outside 𝓛: A_d(B)/2^m ≤ (1/2)·ω(d*, k) ≤ half the base weight of d*, and the base weights of all patterns without 3 add up to less than 0.014671; the eighteen of 𝓛 add up to 0.014557123. *Monotony:* for fixed (k, N) each of the three numbers does not increase with m (⌈m/N⌉ and ⌈φm/g⌉ do not decrease, c does not increase), and the range of (k, N) does not depend on m. The program stops the two loops only where every further value is below the largest found (for larger k: half the weight; for larger N: 2^(−⌈Nφ/g⌉)), and asserts the monotony of τ on the range computed.

(ii) The same, with Lemma 4 for the pattern 5; the evenness of |N′(B)| is J's (referee jb's line: closed under negating all signs).

(iii) *Two bounds for c.* c_h < √(2/(π(h + 1/2))) for h ≥ 1 (proved in J's text, proof of Corollary J5, with Wallis' limit), and c_m > √(2/(π(m + 1))) for even m = 2k: (k + 1/2)·f(k)² has the quotient (2k+3)(2k+1)/(2k+2)² < 1 and the limit 1/π. So c_h/c_m < √((m + 1)/(h + 1/2)), and for h ≥ m/N with N ≥ 2 this is at most √N. *Listed patterns, m ≥ M₀:* A_d(B)/C(m, m/2) is at most √N·ω(d*, k), at most √N·2^(1−⌈Nφ/g⌉), and, if φM₀/g − 2(E−1) ≥ 1, at most 2^(−(E−1))·√((M₀ + 1)/(φM₀/g − 2(E−1) + 1/2)) (the quotient (m + 1)/(φm/g − 2(E−1) + 1/2) decreases in m); u(d*; M₀) is the largest over (k, N) of the least of the three. *Other patterns, every m:* with w = ω(d*, G(d*)) the term is at most sup over N of √N·min(w, 2^(1−Nφ/g)) ≤ w·√((log₂(1/w) + 1)·g/φ(g)) (the second function decreases in N beyond g/(2φ·ln 2), and the two meet at N = (log₂(1/w) + 1)·g/φ). My program lists the 1,943 patterns without 3 outside 𝓛 with N(d*) ≤ 33 and adds this up: 0.000278. For N(d*) ≥ 35: w ≤ 2^(−(N−2)) (`kconst/one` §6: "Each weight is at most the first text's 2^(−(N(d*)−2))"), x ↦ 2^(−x)·√(x + 1) decreases, and g/φ(g) ≤ ∏ over the odd q from 5 to P of q/(q − 1) ≤ ∏ √(q/(q − 2)) = √(P/3) ≤ √(N/3); so the term is at most 2^(−(N−2))·√N·(N/3)^(1/4). For 35 ≤ N ≤ 61 the number of the patterns without 3 with N(d*) = N is taken from `root/one`'s product formula with the prime 3 left out. Its line of proof: a pattern without 3 with largest prime P and G(d*) ≤ g is a rank j for P with 1 + (j − 1)(P − 1) ≤ g, of which there are J(P, g) = 1 + ⌊(g − 1)/(P − 1)⌋, and for each prime q with 5 ≤ q < P either its absence or one of J(q, g) ranks; so there are J(P, g)·∏(1 + J(q, g)) of them, those with G(d*) = g are the difference to g − 1, and N = g + P − 1; the number for N is the sum over the primes P ≥ 5 with g = N − P + 1 ≥ 1. (My list of the patterns gives the same number for every N ≤ 41: 11,840 patterns; `sbunix.out`. By their second reports referee sba's own list agrees for every N ≤ 45 and referee sbb's for every N ≤ 41.) This part is 0.000003. (Referee sba's remark: this matters for the number at 100. *Both referees' number at their second looks, each alone; formed again in `sbunix.out`; read by nobody:* with `root/one`'s own cnt(N), which counts the patterns with 3 as well, this part would be 0.000026060612…, 10.370 times as large, and ν(100) would be 0.032823966…, above 0.03281 and below 0.035. *Given:* `root/one`'s product formula as it stands (my program reproduces that text's printed row of cnt(N) for N = 3, …, 21). *It does not reach:* any statement; a pattern with 3 does not occur at a divisor prime to 3.) For N ≥ 63, by `root/one`'s bound the terms are at most 2√(2u+1)(u+1)x^u·((2u+1)/3)^(1/4), u = (N − 1)/2. The fourth part is T/(1 − q), with T = 2·√63·32·0.5783³¹·21^(1/4) = 64·0.5783³¹·(63²·21)^(1/4) (the term at u = 31 with 0.5783 in the place of x; below 4.6042·10⁻⁵) and q = 0.5783·(65/63)^(3/4)·(33/32) (the quotient of the terms at u = 32 and 31, the largest from u = 31 on, because the quotient of consecutive terms falls with u; below 0.610516): 0.000118212650…. (The text as revised gave this part only by the rounded numbers 0.61052 and 4.604·10⁻⁵, which do not fix it: with 0.61052 in the place of q the number at 100 would be 0.0328004201…, outside the interval of (iii). Both referees found this, each alone; the two forms of T are theirs and are one; the number 0.0328004201 is referee sbb's, formed again in `sbunix.out`.) ν(M₀) is the sum of these four parts. In `sbunix.py` the largest over (k, N) is taken of the squares of the three numbers, which are rational, both loops stop only by rational comparisons, and each root is an integer square root at forty decimal places, rounded up for the upper and down for the lower number. The range 34 ≤ m ≤ 2418 is `sbgrid-4000.out` (every even m; the first failure of τ(m) ≤ 0.035·c_m after 32 is at 2420; not needed since ν(100)). (iv) is (ii) and (iii). ∎

## 4. The numbers and the tests

All programs are mine, written here from the definitions and the statements above (`sblib.py`, `sbfive.py`: the bounds; `sbnum.py`: the table; `sbgrid.py`: τ for every even m to 4000; `sbunix.py`: ν in exact arithmetic (`sbuni.py`: its first version, in floating point); `sbf2x.py`: F2; `sbwithout.py`: what carries what; `sbcomb.py`: combs on Z_35; `sblast.py`: the checks after the second looks; `sblead.py`: the lead as it stands; `sbtest.py`: counts; `sbchk.py`: the two lemmas). Every run went through `bash ~/bin/cap2g.sh ~/welch/.venv/bin/python -B …`, one at a time. I did not open the folder `lead-test` and ran no program of another folder.

**(D) The table for even m from 26 to 100** (`sbnum-100.out`, part 2, the run `sbnum.py 100 two`; exact fractions inside, F2(m) in exact integers since the revision, six or seven decimals printed; every row is the same as with the first version of F2 in floating point, kept as `sbnum-100.float-f2.out`; the run without Lemma 4 (c) is kept as `sbnum-100-without4c.out`: there τ* is 0.0053056 at 26, 0.0034981 at 36, 0.0033285 at 38, 0.0032698 at 40, and S1 follows from 38 on only). "even number" is 2·⌊τ*(m)·2^(m−1)⌋.

| m | τ(m), unit 2^m | τ(m)/c_m | τ*(m), unit 2^m | τ*(m)/c_m, unit C(m, m/2) | even number 2·⌊τ*·2^(m−1)⌋ | τ* ≤ 0.0034766 | τ*/c_m ≤ 0.035 | count from below (26 to 40 given in the brief; 60 from the search report) | quotient |
|---|---|---|---|---|---|---|---|---|---|
| 26 | 0.0060991 | 0.039354 | 0.0047851 | 0.030876 | 321124 | no | yes | 118578 | 2.708 |
| 28 | 0.0054887 | 0.036727 | 0.0040774 | 0.027283 | 1094516 | no | yes | 449768 | 2.434 |
| 30 | 0.0051835 | 0.035881 | 0.0037187 | 0.025741 | 3992880 | no | yes | 1706448 | 2.340 |
| 32 | 0.0051835 | 0.037038 | 0.0036213 | 0.025876 | 15553364 | no | yes | 6502232 | 2.392 |
| 34 | 0.0045426 | 0.033443 | 0.0034090 | 0.025097 | 58566578 | yes | yes | - | - |
| 36 | 0.0044053 | 0.033358 | 0.0032190 | 0.024375 | 221205612 | yes | yes | 95428130 | 2.318 |
| 38 | 0.0042871 | 0.033340 | 0.0030537 | 0.023749 | 839404350 | yes | yes | - | - |
| 40 | 0.0042623 | 0.033997 | 0.0029868 | 0.023824 | 3283992296 | yes | yes | 1415753058 | 2.320 |
| 42 | 0.0041631 | 0.034016 | 0.0028495 | 0.023283 | 12532163334 | yes | yes | - | - |
| 44 | 0.0040809 | 0.034120 | 0.0027327 | 0.022848 | 48074166158 | yes | yes | - | - |
| 46 | 0.0040211 | 0.034367 | 0.0026610 | 0.022743 | 187250938934 | yes | yes | - | - |
| 48 | 0.0038428 | 0.033542 | 0.0025401 | 0.022171 | 714965019692 | yes | yes | - | - |
| 50 | 0.0035532 | 0.031647 | 0.0024355 | 0.021692 | 2742156797108 | yes | yes | - | - |
| 52 | 0.0035510 | 0.032248 | 0.0024244 | 0.022017 | 10918695656192 | yes | yes | - | - |
| 54 | 0.0035069 | 0.032448 | 0.0023722 | 0.021950 | 42734655163808 | yes | yes | - | - |
| 56 | 0.0034691 | 0.032682 | 0.0023271 | 0.021924 | 167686471436068 | yes | yes | - | - |
| 58 | 0.0033913 | 0.032510 | 0.0023153 | 0.022195 | 667341947623888 | yes | yes | - | - |
| 60 | 0.0033609 | 0.032764 | 0.0022838 | 0.022264 | 2633077871333444 | yes | yes | 1130414067831466 | 2.329 |
| 62 | 0.0032776 | 0.032476 | 0.0021475 | 0.021278 | 9903411896638846 | yes | yes | - | - |
| 64 | 0.0032249 | 0.032461 | 0.0021282 | 0.021422 | 39258046168554814 | yes | yes | - | - |
| 66 | 0.0031606 | 0.032303 | 0.0020843 | 0.021303 | 153793119997075518 | yes | yes | - | - |
| 68 | 0.0030798 | 0.031947 | 0.0019985 | 0.020730 | 589841685606188542 | yes | yes | - | - |
| 70 | 0.0030770 | 0.032381 | 0.0019957 | 0.021001 | 2356079578467342328 | yes | yes | - | - |
| 72 | 0.0029617 | 0.031606 | 0.0019700 | 0.021023 | 9303073370173235168 | yes | yes | - | - |
| 74 | 0.0029061 | 0.031437 | 0.0019480 | 0.021073 | 36796286889915940740 | yes | yes | - | - |
| 76 | 0.0028609 | 0.031361 | 0.0019263 | 0.021116 | 145547338725360008720 | yes | yes | - | - |
| 78 | 0.0028594 | 0.031753 | 0.0019209 | 0.021330 | 580547204816879745092 | yes | yes | - | - |
| 80 | 0.0028435 | 0.031975 | 0.0019049 | 0.021421 | 2302891070670132732176 | yes | yes | - | - |
| 82 | 0.0028298 | 0.032214 | 0.0018874 | 0.021486 | 9127076202674964628548 | yes | yes | - | - |
| 84 | 0.0028283 | 0.032585 | 0.0018824 | 0.021687 | 36411357060337336455442 | yes | yes | - | - |
| 86 | 0.0026887 | 0.031342 | 0.0018653 | 0.021743 | 144321916032759782458440 | yes | yes | - | - |
| 88 | 0.0026767 | 0.031560 | 0.0018500 | 0.021813 | 572561715262097981509926 | yes | yes | - | - |
| 90 | 0.0026353 | 0.031421 | 0.0018087 | 0.021565 | 2239033726001484520506524 | yes | yes | - | - |
| 92 | 0.0026238 | 0.031627 | 0.0017174 | 0.020702 | 8504313130096986387714678 | yes | yes | - | - |
| 94 | 0.0026125 | 0.031830 | 0.0017033 | 0.020752 | 33736343967444098189904346 | yes | yes | - | - |
| 96 | 0.0026122 | 0.032161 | 0.0017001 | 0.020932 | 134697487388385222134409070 | yes | yes | - | - |
| 98 | 0.0025993 | 0.032332 | 0.0016845 | 0.020953 | 533839099703848469579210174 | yes | yes | - | - |
| 100 | 0.0024873 | 0.031252 | 0.0016748 | 0.021044 | 2123109970610868924380772090 | yes | yes | - | - |

The terms at m = 40 in units of 10⁻⁶·2^m, with the (k, N) of the maximum (`sbnum-100.out`, part 1):

```
m = 40
   5                2441.406  at (k, N) = (2, 7)
   7                 183.105  at (k, N) = (2, 10)
   5^2               366.211  at (k, N) = (5, 10)
   5*7               881.195  at (k, N) = (1, 7)
   5^3                22.888  at (k, N) = (9, 13)
   5^2*7              91.553  at (k, N) = (5, 11)
   5*11               76.294  at (k, N) = (1, 11)
   11                  1.431  at (k, N) = (1, 11)
   7^2                 5.722  at (k, N) = (7, 13)
   5*7^2              30.518  at (k, N) = (7, 20)
   5*13               30.518  at (k, N) = (1, 20)
   7*11               22.888  at (k, N) = (1, 11)
   5^4                 1.907  at (k, N) = (13, 20)
   5^3*7               7.629  at (k, N) = (9, 20)
   13                  0.089  at (k, N) = (1, 13)
   5*7*11              3.815  at (k, N) = (1, 20)
   5^2*11              7.629  at (k, N) = (5, 20)
   5^2*7^2            30.518  at (k, N) = (7, 20)
   rest               56.938
   pattern 5, one cell, exact F5 = 1281948240 at (24, 4, 4, 4, 4) : 1165.925 ; pattern 5 in tau*: 1165.925 at (1, 'F5')
   GHAT(40) = 1.331004e-03 at (8, 8, 8, 8, 8)
```

The uniform bound in exact arithmetic (`sbunix.out`; for each threshold the first six listed patterns are printed; every lower value is cut at the digits shown and every upper value is rounded up at them: in the text as revised the upper values were cut off as well, which made several "below" lines untrue in their last digit, referee sbb's finding; the three lines after ν(100) are the two numbers of the second looks):

```
1,961 patterns without 3 with N <= 33; their number for each N <= 33 is that of the product formula without 3
a list of the 11840 patterns without 3 with N <= 41: the same numbers as the formula for every N <= 41
(every lower value is cut at the digits shown, every upper value is rounded up at them)
unlisted patterns with N <= 33 (1943): between 0.000278169464 and 0.000278169465
patterns with 35 <= N <= 61:          between 0.000002513192 and 0.000002513193   (768966 patterns without 3)
patterns with N >= 63:                between 0.000118212650 and 0.000118212651   (T/(1 - q) with T below 0.000046041984447, q below 0.61051560)
M0 = 100: listed patterns between 0.032401523481 and 0.032401523482
      ((5, 1),)              below 0.020669933 at (k, N, bound) = (2, 7, 'I')
      ((7, 1),)              below 0.001619446 at (k, N, bound) = (2, 11, 'I')
      ((5, 2),)              below 0.003238892 at (k, N, bound) = (5, 11, 'I')
      ((5, 1), (7, 1))       below 0.005388779 at (k, N, bound) = (1, 7, 'II')
      ((5, 3),)              below 0.000244141 at (k, N, bound) = (9, 16, 'I')
      ((5, 2), (7, 1))       below 0.000365469 at (k, N, bound) = (5, 11, 'II')
   nu(100): 0.032800418789526 < nu < 0.032800418789527   (U - L < 1e-30)
      nu(100) < 0.032801: True
      nu(100) < 0.032088: False
      nu(100) < 0.031934: False
      nu(100) < 0.03281: True
      nu(100) < 0.035: True
   with the prime 3 kept in the count (root/one's own cnt(N)) the part 35 <= N <= 61 is between 0.000026060612 and 0.000026060613, 10.370 times the part without 3;
      nu(100) would then be between 0.032823966 and 0.032823967; below 0.03281: False; below 0.035: True
   with the rounded quotient 0.61052 in the place of q the fourth part would be below 0.000118213990 and nu(100) below 0.032800420128 (outside the interval above)
M0 = 400: listed patterns between 0.031688290806 and 0.031688290807
      ((5, 1),)              below 0.020669933 at (k, N, bound) = (2, 7, 'I')
      ((7, 1),)              below 0.001619446 at (k, N, bound) = (2, 11, 'I')
      ((5, 2),)              below 0.003238892 at (k, N, bound) = (5, 11, 'I')
      ((5, 1), (7, 1))       below 0.004862528 at (k, N, bound) = (1, 7, 'II')
      ((5, 3),)              below 0.000244141 at (k, N, bound) = (9, 16, 'I')
      ((5, 2), (7, 1))       below 0.000308718 at (k, N, bound) = (5, 11, 'II')
   nu(400): 0.032087186114398 < nu < 0.032087186114399   (U - L < 1e-30)
      nu(400) < 0.032801: True
      nu(400) < 0.032088: True
      nu(400) < 0.031934: False
      nu(400) < 0.03281: True
      nu(400) < 0.035: True
M0 = 2000: listed patterns between 0.031534524189 and 0.031534524190
      ((5, 1),)              below 0.020669933 at (k, N, bound) = (2, 7, 'I')
      ((7, 1),)              below 0.001619446 at (k, N, bound) = (2, 11, 'I')
      ((5, 2),)              below 0.003238892 at (k, N, bound) = (5, 11, 'I')
      ((5, 1), (7, 1))       below 0.004745317 at (k, N, bound) = (1, 7, 'II')
      ((5, 3),)              below 0.000244141 at (k, N, bound) = (9, 16, 'I')
      ((5, 2), (7, 1))       below 0.000297462 at (k, N, bound) = (5, 11, 'II')
   nu(2000): 0.031933419497962 < nu < 0.031933419497963   (U - L < 1e-30)
      nu(2000) < 0.032801: True
      nu(2000) < 0.032088: True
      nu(2000) < 0.031934: True
      nu(2000) < 0.03281: True
      nu(2000) < 0.035: True
```

The first version, in floating point (`sbuni-2000.out`). In its lines "I" is the weight of Lemma 2 times √N, "II" the form of Lemma 3 (d); "I'", the form of Lemma 3 (c), is the least for no listed pattern (referee sbb's observation; so in this output and in those for 100 and 400):

```
patterns without 3 with N <= 33: 1961 (P2's text: 1,961)
sum of the base weights over them: 0.0146121 (P2's text: 0.0146121)
the count by N agrees with the product formula for every N <= 33
listed patterns, uniform bound for every even m >= 2000 (unit C(m, m/2)), with (k, N, which bound):
   ((5, 1),)                    0.020670  (2, 7, 'I')
   ((7, 1),)                    0.001619  (2, 11, 'I')
   ((5, 2),)                    0.003239  (5, 11, 'I')
   ((5, 1), (7, 1))             0.004745  (1, 7, 'II')
   ((5, 3),)                    0.000244  (9, 16, 'I')
   ((5, 2), (7, 1))             0.000297  (5, 11, 'II')
   ((5, 1), (11, 1))            0.000289  (1, 11, 'II')
   ((11, 1),)                   0.000013  (1, 11, 'I')
   ((7, 2),)                    0.000063  (7, 17, 'I')
   ((5, 1), (7, 2))             0.000074  (7, 13, 'II')
   ((5, 1), (13, 1))            0.000072  (1, 13, 'II')
   ((7, 1), (11, 1))            0.000070  (1, 11, 'II')
   ((5, 4),)                    0.000017  (13, 21, 'II')
   ((5, 3), (7, 1))             0.000019  (9, 15, 'II')
   ((13, 1),)                   0.000001  (1, 13, 'I')
   ((5, 1), (7, 1), (11, 1))    0.000010  (1, 11, 'II')
   ((5, 2), (11, 1))            0.000018  (5, 15, 'II')
   ((5, 2), (7, 2))             0.000074  (7, 13, 'II')
sum over the listed patterns:              0.031535
unlisted patterns with N <= 33 (1943):      0.000278   largest: [(7.6e-05, ((5, 3), (7, 2))), (7.07e-05, ((7, 1), (13, 1))), (1.93e-05, ((5, 2), (13, 1))), (1.92e-05, ((5, 1), (17, 1)))]
patterns with 35 <= N <= 61:               0.000003   (their plain weights 2^-(N-2) add up to 2.238e-07; kconst/one: 2.4e-6 with the prime 3)
patterns with N >= 63:                     0.000118   (first term 4.604e-05, quotient 0.61052)
nu(2000) = 0.031933 (with more digits: 0.031933420)
nu <= 0.035: True
```

The lead as it stands (`sblead.out`):

```
m =  26: lead as it stands 0.0060991 * 2^m = 0.039354 * C(m, m/2); pattern 5: 0.0029297, pattern {5,7}: 0.0019531, pattern 25: 0.0004883
m =  40: lead as it stands 0.0060380 * 2^m = 0.048161 * C(m, m/2); pattern 5: 0.0029297, pattern {5,7}: 0.0019531, pattern 25: 0.0004883
m =  60: lead as it stands 0.0053969 * 2^m = 0.052612 * C(m, m/2); pattern 5: 0.0024414, pattern {5,7}: 0.0019531, pattern 25: 0.0003662
m = 100: lead as it stands 0.0043609 * 2^m = 0.054793 * C(m, m/2); pattern 5: 0.0019226, pattern {5,7}: 0.0014648, pattern 25: 0.0003662
m = 200: lead as it stands 0.0033826 * 2^m = 0.060030 * C(m, m/2); pattern 5: 0.0013765, pattern {5,7}: 0.0012207, pattern 25: 0.0002670
```

**(B) Tests by counts over every signing: `sbtest.py`.** For a multiset B on Z_n it lists every signing (2^m of them) and every divisor d of L, decides "bad at d" by |S_ε(ζ_d)| < 10⁻⁸ in floating point (asserted: the same sets with 10⁻⁵), and computes |N′(B)|, for every d > 1 the count A_d(B) (bad at d and at no d/p) and the count of the signings bad at d and at no proper divisor, and, from the definitions of `quarter/two` and `root/one`, whether d is fully live, its pattern, k, N_d, h_d. It asserts: a divisor that is not fully live has A_d = 0; no two fully live divisors of one multiset have the same pattern ((T6)); k ≥ G(d*), k − 1 + P ≤ N_d, h_d ≥ ⌈m/N_d⌉; A_d ≤ 2^m times each of the three bounds (with h_d itself, and these are at most the bounds with ⌈m/N_d⌉); for the pattern 5: A_d ≤ F5(m) if k = 1, Lemma 4 (b) if k ≥ 2 and Lemma 4 (c) if k = 2; |N′(B)| ≤ the sum of the counts at the fully live divisors ≤ 2^m times the sum of the least bounds. Families: lists of even sizes modulo 5 on Z_5, 25, 35, 55, 175, 385, 15, clean and with random lifts; lists modulo 7 on Z_7, 35, 49, 77 (7 is a prime of [m/2, m] at m = 14); a heavy class (one element, or spread over lifts) beside singles or pairs for 5 and for 7, 11 or 13; shapes with several cells of 5 on Z_25, 125, 175, 75 (among them P2's example with a heavy class, and five cells with a full zero cell: the pattern 25); unions of cosets of prime order with a heavy class or none and random others; random doubled and random multisets; eleven pairs modulo 11 at m = 22 on Z_11 and lifted to Z_55 (a prime of [m/2, m] with a signing).

Run with seed 8 (`sbtest-8.out`):

```
seed 8, reps 30, sizes 10..18
multisets: 4292, with N' not empty: 2124
multisets in which a signing is counted at two minimal divisors: 0
largest |N'| / (sum over the fully live d of the least bound): 1.0000
by family (multisets, with N' not empty):
   a heavy class beside singles or pairs for 5 and for 7, 11 or 13           511    329
   cosets of prime order, heavy class or none, random others                1050    105
   eleven pairs modulo 11, m = 22                                              2      2
   lists modulo 5                                                           1050   1050
   lists modulo 7 (a prime of [m/2, m] when m = 14)                          360     98
   random doubled multisets                                                  450    107
   random multisets                                                          450     14
   two live levels of 5 or several cells at the first                        419    419
by size m (multisets, with N', largest |N'|, largest |N'|/sum of bounds):
    10    718    315        2 1.0000
    12    749    346        8 1.0000
    14    865    416       32 1.0000
    16    955    499      128 1.0000
    18   1003    546      512 1.0000
    22      2      2     7170 0.9235
by pattern (fully live d met, with a signing new at d, largest count/(c_h 2^m weight), largest count/(least of the three bounds)):
   5              3075   1705   1.0000   1.0000
   7               989    155   1.0000   1.0000
   5*7             435    104   1.0000   1.0000
   5^2             169    142   1.0000   1.0000
   11              102      2   0.2500   0.2500
   5*11             60     35   0.8333   0.8333
   13               40      0   0.0000   0.0000
   5*13             13     12   0.7500   0.7500
   5^2*7             2      0   0.0000   0.0000
   7^2               1      0   0.0000   0.0000
pattern 5: {'k1 cases': 2601, 'k1 with signing': 1437, 'k1 largest ratio to F5': 1.0, 'k>=2 cases': 474, 'k>=2 with signing': 268, 'k>=2 largest ratio to Lemma 4 (b)': 1.0, 'k=2 cases': 238, 'k=2 largest ratio to Lemma 4 (c)': 1.0}
which of the three bounds is the least, at the pairs with a signing (ties to the first): {'weight (Lemma 2)': 2137, 'classes (Lemma 3 (c))': 18, 'merged (Lemma 3 (d))': 0}
{'largest count/(Lemma 3 (c))': 1.0, 'largest count/(Lemma 3 (d))': 1.0}
```

Run with seed 7 (`sbtest-7.out`) in short: multisets: 1433, with N' not empty: 733 multisets in which a signing is counted at two minimal divisors: 0 largest |N'| / (sum over the fully live d of the least bound): 1.0000. It has 1,646 pairs of a multiset and a fully live divisor and no failure. A first trial with an earlier list of families (`sbtest-trial.out`, 171 multisets of 10 to 14 elements) had no failure either.

*What the tests exercised:* Lemma 1 (i) (no signing of N′ outside the fully live divisors) and the inequality of Lemma 1 (iii) with every bound, at the patterns 5 (one cell and several), 7, 25, {5, 7}, {5, 11}, {5, 13}, 11; the weights of Lemmas E°, C are attained there (ratio 1.0000 at 5, 7, 25, {5, 7}), so a weight too small by any factor would have failed at these patterns; Lemma 4 (b) is attained at m = 10 (four singles beside one element and a full cell of singles), Lemma 4 (c) at every size of the runs. *What they did not:* any signing at 125, 49, {25, 7}, {5, 49} or a pattern with three primes (none met); Lemma 3 (d) as the least of the three bounds: with the true h_d it never was strictly the least at a pair with a signing (the weight of Lemma 2 was the least, ties included, at 2,137 of the 2,155 pairs with a signing in the run with seed 8, Lemma 3 (c) at 18), though it is attained (largest count over bound 1.0) and never exceeded; in the table it matters through ⌈m/N⌉ in the place of h_d, which no count tests; sizes above 18 except the four multisets of 22; the numbers τ, τ*, ν themselves, which are maxima over (k, N) and are far above the counts (three times the best known count at 26); the given lemmas beyond the decorations met; the floating point decision was not repeated in exact arithmetic by me; referee sbb's counts decide in integers (by its first report).

**A test of Lemma 4 (b) at the sizes where it is used: `sbtwo.py`** (`sbtwo.out`; floating point). For two cells the share of the signings that are bad at d = 5^i and not at d/5 is A₁·A₂ − B₁·B₂, with A = Σ_u ∏_y P_(n_y)(u) for a full cell (A = B for a cell that is not full) and B = ∏_y P_(n_y)(0) (`kconst/one` §5: all cells flat, not all values 0). The program takes the largest value over ALL lists of class sizes of two cells (at most five classes each, one cell full) for every even m from 10 to 56 and asserts that it is at most the bound of Lemma 4 (b) for k = 2 (the smaller of it and the three general bounds). No failure; the largest is always at five singles beside (m − 9, 1, 1, 1, 1), which is c_(m−9)/128. Some of its lines:

```
m =  10: exact largest share with two cells 0.0039062 at ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)); the bound used 0.0039062 (Lemma 4 (b): 0.0039062); quotient 1.0000
m =  26: exact largest share with two cells 0.0014490 at ((1, 1, 1, 1, 1), (17, 1, 1, 1, 1)); the bound used 0.0021362 (Lemma 4 (b): 0.0021362); quotient 0.6783
m =  38: exact largest share with two cells 0.0011286 at ((1, 1, 1, 1, 1), (29, 1, 1, 1, 1)); the bound used 0.0014828 (Lemma 4 (b): 0.0014828); quotient 0.7611
m =  40: exact largest share with two cells 0.0010934 at ((1, 1, 1, 1, 1), (31, 1, 1, 1, 1)); the bound used 0.0014490 (Lemma 4 (b): 0.0014490); quotient 0.7546
m =  48: exact largest share with two cells 0.0009795 at ((1, 1, 1, 1, 1), (39, 1, 1, 1, 1)); the bound used 0.0012108 (Lemma 4 (b): 0.0012108); quotient 0.8089
m =  56: exact largest share with two cells 0.0008951 at ((1, 1, 1, 1, 1), (47, 1, 1, 1, 1)); the bound used 0.0011170 (Lemma 4 (b): 0.0011170); quotient 0.8013
```

So for two cells the bound is 1.23 to 1.33 times the largest share at 38 to 56 elements, and equal to it at 10. (This is the count A_d, in which a signing of sum 0 is still counted: half of these signings have sum 0.) For k ≥ 3 I made no such check; both referees did, by their reports (sba: k up to 8, m up to 60; sbb: k = 2 to 6, m up to 100): never exceeded. This largest share is the F2(m) of Lemma 4 (c), which τ* takes for k = 2 (computed again inside `sbfive.py`); the counts of signings attain it (in both runs of `sbtest.py` the largest count over 2^m·F2(m) is 1.0). Since the revision F2(m) is formed in exact integers (`sbfive.py`, from the nondominated pairs (A, B) of each cell size; `sbf2x.out`):

```
m =  10: 2^m F2(m) = 4 at ((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  12: 2^m F2(m) = 12 at ((1, 1, 1, 1, 1), (3, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  14: 2^m F2(m) = 40 at ((1, 1, 1, 1, 1), (5, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  20: 2^m F2(m) = 1848 at ((1, 1, 1, 1, 1), (11, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  30: 2^m F2(m) = 1410864 at ((1, 1, 1, 1, 1), (21, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  40: 2^m F2(m) = 1202160780 at ((1, 1, 1, 1, 1), (31, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  50: 2^m F2(m) = 1076515748880 at ((1, 1, 1, 1, 1), (41, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  60: 2^m F2(m) = 991837065896208 at ((1, 1, 1, 1, 1), (51, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  70: 2^m F2(m) = 930856706510522176 at ((1, 1, 1, 1, 1), (61, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  80: 2^m F2(m) = 885025080553673558408 at ((1, 1, 1, 1, 1), (71, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m =  90: 2^m F2(m) = 849569161697583443257680 at ((1, 1, 1, 1, 1), (81, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
m = 100: 2^m F2(m) = 821590898884118298664354080 at ((1, 1, 1, 1, 1), (91, 1, 1, 1, 1)); equal to 2^m c_(m-9)/128: True
even m from 10 to 100: 46 sizes, F2(m) = c_(m-9)/128 at 46 of them
```

**What carries what: `sbwithout.py`** (`sbwithout.out`; added at the first revision; by their second reports both referees formed its five lines again by programs of their own). τ* for m = 26, …, 60 and τ for m up to 120 with one bound left out at a time; referee sbb's numbers come out the same:

```
as in the text         tau* > 0.0034766 at m = [26, 28, 30, 32] (of 26..60); least m with tau(m) <= 0.0034766: 56; tau*(34) = 0.0034090, tau*(40) = 0.0029868, tau(56) = 0.0034691
without Lemma 3 (d)    tau* > 0.0034766 at m = [26, 28, 30, 32, 34, 36, 38, 40, 42, 44] (of 26..60); least m with tau(m) <= 0.0034766: 106; tau*(34) = 0.0038058, tau*(40) = 0.0035857, tau(56) = 0.0045286
without Lemma 3 (c)    tau* > 0.0034766 at m = [26, 28, 30, 32] (of 26..60); least m with tau(m) <= 0.0034766: 56; tau*(34) = 0.0034090, tau*(40) = 0.0029868, tau(56) = 0.0034691
   without Lemma 3 (c): tau*(m) for m = 34..60 and tau(56) the same as in the text: True
without Lemma E7       tau* > 0.0034766 at m = [26, 28, 30, 32, 34] (of 26..60); least m with tau(m) <= 0.0034766: 60; tau*(34) = 0.0035311, tau*(40) = 0.0031088, tau(56) = 0.0035836
without Lemma 4 (c)    tau* > 0.0034766 at m = [26, 28, 30, 32, 34, 36] (of 26..60); least m with tau(m) <= 0.0034766: 56; tau*(34) = 0.0037377, tau*(40) = 0.0032698, tau(56) = 0.0034691
```

**Lemma 3 (d) beyond eighteen elements: `sbcomb.py`** (`sbcomb.out`; added at the first revision; at its second look referee sbb formed the second family again by a program of its own and referee sba derived the rule by hand; by their reports neither read the program beyond its draw and print parts). Combs on Z_35 = Z_5 × Z_7: j full rows (cosets of order 5) across one column (the coset of order 7), one cell, pattern {5, 7}. By `kconst/one`'s (1.3), used twice, a signing is bad at 35 exactly if the sums of each row at its four places off the column are equal (α_y), its corner has α_y + β, and every other sum of the column is β (an empty corner asks α_y + β = 0); it is then bad at 5 exactly if β = 0 and bad at 7 exactly if every α_y = 0. So A_35(B) = Σ over β ≠ 0 of ∏ over the column of C(n; β) times (∏_y R_y(β) − ∏_y R⁰_y(β)), with R_y(β) = Σ_α C(corner; α + β)·∏ C(n; α) over the four places and R⁰_y its term α = 0 (C(n; u) the number of signings of n signs with sum u). j = 1 is referee sbb's family of crosses; j = 2 is a second family. The program asserts that the formula equals the count of signings on 60 combs of 10 to 18 elements (all with a signing), forms referee sbb's cross for m = 10, …, 60 (Remark (f)), and for m = 26, …, 44 draws up to 2,000 combs a size and a family (sizes 1 to 4 with the parities that a signing needs, the rest at one or two heavy places), asserting each of the three bounds with the true h_d, the least of them with ⌈m/N⌉, and T(m; {5, 7}):

```
the formula equals the count of signings (bad at 35, not at 5, not at 7) in 60 combs of 10 to 18 elements (60 with a signing)
the cross with an empty corner, four singles and the column (m - 9, 1, 1, 1, 1, 1) has the share c_(m-9)/256 for every even m from 10 to 60
  m  j  combs  with a signing  largest share   /Lemma 2 (true h)  /Lemma 3 (c)  /Lemma 3 (d)  /the least with ceil(m/N)  /T(m; {5,7})
  26  1   1260   1260          7.245e-04       1.0000           0.4722        0.3709        0.4946                  0.3709
  28  1   1426   1426          6.883e-04       1.0000           0.4750        0.4699        0.4699                  0.4699
  30  1   1598   1598          6.570e-04       1.0000           0.4773        0.5382        0.5382                  0.5382
  32  1   1693   1693          6.296e-04       1.0000           0.4792        0.5158        0.5158                  0.5158
  34  1   1689   1689          6.054e-04       1.0000           0.4808        0.5668        0.5668                  0.5668
  36  1   1739   1739          5.838e-04       1.0000           0.4821        0.6073        0.6073                  0.6073
  38  1   1735   1735          5.643e-04       1.0000           0.4833        0.6404        0.6404                  0.6404
  40  1   1729   1729          5.467e-04       1.0000           0.4844        0.6204        0.6204                  0.6204
  42  1   1742   1742          5.306e-04       1.0000           0.4853        0.6485        0.6485                  0.6485
  44  1   1723   1723          5.159e-04       1.0000           0.4861        0.6725        0.6725                  0.6725
  26  2   1596   1596          6.634e-05       0.0690           0.2062        0.1128        0.1128                  0.0340
  28  2   1859   1859          6.098e-05       0.0692           0.2435        0.1198        0.1198                  0.0416
  30  2   1934   1934          5.673e-05       0.0693           0.2076        0.0937        0.0937                  0.0465
  32  2   1946   1946          5.327e-05       0.0694           0.2490        0.1043        0.1391                  0.0436
  34  2   1973   1973          5.038e-05       0.0695           0.2083        0.1091        0.1091                  0.0472
  36  2   1965   1965          4.791e-05       0.0696           0.2523        0.1498        0.1498                  0.0498
  38  2   1982   1982          4.577e-05       0.0697           0.2536        0.1634        0.1634                  0.0519
  40  2   1980   1980          4.389e-05       0.0697           0.2546        0.1566        0.1566                  0.0498
  42  2   1987   1987          4.223e-05       0.0698           0.2091        0.1370        0.1370                  0.0516
  44  2   1986   1986          4.074e-05       0.0698           0.2093        0.1438        0.1438                  0.0531
```

So on the crosses the count reaches Lemma 2 with the true h_d (the cross of Remark (f)) and at most 0.6725 of Lemma 3 (d) (0.5668 at 34, the number of referee sbb's report); on the combs with two rows, in my draws, it is at most 0.1634 of Lemma 3 (d). No bound is exceeded. *(Referee sbb's at its second look; formed again by my `sblast.py`, parts 5 and 6; read by nobody.)* A listing of the same family by referee sbb reaches 0.1760 at 44 elements (a row of singles with a corner of 26, a row of pairs with a corner of 1, a column of singles; my formula gives the same 0.1760). And the family cannot come near the bound: the occupied classes of a comb with two rows have rank 12 (13, 14 or 15 classes with one, two or three relations, as none, one or both of the corners are occupied; exact ranks by my program), where Lemma 3 (d) counts E = 9, 10, 11; so such a comb pays at least one factor ½ more than Lemma 3 (d) counts. (The reason is referee sbb's; its report has three relations and the ranks 10, 11, 12, which is right for two occupied corners only.) *Given:* the comb formula; `kconst/one`'s (1.3). *It does not reach:* a family that comes near Lemma 3 (d) at these sizes. *What this does not do:* by that listing the second family would not see a Lemma 3 (d) that were too small by a factor below about 5.7; nothing with two cells or with other primes; my draws are random, no maximum over all combs.

**The checks after the second looks: `sblast.py`** (`sblast.out`; read by nobody). Each of the referees' own findings of the second looks, formed again: (1) from how many cells the term of the pattern 5 in τ* comes; (2) referee sba's estimate for the second lead of Remark (g); (3) the split of the loss without Lemma 3 (d); (4) the bound of Lemma 3 (d) at small sizes; (5) the ranks of the combs with two rows; (6) all crosses of 10 to 24 elements and referee sbb's comb of 44 elements; (7) the two examples on Z_25 for part 0, item 1 (in floating point):

```
1. the term of the pattern 5 in tau* comes from k cells at the sizes: {1: [24, 26, 28, 32, 34, 36, 38, 40, 42, 44, 46, 48, 62, 64, 66], 3: [30, 50, 52, 54, 56, 58, 60, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90, 92, 94, 96, 98, 100]}
2. m = 26: tau* = 0.0047851; with the two terms replaced: 0.0031694
2. m = 28: tau* = 0.0040774; with the two terms replaced: 0.0027346
2. m = 30: tau* = 0.0037187; with the two terms replaced: 0.0026201
2. m = 32: tau* = 0.0036213; with the two terms replaced: 0.0025227
2. m = 34: tau* = 0.0034090; with the two terms replaced: 0.0024630
2. m = 40: tau* = 0.0029868; with the two terms replaced: 0.0022277
3. m = 34: tau* without Lemma 3 (d) is larger by 0.000396729; of this the pattern {5,7} has 0.000396729
3. m = 40: tau* without Lemma 3 (d) is larger by 0.000598907; of this the pattern {5,7} has 0.000583649
4. Lemma 3 (d) at the pattern 5, one cell (N = 5), m = 10..18: ['1/16', '3/64', '5/128', '35/1024', '63/2048']
   Lemma 3 (d) at the pattern {5,7}, one cell, N <= 13, m = 10..30: ['1/512', '1/512', '1/512', '1/512', '1/512', '1/512', '1/512', '1/512', '1/512', '3/2048', '5/4096']
5. comb with two rows, 0 occupied corners: N = 13 classes, rank 12, E of Lemma 3 (d) = 9
5. comb with two rows, 1 occupied corners: N = 14 classes, rank 12, E of Lemma 3 (d) = 10
5. comb with two rows, 2 occupied corners: N = 15 classes, rank 12, E of Lemma 3 (d) = 11
6. m = 10: 1 crosses; the largest share is c_(m-9)/256: True; attained at (corner, row, column) = [(0, (1, 1, 1, 1), (1, 1, 1, 1, 1, 1))]
6. m = 12: 8 crosses; the largest share is c_(m-9)/256: True; attained at (corner, row, column) = [(0, (1, 1, 1, 1), (3, 1, 1, 1, 1, 1)), (0, (3, 1, 1, 1), (1, 1, 1, 1, 1, 1)), (2, (1, 1, 1, 1), (1, 1, 1, 1, 1, 1))]
6. m = 14: 38 crosses; the largest share is c_(m-9)/256: True; attained at (corner, row, column) = [(0, (1, 1, 1, 1), (5, 1, 1, 1, 1, 1)), (0, (5, 1, 1, 1), (1, 1, 1, 1, 1, 1)), (4, (1, 1, 1, 1), (1, 1, 1, 1, 1, 1))]
6. m = 16: 135 crosses; the largest share is c_(m-9)/256: True; attained at (corner, row, column) = [(0, (1, 1, 1, 1), (7, 1, 1, 1, 1, 1)), (0, (7, 1, 1, 1), (1, 1, 1, 1, 1, 1)), (6, (1, 1, 1, 1), (1, 1, 1, 1, 1, 1))]
6. m = 18: 400 crosses; the largest share is c_(m-9)/256: True; attained at (corner, row, column) = [(0, (1, 1, 1, 1), (9, 1, 1, 1, 1, 1)), (0, (9, 1, 1, 1), (1, 1, 1, 1, 1, 1)), (8, (1, 1, 1, 1), (1, 1, 1, 1, 1, 1))]
6. m = 20: 1043 crosses; the largest share is c_(m-9)/256: True; attained at (corner, row, column) = [(0, (1, 1, 1, 1), (11, 1, 1, 1, 1, 1)), (0, (11, 1, 1, 1), (1, 1, 1, 1, 1, 1)), (10, (1, 1, 1, 1), (1, 1, 1, 1, 1, 1))]
6. m = 22: 2465 crosses; the largest share is c_(m-9)/256: True; attained at (corner, row, column) = [(0, (1, 1, 1, 1), (13, 1, 1, 1, 1, 1)), (0, (13, 1, 1, 1), (1, 1, 1, 1, 1, 1)), (12, (1, 1, 1, 1), (1, 1, 1, 1, 1, 1))]
6. m = 24: 5390 crosses; the largest share is c_(m-9)/256: True; attained at (corner, row, column) = [(0, (1, 1, 1, 1), (15, 1, 1, 1, 1, 1)), (0, (15, 1, 1, 1), (1, 1, 1, 1, 1, 1)), (14, (1, 1, 1, 1), (1, 1, 1, 1, 1, 1))]
   referee sbb's comb of 44 elements (a row of singles with a corner of 26, a row of pairs with a corner of 1, a column of singles): share/(Lemma 3 (d)) = 0.1760
7. every residue modulo 25 twice, all signs +: |S(zeta_25)| = 6.7e-15, |S(zeta_5)| = 8.4e-15, sum of the signs 50
   two cells of five singles on Z_25: 4 signings bad at 25 and not at 5, 2 of them with sum 0
```

**`sbchk.py`** (`sbchk.out`):

```
(M) merge lemma: 11627 tuples of 1 to 5 sizes up to 14, all pairs up to 79, monotony in E for A < 200: no failure
c_h^2 (h + 1/2) < c_m^2 (m + 1) for even m < 400 and 1 <= h <= m: no failure
(D) g = 5: 31 sets, rank >= #O phi(g)/g in all, equality in 1
(D) g = 7: 127 sets, rank >= #O phi(g)/g in all, equality in 1
(D) g = 11: 2047 sets, rank >= #O phi(g)/g in all, equality in 1
(D) g = 35: 1500 sets, rank >= #O phi(g)/g in all, equality in 64
(D) g = 55: 1500 sets, rank >= #O phi(g)/g in all, equality in 14
(D) g = 77: 1500 sets, rank >= #O phi(g)/g in all, equality in 5
(D) g = 385: 250 sets, rank >= #O phi(g)/g in all, equality in 0
```

**Against the exact and the searched numbers** (asserted in `sbnum.py`; NP(10), …, NP(24) = 2, 8, 34, 136, 544, 2178, 8206, 30928 copied from the table of J's test 4, the searcher's counts from the brief; I did not open T24): the even number is never below them; the quotients are in the last column of the table. `sbmore.py` holds it against every row of the searcher's table (`report-search.md`, families A and B) and forms τ* at 34, 36, 38, 40 without Lemma E7 (the pattern 7 at Lemma E°'s weight), so that it is seen what rests on P2's text (`sbmore.out`):

```
(1) rows of the searcher's table with a size of my table: 26; my even number is never below; smallest quotient 2.240 at m = 48
(2) m = 34: T(m; 7) with E7 0.0001831, without 0.0003052; tau*(m) as printed 0.0034090, without E7 at most 0.0035312
(2) m = 36: T(m; 7) with E7 0.0001831, without 0.0003052; tau*(m) as printed 0.0032190, without E7 at most 0.0033412
(2) m = 38: T(m; 7) with E7 0.0001831, without 0.0003052; tau*(m) as printed 0.0030537, without E7 at most 0.0031759
(2) m = 40: T(m; 7) with E7 0.0001831, without 0.0003052; tau*(m) as printed 0.0029868, without E7 at most 0.0031090
```

So without E7 the number 0.0034766 still holds at 36, 38 and 40, and not at 34; the other sizes from 26 to 60 are in `sbwithout.out` (without E7: missed at 34, kept at every even size from 36 to 60).

## 5. What is taken from which text, in which form, and what I read of it

- **J's final text** (`below/j/result.final.md`): Lemma J1 (i), as quoted in the proof of Lemma 1; the step of `quarter/two`'s Lemma 2 as its Remark R states it, with what it rests on there ("rests on that text's Lemma 1 and its statement (1)"); the bound for c_h, in the proof of its Corollary J5 ("c_h < √(2/(π(h + 1/2))) for every h ≥ 1"); the evenness of |N′|, in its (J3) ("N′(B) is closed under negating all signs and no signing is its own negative, so |N′(B)| is even"). Read: lines 1 to 184 (head, parts 0 to 3, the tests); not its parts 5 to 8.
- **`kconst/one/result.md`** (the first text on the constant; refereed by one instance, by its own head): §1 (1.1) to (1.3), Lemma N, Lemma R with its proof (I use its step (i)), Lemma C with its proof, §5 with (5.1), Lemmas E°, E5 and their proofs, §6 (the base weights; "Only fully live d (for B) have a positive term"; the sum of shape (0)). Read whole, once; none of it proved again here, none of its programs run.
- **P2** (`kpairs/p2/result.final.md`): the statement of Lemma E7 and its "Given" (what the numbers lose without it: part 4, `sbmore.out`, `sbwithout.out`); under E7 stand the constants of its program's output, which I did not form again (its §2.5: "h_6(2) = 1/2048, h_6(4) = 4097/8388608, h_6(6) < 3.33·10⁻⁴, h_6(8) < 2.23·10⁻⁴, and for m ≥ 10: h_6(m) ≤ (c*_m)^5 ≤ (c*_10)^5 = (210/1024)^5 < 3.63·10⁻⁴; so H_6 = h_6(4)"; referee sba checked h_6(4) by hand, by its report); the name N_d; the numbers "1,961 patterns without 3 with N ≤ 33", "sum 0.0146121", which my list reproduces. Read: the statements of Lemmas J, J′, E7, Theorem 1 and the paragraphs that a search for "weight" and "4097" returned; not its proofs. Its Lemmas J and J′ are NOT used.
- **`root/one/result.md`**: the definitions of its §1 and §4, (T5), (T6), (c1), (c2), (c4), the tail bound and the product formula of §4. Under the tail bound stands a lemma of a further text, which I did not open ("A(N − 1) ≤ 2^(N−1)·(u + 1)·x^u, u = (N − 1)/2, x < 0.5783 (proof of Lemma W there)", "there" being `sign-four-result.md`); it is under the sum 0.014671 and under the fourth part of ν. Read: lines 120 to 153, 156 to 181, 230 to 283 and the lines of a search for the definitions. Its Lemmas B, C, E, F were read for part 6, not used in the numbers.
- **`quarter/two/result.md`**: the definitions and the statements of Lemma 2 and Lemma 5, in the lines of a search; no proof read. The step of Lemma 2 rests on its Lemma 1 and its statement (1) (J's words above).
- **`kconst/one`'s programs** stand under the sum 0.014671 ("`sums3.py` lists the 16,581 patterns with N ≤ 33 one by one, with the weights of each shape, and bounds those with 35 ≤ N ≤ 61 by the first text's weights (2.4·10^(−6) in all)"); for the patterns without 3 with N ≤ 33 my list has the same 0.0146121, so of that sum only the allowance for N ≥ 35 is taken on trust (referee sba's reading; by referee sbb's count of the patterns with N ≤ 399 half the rest is about 0.0000277 where ρ has 0.000056938).
- **The two referee reports** (`../report-referee-sba.md`, `../report-referee-sbb.md`): read whole at the first revision; of the referees' folders I opened nothing. The two second reports (`../report-referee-sba-2.md`, `../report-referee-sbb-2.md`): read whole at the last revision; of the folders again nothing opened.
- **The plan** (`below/plan/plan-below.md`): its lines on the termwise sums (part 6) and the head of `plan/five1.out`. **The search report**: the rows of its table for 26 to 60 and the sentence on family B. `limits.md`: the one sentence that the brief quotes. T24, `best.json` beyond its first lines, the combination text, P1: not read.

## 6. Whose is what, with what I searched

- **The lead is the coordinator's** (the brief's points 1 to 5): Lemma 1 (iii) is its point 3, proved; the exact five-class term for one cell is its point 5 (and the planner's statement 8: "for the first level of 5 take the exact sum").
- **In the texts already.** For d = p^i a bound of the same form with any class stands as `root/one`'s Lemma E (part 0, item 1), for the event "bad at d and not bad at 1" and with the weight of Lemma E° built in; its section "The bound for even m" has "There are at most pk classes, so ℓ ≥ m/(pk)", which is Lemma 3 (a) for prime powers; its Lemma F has the classes that pay ("factor classes", the least class of a full cell left out) for prime powers, and (c4) is the product lemma. The plan (its part on general m) has "termwise sums over the fully live divisors prime to 3: `root/one` Lemma C, Lemma E with F … They give 0.108·C(m, m/2) at m = 26 (the pattern 5 alone 0.0551, {5,7} 0.0211), 0.075 at 40, about 0.07 beyond": the same kind of sum, with `root/one`'s weights. The identity behind Lemma 1 (ii) is J's Lemma J1; the descent to fully live divisors is `quarter/two`'s; all weights are `kconst/one`'s and P2's.
- **Mine** (as far as the search below shows; nothing searched in print, no network): Lemma 1 (ii) for composite d, as an identity for A_d with the event N_d; the rank lemma 3 (b) (a consequence of a step of `kconst/one`'s proof, drawn here); Lemma 3 (c), (d) for every d, with the greedy basis; Lemma 4 (b), (c); the sums, the monotony in m and the uniform bound of Theorem 5; the finding of part 0, item 2; the programs and tests.
- **At the revision.** F2(m) = c_(m−9)/128 in exact integers for every even m from 10 to 100 is the two referees', each alone; my text as returned had "which is c_(m−9)/128" for m = 10 to 56 from floating point (part 4, the test `sbtwo.py`), and my program now forms the integers again. Referee sbb's: what carries what (Remark (e)), the cross formula with the share c_(m−9)/256 (Remark (f)), that the form of Lemma 3 (c) is the least for no listed pattern. Referee sba's: the wording of part 0, item 1; the clause on the rank step; that the number at 100 needs the product formula without 3; the two leads of Remark (g). Mine at the revision: the exact numbers of Theorem 5 (iii) by integer square roots, the line of proof of the count without 3 with the list to N = 41, the combs with two rows. By the coordinator's message at the first revision, it searched its brief to me, the two referees' briefs and my text as returned for "c_(m−9)/128", "crosses" and "without Lemma 3" and found none of them there; in my text as returned the first does occur once, in the sentence quoted above, and the coordinator's last message says so (a slip of its earlier message, by its word; a second slip that it names, a bracket saying that my sentence on `root/one`'s Lemma E had gone onto its board, which it had not, touches nothing in this text). I searched nothing further at the revisions.
- **At the second looks** (each its referee's own, formed again by me as the places say). Referee sba's: the number for the middle part with the prime 3 kept (referee sbb has it too, alone); the estimate for the second lead of Remark (g); the clause that the signings of the cross of Remark (f) are bad at neither 5 nor 7; the correction on Case A of Lemma 4 in part 7. Referee sbb's: that for d = p the two events of part 0, item 1 are the same; the number 0.0328004201 for the rounded quotient; the listing of all crosses to 24 elements; the 0.1760 on the combs with two rows and the reason why that family cannot come near the bound; the split of the loss without Lemma 3 (d) by pattern and the narrower sentence on what counts reach; that the upper values of my output were cut off. Both, each alone: the example of every residue modulo 25 twice; that the fourth part of ν was given only by rounded numbers; that both had computed exact maxima for k cells. Mine at this revision: the count of the ranks of the combs (12 throughout, where referee sbb's report has 10, 11, 12), the tie at the corner among the crosses, the exact split at 34, and the checks of `sblast.py`.
- **What I searched**, with the line breaks taken out, in J's text, the plan, the search report, `limits.md`, `root/one`, `root/three`, the combination text, P2, P1, `kconst/one`, `quarter/two`: "φ(g)/g", "phi(g)/g", "greedy", "max-weight", "largest class modulo", "a largest class", "any class modulo", "divisor by divisor", "termwise", "term by term", "h_d", "#O·", "density". Hits: the sentences of `root/one` and of the plan quoted above; "largest class modulo L" in J's text and the search report (the class modulo L or L*, not modulo d); "divisor by divisor" in the combination text (about bounds of E1 and W2 for powers of 3) and "term by term" in P1 and `root/three` (I did not follow these); no hit for the rank bound or a greedy basis. I did not search the four referee reports of J, nor texts outside this list.

## 7. What I am least sure of, in the order in which a referee should attack

0. **(Added at the revision; referee sbb's finding, narrowed at its second look.)** Without Lemma 3 (d) the bound is above the planner's need at every even m up to 44; this rests on Lemma 3 (d) at the pattern {5, 7} (of the 0.000396729 lost at 34, 0.000396729; at 40, 0.000583649 of 0.000598907), where its bound is the constant 1/512 up to 26 elements, so no count of signings of ten to eighteen elements reaches its dependence on the size there (at the pattern 5 with one cell its bound does change with m from 10 on: 1/16, 3/64, 5/128, 35/1024, 63/2048 at 10 to 18; `sblast.out`, part 4). Beyond eighteen elements it has been tested at {5, 7} by exact formulas only: on crosses on Z_35 by referee sbb (m = 10 to 60) and again by me (m = 26 to 44, at most 0.6725 of the bound), and on combs with two rows by me and by referee sbb's listing (at most 0.1760 of the bound; that family cannot come near it). Referee sba read its proof and found no gap. It stays the first thing to attack.
1. **Lemma 3 (d)**: the greedy basis (that it meets every initial segment in its rank, and that the place of H_d may be put first), the claim that the product (∗) runs over R factors on at least φ(g)m/g elements, and R ≥ k + s(d*) taken from the proof of Lemma C. It carries the terms of {5, 7}, {25, 7}, {5, 11} in every number of Theorem 5. (Case A of Lemma 4 uses the product lemma itself, not Lemma 3 (d), and `sbwithout.py` keeps it when (d) is left out: referee sba's correction of what this item said.) The tests assert it at every pair and it is attained, but with the true h_d it was never strictly the least of the three bounds (part 4).
2. **Lemma 4 (b) and (c)**, written in a few minutes: in (b) the three cases, the count k + 6 of factors, C₀ with Ĝ (the parity of h_d), the union over the cells in Case C; in (c) the formula and the program's list of all class sizes (exact integers since the revision; the value c_(m−9)/128 is a computed fact for m ≤ 100). Lemma 4 carries τ*(34), …, τ*(54), that is S1 below 56; at 34 the margin is 0.0034766 − 0.0034090, at 40 it is 0.0034766 − 0.0029868; without (c) S1 starts at 38. For k = 2 the bound of (b) was held against the exact largest share over all lists of class sizes of two cells for every even m from 10 to 56 (`sbtwo.out`: never exceeded); for k ≥ 3 I made no such check; both referees did, by their reports (sba: k up to 8, m up to 60; sbb: k = 2 to 6, m up to 100): never exceeded. By counts of signings: tested on 659 pairs of a multiset and a divisor of pattern 5 with k ≥ 2 in the three runs (381 with a signing), with m ≤ 22 only.
3. **Theorem 5 (iii)**: the two-sided bound for c, the supremum over N, the bound g/φ(g) ≤ √(N/3), the tail with `root/one`'s x < 0.5783 (not checked), the count without 3 (now with its line of proof). The arithmetic is exact since the revision; the margin of the stated 0.03281 over ν(100) is about a hundred-thousandth, and that of 0.035 is 0.0022; the range 34 to 2418 by exact fractions overlaps it.
4. **That each weight applies** to D′_d beside a largest class (Lemma 2): the identification of cells and patterns of B with those of D′_d ∪ {0}; E5 and E7 for decorations of odd size.
5. **The number 0.014671** for the patterns outside 𝓛 (a sum of another text's programs; my list agrees for N ≤ 33), and (T6) for B.
6. The programs: the stopping rules of the two loops in `T`; `sbfive.py`'s lists of five sizes.

## 8. What failed

- **The lead's arithmetic** (part 0, item 2), and with it my first version, which had the bounds by cells and by ⌈m/N⌉ only: 0.0042623·2^m at 40 (this is τ(40)), above 0.0034766; it is what remains as τ and reaches 0.0034766 only at 56.
- **A sharper bound for the pattern 5 that is uniform in m.** Merging the classes that pay 1/4 (the even classes with a sum other than 0) loses about ten elements a class and is useless at m ≤ 60; I left it. So the uniform ν (0.03281 from 100 on) stays well above what τ* shows at single sizes (0.0210 at 100).
- **S1 at 26 to 32.** At 26 the terms are: the pattern 5 0.0016158 (one cell, the exact F5), {5, 7} 0.0019531, 25 0.0004883, 7 0.0002441. What is lost, as far as I see: a value new at d may be the value at 1 (in the example with two cells of singles half of the signings counted at 25 have sum 0, so the count of N′ is half the term); the weight 1/256 of {5, 7} against small sizes; and the maximum over (k, N) taken pattern by pattern, although one multiset cannot have every pattern at its worst.
- Not attempted: P2's conditional weights for {5, 7}; odd m; anything about 3.

## 9. Changes after the referees' reports

### First list: after the first reports

The reports are `../report-referee-sba.md` and `../report-referee-sbb.md`; both read the text as returned (`result.as-returned.md`), and I read both whole before changing anything. No value of a numbered statement has changed; the difference of the two texts is `result.changes-after-referees.diff`. Each offered wording was held against its source before it was taken. This list is as it was written at the first revision and was before the referees at their second looks; where the second list says otherwise, the second list holds.

**Referee sba, required.**
1. *Lemma 4 (c) exact; the head; Theorem 5's "Given".* Made as asked, with integers of my own: `sbfive.py` now forms 2^t·A and 2^t·B of every cell as integers and takes the largest A₁A₂ − B₁B₂ from the nondominated pairs; `sbf2x.out` has F2(m) = c_(m−9)/128 at each of the 46 even sizes from 10 to 100. "Floating point" is out of the head and of Theorem 5's "Given" for F2. Added to the referee's sentence, at the coordinator's request: that it is a computed fact for the sizes computed, not a formula proved for every m.
2. *Part 0, item 1.* Made as asked, in the referee's wording, held against `root/one`'s Lemma E and its proof (lines 233 to 254). One clause is mine (the example of a signing of sum 0 counted in A_d); the referee's further remark that neither event contains the other is given as its own, one direction unchecked.
3. *Lemma 3, "Given" for (b).* Made as asked; the source paragraph does begin "Let p ∈ A(O), g′ = g/p".
4. *Theorem 5, "Given" and proof of (iii): the product formula with the prime 3 left out.* Made otherwise: the formula is stated in the referee's words, but in place of "used unchecked for 35 ≤ N ≤ 61" it now has its line of proof in the proof of (iii), and my list of the patterns agrees with it for every N ≤ 41 (11,840 patterns).

**Referee sba, offered.** Lemma 1's "Given" names what the step rests on: made, in J's words. `root/one`'s tail takes a lemma of a further text: made (Theorem 5's "Given", part 5). "34 ≤ m ≤ 98 by τ, m ≥ 100 by ν(100)" and integer square roots: made (Theorem 5 (iii), `sbunix.py`). P2's weights over a group, and the exact maxima for k cells in the place of Lemma 4 (b): not taken, for want of time and of a proof of mine; they stand as marked leads in Remark (g).

**Referee sbb, required.**
1. *§8, "(0.0226 at 100)".* Made as asked: "(0.0210 at 100)"; table (D) has 0.021044.
2. *Theorem 5, "Given": the evenness of |N′(B)| and the bound for c_h.* Made as asked, each with its sentence of J's text.

**Referee sbb, offered.** (1) Lemma 4 (c) exact: made (as sba's 1). (2) The column of table (D): made otherwise; it is now headed as the counts that the brief gives, and all 26 rows of the searcher's table are held against the even number in `sbmore.out`. (3) What "I" and "II" are: made (part 4). (4) The head's "exact counts": made; the head now says that the decision was in floating point and that the referee repeated such counts in integers. (5) What carries what: made (Remark (e), part 0 item 8, `sbwithout.out`); the referee's numbers came out the same in my program. (6) The programs' stale names ("Theorem 4", "Lemma 5", the column label): made; `sbnum-100.out` was made again and differs from the earlier output in that label only.

**Missing among what the statements rest on.** Referee sba's four: the lemma of a further text under `root/one`'s tail (made: Theorem 5's "Given", part 5); `kconst/one`'s program for the patterns with N ≤ 33 (made: the same places); `quarter/two`'s Lemma 1 and statement (1) (made: Lemma 1's "Given", part 5); the constants under E7 (made: part 5, in P2's words; not formed again by me). Referee sbb's two are its required change 2 (made). Each quotation was looked up at its source by the program that assembles this text (`sbasm.py` asserts that the words stand there).

**Of the referees' own findings.** (i) What rests on Lemma 3 (d): said in part 7, item 0, and part 0, item 8; a second family at 26 to 44 elements was tested (`sbcomb.py`, combs with two rows), and it stays far from the bound, so the test is weak. (ii) The exact maxima for k cells and the group of P2: not taken (Remark (g)). (iii) The cross formula: formed again by a formula and program of my own, equal to counts of signings on 60 combs; the share c_(m−9)/256 holds for every even m from 10 to 60 (Remark (f)); the numbers "without Lemma 3 (c)", "without E7", and also "without Lemma 3 (d)" and "without Lemma 4 (c)", hold (Remark (e)).

**Numbers.** None of the text as returned has changed. Added: F2(m) = c_(m−9)/128 (m = 10, …, 100, exact); the three numbers ν(100), ν(400), ν(2000) to fifteen places; the numbers of Remark (e); c_(m−9)/256 of Remark (f); the quotients of `sbcomb.out`; 11,840 patterns without 3 with N ≤ 41.

**Not done.** A test of Lemma 3 (d) at 26 to 44 elements that comes near the bound outside the crosses; the exact maxima for k ≥ 3 cells; the maximum over P2's group; any check of x < 0.5783 or of the lemma under it; the other direction of referee sba's remark on the two events; the decision "bad" of `sbtest.py` in exact arithmetic (referee sbb's counts have it).

### Second list: after the second looks

The second reports are `../report-referee-sba-2.md` and `../report-referee-sbb-2.md`; both read the revised text (`result.as-at-second-look.md`), and I read both whole before changing anything. No number and no bound of a numbered statement has changed; the difference is `result.changes-after-second-looks.diff`. Each offered wording was held against its source or formed again by `sblast.py` or `sbunix.py` before it was taken. What follows, and every change that it lists, has been read by nobody.

**Referee sba, required.**
1. *Proof of (iii), the fourth part as an exact expression.* Made, with both referees' forms of T (they are one) and the bound 0.610516 for q (referee sbb's; sba's 0.61052 is the rounded number that does not fix the part).
2. *Part 7, item 2, "for k ≥ 3 there is no such check".* Made word for word; also in part 4.
3. *Part 6, "In the texts already".* Made word for word.
4. *Remark (g), where the exact maxima would make τ* smaller.* Made, joined with referee sbb's 8; the sizes are given as my own program has them (three cells at 30, 50 to 60, 68 to 100; one cell at 26, 28, 32 to 48 and 62 to 66).
5. *Proof of (iii), "and 2000 ≤ 2418".* Made word for word.

**Referee sbb, required.**
1. *The two-row combs (part 0 item 6, part 4).* Made otherwise: "at most 0.1634" for my draws and the referee's 0.1760 (formed again) are both said; the referee's reason is taken with its count corrected: the rank is 12 for 13, 14 and 15 classes, so "at least one" independent class more, not "one".
2. *The fourth part of ν.* Made (as sba's 1).
3. *The block of `sbunix.out`.* Made: the program now rounds every upper value up, and the block's head says so.
4. *Part 0, item 1, d = p.* Made word for word, with the example for the other direction counted by me.
5. *Table (D), the head of the column.* Made word for word.
6. *Part 0 item 8 and part 7 item 0, what counts reach.* Made otherwise: the wording is the referee's, but the loss at 34 is given as my program has it exactly (the whole of it lies at {5, 7}; the referee's 0.0003968 was a difference of rounded numbers).
7. *Three sentences that were untrue.* Made, each.
8. *Remark (g).* Made (as sba's 4).
9. *Remark (f), its title; "(the best cross)".* Made, with the listing formed again; the tie at the corner is added from my listing.
10. *The title.* Made word for word.

**Offered, taken:** part 0 item 1 without "one direction unchecked" (sba); the number at 24 in Theorem 5 (iii) (sba); the evenness does not rest on J's Theorem V (sba; looked up in J's part 3); the first sentence on what stands under 0.014671 (sba); the list of programs in part 4 (both); "by me" in the sentence on floating point (both); max(1, ·) in part 0 item 3 (sba); Case A of Lemma 4 in part 7 item 1 (sba); "summed over the primes P" in the line of proof (sbb); the head of (B) (sbb); Remark (f) for every even m ≥ 10 with the clause on 5 and 7 (sba).

**What the referees drew at the second looks** stands as marked lines, each "read by nobody": the estimate for the second lead (Remark (g)); the middle part with the prime 3 (proof of (iii)); the reason for the combs and the listing of the crosses (part 4, Remark (f)); the example on Z_25 (part 0, item 1).

**Numbers.** None of a numbered statement has changed. Added in Theorem 5 (iii): τ*(24)/c_24. Changed elsewhere: "below 0.17" is now "at most 0.1634 in my draws, 0.1760 in referee sbb's listing"; "a factor up to six" is now "below about 5.7"; the upper values of the block of `sbunix.out` are rounded up.

**Not done.** No proof of either lead of Remark (g); no family that comes near Lemma 3 (d) at 26 to 44 elements; x < 0.5783 and the lemma under it unchecked; the examples on Z_25 and the counts of `sbtest.py` are decided in floating point.
