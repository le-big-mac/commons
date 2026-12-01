# Twenty elements: the minimal divisors of a signing (Lemma U20; Exc(A) is empty under (6,4,4,4,2), has at most 120 signings always and at most 26 by the first referee's statement), and twenty-two elements that are not heavy: |N′| ≤ 6780, ≤ 6000 by a second statement, and at most 4614, the largest value, by the second referee's theorem (role U20)

*Role U20 of the round on twenty-two elements. Written by one fresh instance in one sitting on 1 December 2026; revised by the same instance after two referees' reports (part 8). Programs and outputs are in `round22/u20/`; the text as returned is `result.as-returned.md`.*

## 0. In short

**As returned, both statements of my role were proved on paper and tested, each with one crude number. Two referees have read the text as returned, one part each, one look each, and neither found a gap. What they drew beyond it, which I have checked line by line and tested and which nobody has read as it stands here (Statements 11 to 14), makes both numbers sharp or nearly so: |Exc(A)| ≤ 26 for twenty elements (12 occurs), and the largest |N′| of a multiset of twenty-two elements that is not heavy is exactly 4614.**

**Readings.** Two referees, each a fresh instance briefed to assume that the text is wrong, one part each, one look each, at the text as returned. The first (Statements 1 to 5): "I was briefed to assume the text wrong. I found no gap in my part." The second (Statements 6 to 10): "I found no gap and no refuting multiset." "Statements 6, 7, 8, 9 and 10 hold as written." Their required changes are made (part 8 lists each). **Statements 11 to 14, the changed sentences, and everything else that part 8 lists as added have been read by nobody.**

**(a) Twenty elements** (Statements 1 to 5: as returned; read by the first referee). Among the divisors prime to 15 at which a signing outside sum 0 is bad, one divides all the others (Statement 2: R16a's Fact E18⁺ one size up). If a signing η of N′(A) is bad at a power of 5, the least such power is its only minimal divisor, except for the two signings with twenty equal signs, which can have a second one, of the kind 13 (Statement 3 (I): this is exactly how R16a's Lemma U18 (I) fails at twenty). A signing with two minimal divisors has one with a prime q ≥ 11, so |Exc(A)| ≤ 92 + 26 + 2 = 120 (Statement 3 (II)). **If A is one full group at a level of 5 with a list of H20, Exc(A) is empty for the four lists with a class of two, the record's (6,4,4,4,2) among them, and for (4,4,4,4,4) it is empty or the set of the two signings with twenty equal signs** (Statement 3 (III)). So **|N′(A)| + |Exc(A)| ≤ 2178 for every A, above 2048 only under (4,4,4,4,4), above 2026 only under (4,4,4,4,4) or (6,4,4,4,2)** (Statement 4; its 2074 is attained), and, for the row (18,2,2), given R16a's Lemma I20 (a) stated for twenty-two elements, |S| ≤ |N′(A)| under every list of H20 (Statement 5, conditional). *Added after the reports, the first referee's:* every minimal divisor has one of seven forms with at most two primes, and two divisors p^i·t, q^j·t at which a signing is bad force t (Statement 11); a signing has at most two minimal divisors, in exactly three kinds of pairs, so **|Exc(A)| ≤ 26** (Statement 12), and then 1932 stands for 2026 and |S| ≤ |N′(A)| + 26 outside the lists of H20. A multiset with |Exc(A)| = 12 exists (the first referee's; counted by me), so the largest value lies between 12 and 26.

**(b) Twenty-two elements that are not heavy** (Statements 6 to 10: as returned; read by the second referee). If more than 3552 signings outside sum 0 are bad at powers of 5, the multiset is a full group of twenty elements with one of four lists of H20 and two more elements, N′ is exactly "five equal sums" together with the signings at divisors prime to 15, and |N′| ≤ 4100 + 514 = 4614, which is attained; if more than 2796 are in N_7, the multiset has a class of one element at a level of 5, no signing outside sum 0 at a power of 5, and |N′| ≤ 3864 (T20's Remark R1 one size up, the plan's lead; 3898 as returned); every multiset has at most 3432 signings in N_7 outside sum 0 (Statement 8 (B7); N22 has 3466); otherwise the sum of the single bounds is 3552 + 2796 + 432 = **6780** (Statement 8). Statement 10 treats three more kinds of structures of 5 in the same way and gets **6000**; its 4066 is attained. *Added after the reports, the second referee's:* more than 2540 signings in N_7 leave none at a power of 5, which proves the 5744 that the text as returned named and did not prove (Statement 13; I added one step for the structure (16,1^6)); and, by four propositions on the structures of the lowest level of 5 with a signing and a case list that I held against my own table of the 197 structures, **every multiset of twenty-two elements that is not heavy has |N′| ≤ 4614, and 4614 is the largest value** (Statement 14).

**What Statement 8 is used for in this round** (a reading of what the coordinator tells me of two texts that I have not read; not a theorem of mine). Two row texts state a clause under a hypothesis on this set: the text on (14,4,4), its clause (iv), "Hypothesis U(X): every multiset of twenty-two elements that is not heavy has |N′| ≤ X", which it needs with X ≤ 7714; and the text on (10,6,6), its clause (iii), which needs 7788. My second referee: "Statement 8 is U(6780) word for word." A referee of the text on (14,4,4) proved, of its own and unrefereed, a cruder bound for the same set by another road (7328, through "more than 2796 signings at 7 leave none at 5"); it does not conflict with mine.

**Not proved, not claimed:** the largest |Exc(A)| (between 12 and 26); anything about divisors divisible by 3, about the rows, or about β(22). **Tests** (part 3): the clauses are asserted by programs of mine on built families and on climbs, except those that part 3 names (Statement 5; Statement 6 for single multisets; the exponents in Statement 2; both of the last two are asserted by the referees' programs, by their reports); the statements added after the reports are asserted in the runs made after them (exact counts by N22's counter; a second counter agrees on the fourteen multisets named). The clauses that say "does not exist" (Statement 3 (I), (II); Lemma Z of Statement 12) can only fail to be met, and part 6 says where the families are thin.

## 1. What is claimed (numbered statements, each with its "Given")

**Setting and words.** n odd; A is a multiset of twenty elements of Z_n (Statements 1 to 5), B a multiset of twenty-two (Statements 6 to 10); independent uniform signs; all counts are numbers of signings. Words as in R16a ("Setting and words") and N22 ("Setting and words"): group at level i of a prime p (a class modulo p^(i−1)), its subclasses (the classes modulo p^i in it), slice, flat, full, live (Q3 §1); the structure (sizes; R) of a full group with R elements outside it; 1^k for k sizes 1; F_0 = "the signs add up to 0"; N = the signings bad at some e prime to 3 (e = 1 included), N′ = N \ F_0; N_q (q ≥ 5 prime) = the signings bad at some e > 1 prime to 3 all of whose levels are live and whose largest prime is q; Pure_i = the signings bad at 5^i; P5 = the signings bad at some power of 5 (1 included); σ(X) = the sum of the signs on X; v_5(e) = the exponent of 5 in e; Z(r) = C(r, r/2) for even r and 0 for odd r. For a signing η of a multiset: **D(η)** = the set of the divisors e > 1 of the modulus, prime to 3, at which η is bad; **M(η)** = the set of the members of D(η) that are minimal under divisibility; by (F2) every member e of M(η) has its top levels live (for every prime p with p^j ∥ e, level j of p is live for the multiset; if not, η is bad at e/p, which is a member of D(η) or is 1, and η ∉ F_0). **Exc(A)** = the set of the η ∈ N′(A) with |M(η)| ≥ 2 (no member of D(η) divides all the others; R16a's word). **E(A)** = the signings of A outside F_0(A) that are bad at some e > 1 prime to 15 (R16a's E; N22's A(B) for twenty-two elements; here always written E for twenty elements and A(B) for twenty-two). A multiset is *one full group s at level i of 5* if it lies in one class modulo 5^(i−1) and its classes modulo 5^i have the five sizes s. **H20** = {(4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)} (R16a's); T20's *seven heavy lists* are these and (10,4,2,2,2), (12,2,2,2,2). For twenty-two elements *heavy* is N22's word: one full group at a level of 5 with one of the ten lists of five even sizes with sum 22. For twenty elements: **l_1** is the first live level of 7, **a** the live level of 11 and **c** the live level of 13 (at most one each, (F3): ⌊19/10⌋ = ⌊19/12⌋ = 1), when they exist.

**Given** (by name and place; part 4 says what I read of each).
- From Q3 (`quarter/three/result.md`): (F1) in both directions, (F2), (F3), the two trivial facts (a single element has no bad signing; a bad signing of two elements has opposite signs), Lemma G (i), (ii), (iii).
- From N1, in the form in which T20 and N22 quote them: (8.3) (N of three elements is empty), (8.4) (a bad signing of four elements has sum 0).
- From R14a (`rows18/r14a/result.final.md`): (Z) ("A signing bad at a prime power q^a, a ≥ 1, has a sum divisible by q") and (D7) ("Let ζ be a signing of a multiset D of r ≤ 7 elements that is bad at some e″ ≥ 1 all of whose prime factors are at least 7. Then σ(ζ) = 0 (so r is even), or r = 7, ζ has seven equal signs and D is one full group (1^7) at some level j of 7 with 7^j | e″").
- From T18 (`round19/t18/result.final.md`): Tool 1 (stated there for any number of elements); Fact E (an even number of at most twelve elements, bad at some e prime to 15: sum 0).
- From T20 (`round20/t20/result.final.md`): Fact E14 (fourteen elements, bad at some e prime to 15: sum 0 or fourteen equal signs); Lemma F7 (twenty elements: no signing is bad at a divisor e prime to 3 with 7^(l′) ∥ e for a live level l′ of 7 above the first); Lemma C20: N_19(A) = ∅, (11) |N_11(A)| ≤ 92, (13) |N_13(A)| ≤ 26, (17) |N_17(A)| ≤ 2; Lemma N20 (b) (the numbers 1904 and 1842 for (10,4,2,2,2) and (12,2,2,2,2)); Remark R1 (a multiset of twenty elements that is not one full group with one of the seven heavy lists at a level of 5 has |N′| ≤ 1906), which is the first referee's there, read as new by one other referee.
- From R16a (`round20/r16a/result.final.md`): the small facts (O⁺), (★1), (★2); Fact E20 (i) ("If η is a signing of B bad at d, 3 ∤ d, with 7^l ∥ d, l ≥ 1, and level l of 7 is live, then no level of 7 below l is live") and (ii) (of twenty elements: at most 20 signings of E with largest prime 11, at most 6 with 13, and "if one of the last two kinds occurs, no signing outside F_0(B) is bad at a power of 7"); Lemma N20h (for the five lists of H20: N′ ⊂ (Pure_i \ F_0) ∪ E, |Pure_i \ F_0| = 2050, 1920, 1800, 1792, 1680, |N′| ≤ 2178, 2048, 1928, 1920, 1808); Remark U20 (its multiset on Z_455).
- From T17 (`seventeen/t17/result.final.md`): Lemma B17 (B5) (seventeen elements: at most one level i has Pure_i ≠ ∅; if no level of 5 has the structure ((13,1,1,1,1); 0), |N_5| ≤ 2772; T17's "heavy at 5" is "some level i of 5 has structure ((13,1,1,1,1); 0)").
- From T21 (`round21/t21/result.final.md`): Tool B (a level of q ≥ 7, for any number of elements, with the words "valid for 𝒟").
- From N22 (`round23/n22/result.final.md`): Lemma F22; Lemma C22: the inclusion N′(B) ⊂ ⋃ N_q(B), (5) ("If two levels i < i′ of 5 have signings outside F_0(B) bad at their powers, then … in every case that is not heavy |N_5(B) \ F_0(B)| ≤ 3552"), (7) ("If no full group of the first live level of 7 has a single element: at most 1458"), (11), (13), (17), (19) (330, 92, 8, 2); Lemma A22 (|A(B)| ≤ 514); Remark D (twenty-two elements in one class modulo 5^(i−1) with at least two classes modulo 5^i, one of them with exactly one element: N_5(B) \ F_0 = ∅ and |N′(B)| ≤ 3898); and the numbers n(r), ω(u) "for the powers of 5, 1 included" of its paragraph "The numbers" (part 2 there), each with the source that N22 names: n(2), …, n(16) = 0, 3, 1, 10, 3, 35, 10, 127, 35, 466, 126, 1733, 462, 6503, 1716; ω(1), …, ω(15) = 0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924.
Each as it stands there and for the object named. What I take from PROOFS and not from statements is stated and proved again here: the forms and the sums of the three kinds at divisors prime to 15 (from R16a's proofs of Fact E20 (ii) and Remark E20′: Statement 2, with its proof written out); the step "k > i is impossible" and the step "k = i" of R16a's proofs of Lemma U18 (III) and Lemma N20h (in the proofs of Statements 3 (III) and 8 (i′)); R16a's proof of Lemma U18 (I), (II) (the model of Statement 3 (I), (II), written out for twenty); T20's proof of Remark R1 (the model of Statement 8 (ii), written out for twenty-two); N22's proof of Lemma C22 (7) (the list at 7: Statement 6, with its proof and a table by a program of my own); N22's table of Tool 1 for one level of 5 (Statement 7, by a program of my own).

### Twenty elements

**Statement 1 (Fact O13: thirteen elements at divisors whose primes are at least 7).** *Given: (F1), (F2), (F3), Lemma G (ii), (Z), (★1), (★2), (8.4), the fact on two elements.* A signing ζ of a multiset of thirteen elements that is bad at some m ≥ 1 all of whose primes are at least 7 has σ(ζ) ∈ {±7, ±11, ±13}; in particular σ(ζ) is not divisible by 5. (R16a's (O⁺) is this for an odd number of at most eleven elements, with {±7, ±11}.)

**Statement 2 (Fact E20⁺: twenty elements at divisors prime to 15: the form, the sum and the least divisor).** *Given: (F1), (F2), (F3), Lemma G (ii), (Z), (D7), (O⁺), (★1), (★2), Fact E, Fact E20 (i).* Let A have twenty elements and let η ∉ F_0(A).
- (P) If η is bad at some e′ > 1 prime to 15 with its top levels live, and q is the largest prime of e′, then exactly one of: q = 7, e′ = 7^(l_1) and σ(η) = ±14; q = 11, e′ = 11^a·7^(l_1) and σ(η) ∈ {±4, ±18}; q = 13, e′ = 13^c·7^(l_1) or 13^c·7^(l_1)·11^a, and σ(η) ∈ {±6, ±20}.
- (L) If η is bad at some e prime to 15, then **among the divisors prime to 15 at which η is bad one, g(η), divides all the others**; g(η) is one of the four numbers of (P), with the sum of its kind.
(This is R16a's Fact E18⁺ one size up. (P) is what R16a's proofs of Fact E20 (ii) and of Remark E20′ show, case by case; R16a's statements have the three kinds, the sums and "exactly one of the three kinds", and not the least divisor. Fact E20 (i) is used as it stands.)

**Statement 3 (Lemma U20: twenty elements: the minimal divisors, and where there are two).** *Given: Statements 1 and 2; (F1) in both directions, (F2), (F3), Lemma G (i), (Z), (O⁺), (★1), (★2), (D7), Fact E, Fact E14, Lemma F7, Lemma C20 (N_19 = ∅; (11), (13), (17)).* Let A have twenty elements and η ∈ N′(A).
- (I) If η is bad at a power of 5, let 5^k be the least such power. Then σ(η) = ±10 or ±20, 5^k ∈ M(η), and **M(η) = {5^k} unless η has twenty equal signs and is bad at some e prime to 15; then M(η) = {5^k, g(η)}, and g(η) is 13^c·7^(l_1) or 13^c·7^(l_1)·11^a** (the kind 13). (So R16a's Lemma U18 (I), which Remark U20 shows to fail at twenty, fails for the two signings with twenty equal signs and for no other signing.)
- (II) If no member of M(η) has a prime q ≥ 11, then |M(η)| = 1. So **Exc(A) ⊂ N_11(A) ∪ N_13(A) ∪ N_17(A), and |Exc(A)| ≤ 92 + 26 + 2 = 120.** (Crude. A multiset with |Exc(A)| = 12 exists: the first referee's, (IV); my own runs met 8. Changed after the first report, its change 2; as returned: "the largest |Exc(A)| met in the tests is 8". After the reports: |Exc(A)| ≤ 26, Statement 12, the first referee's.)
- (III) If A is one full group at a level i of 5 with sizes in H20, then for every η ∈ N′(A): M(η) ⊂ {5^i, g(η)}. So **Exc(A) = ∅ for the four lists (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2)**, and for (4,4,4,4,4): Exc(A) is empty, or it is the set of the two signings with twenty equal signs; the second exactly if the signing with twenty equal signs is bad at some e prime to 15.
- (IV) (counts, part 3) Exc(A) is not empty for: R16a's multiset of Remark U20 on Z_455, one full group (4,4,4,4,4) at 5 (Exc(A) = the two signings with twenty equal signs, minimal divisors 5 and 91; |N′(A)| = 2054); and for multisets on Z_5005 with signings of sum ±6 whose minimal divisors are 55 and 91 and signings of sum ±18 whose minimal divisors are 65 and 77 (the two kinds that R16a's Lemma U18 (IV) has for eighteen elements). **A multiset with |Exc(A)| = 12 exists** (changed after the first report, its change 2; as returned: "the largest |Exc(A)| that I met is 8"): the first referee's, R16a's A_X with two more copies of its element 3430, on Z_5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]: |N′| = 90, six signings with minimal divisors {55, 91} (sum ±6) and six with {65, 77} (sum ±18) (the referee's count; counted again by me with two programs, part 3). My own runs met at most 8.

**Statement 4 (Corollary U20c: |N′(A)| + |Exc(A)|).** *Given: Statement 3; Fact E20 (ii) (the numbers 20 and 6 and the clause on the powers of 7); Lemma N20h; Lemma N20 (b) (1904, 1842); Remark R1 (1906).* For every multiset A of twenty elements:
- (1) if A is one full group (4,4,4,4,4) at a level of 5: |N′(A)| + |Exc(A)| ≤ 2178; more exactly either Exc(A) = ∅ and |N′(A)| ≤ 2178, or |Exc(A)| = 2 and |N′(A)| ≤ 2050 + 26 − 2 = 2074, **and 2074 is attained** (added after the first report, its change 3: R16a's multiset of Remark E20′ on Z_1001 with classes (4,4,4,4,4) modulo 5; the referee's example on Z_5005, [1001, 3003, 2926, 3850, 4137, 3423, 3710, 1995, 4284, 567, 3857, 1141, 427, 4718, 715, 2431, 1144, 1859, 2574, 2288], has |N′| = 2074 and |Exc| = 2 by my count too, part 3; so |N′| + |Exc| = 2076 with Exc not empty occurs);
- (2) if A is one full group (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2) at a level of 5: Exc(A) = ∅ and |N′(A)| ≤ 2048, 1928, 1920, 1808;
- (3) otherwise |N′(A)| + |Exc(A)| ≤ 1906 + 120 = 2026. (After the reports: 1906 + 26 = 1932, given Statement 12, the first referee's.)
So **|N′(A)| + |Exc(A)| ≤ 2178 for every A; it is above 2048 only if A is one full group (4,4,4,4,4) at a level of 5, and above 2026 only if A is one full group (4,4,4,4,4) or (6,4,4,4,2) at a level of 5; and for the record's list (6,4,4,4,2), Exc(A) = ∅.**

**Statement 5 (Remark S: what this gives to the row (18,2,2); a reading aid, conditional).** *Given: Statement 4; and R16a's Lemma I20 (a) with its proof, READ FOR A FIRST SPLIT (m,2,2) WITH m = 18: I read that proof and found no use of the number of elements in it (it uses the cover of Proposition 1, Fact Q for four elements and the definitions); a text on the row must state it for twenty-two (the plan calls it Lemma I22 (a)); I do not prove it here.* In the words of R16a's row (B with first split (18,2,2), classes C, P, P′; A = C ∪ P; S; η(ε) = (ε|C, −ε|P)): if two signings of S have the same η, then by that proof τ = 0, so η has opposite signs on P, and η ∈ Exc(A); so the two signings with twenty equal signs are never such an η, and |S| ≤ |N′(A)| + |Exc(A) \ {the signings with twenty equal signs}|. With Statements 3 and 4: **η is injective on S and |S| ≤ |N′(A)| whenever A is one full group with a list of H20 at a level of 5; |S| ≤ 2178 for every B of the row; |S| > 2048 only if A (and, by the symmetry in P and P′, A′) is one full group (4,4,4,4,4) at a level of 5; |S| > 2026 only if A is one full group (4,4,4,4,4) or (6,4,4,4,2).** (After the reports, given Statement 12, the first referee's: |S| ≤ |N′(A)| + 26 ≤ 1932 outside the lists of H20.)

### Twenty-two elements that are not heavy

**Statement 6 (Fact L7: the list at 7).** *Given: (F1); Lemma G (i), (iii); Tool B with the numbers n(r), ω(u) for the powers of 5; Lemma F22; Lemma C22 (7) (the 1458); (8.4), (8.5) and the proof step of N22 quoted in the proof; the table of `tab7.py` (1), whose W(R) is the largest product over subclasses of groups that are not full and further full groups WITH a single element (Tool B's own W(R) has a third kind, a further full group without one, which the proof removes).* (The "Given" completed after the second report, its change 2.) Let B have twenty-two elements and let l be the first live level of 7. If no full group at level l has a single element, |N_7(B) \ F_0| ≤ 1458. If a full group G at level l has a single element, then every signing of N_7(B) is bad at some 7^l·5^k (k ≥ 0), and |N_7(B) \ F_0| is at most Tool B's number 2·∏ n(r_t)·W(R) of the structure (sizes of G; R); this number is **3466 for ((13,4,1^5); 0), 3432 for ((16,1^6); 0), and at most 2796 for every other structure** (2796 at ((11,6,1^5); 0) and ((11,4,3,1^4); 0), then 2772, 2540, …; at most 1864 if R > 0). (N22's Lemma C22 (7) states the first two numbers; the third is in its proof's table; here by a program of my own.) (Added after the second report, its change 3: 2796 is Tool B's number and is NOT attained: outside the two top structures |N_7(B) \ F_0| ≤ 2772 (Statement 13, the second referee's), and 2772 is the largest value met there.)

**Statement 7 (Fact L5: one level of 5).** *Given: Tool 1; the table of `tab7.py` (2).* For twenty-two elements, Tool 1's bound for the number of signings outside F_0 bad at 5^i is above 3552 only if level i has one of the structures: one full group that is all of B with one of the ten heavy lists; or one full group H with sizes (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2) or (8,4,4,2,2) and two other elements (bounds 4100, 3840, 3600, 3584). The next numbers are 3432 (two full groups (13,1,1,1,1) and (1,1,1,1,1)) and 3360.

**Statement 8 (Lemma NH22: twenty-two elements that are not heavy).** *Given: Statements 6 and 7; (F1) in both directions, (F2), Lemma G (i), (ii), (iii), the fact on two elements, (★1), (★2), (D7), Fact E (after the second report, its change 2: the fact on two elements added, which (i′) uses, and (F3) taken out, which is not used directly); Tool 1; Lemma B17 (B5); Lemma C22 (the inclusion; (5), the clause on two levels with 3552; (11), (13), (17), (19)); Lemma A22; Remark D; the table of `tab7.py` (3).* Let B be a multiset of twenty-two elements on an odd modulus that is not heavy. Then **|N′(B)| ≤ 6780** (N22's Lemma N22 (c) has 7998). More exactly:
- (i) If |N_5(B) \ F_0| > 3552, then B = H ∪ {u, u′}, where H, twenty elements, is a class of B modulo 5^(i−1) for some i ≥ 2 and has five classes modulo 5^i with sizes (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2) or (8,4,4,2,2).
- (i′) Whenever B = H ∪ {u, u′} with H a class of B modulo 5^(i−1) of twenty elements that has five classes modulo 5^i with sizes in H20: **N′(B) = (Pure_i(B) \ F_0) ∪ A(B)**, and |N′(B)| ≤ 4100 + 514 = **4614**, 3840 + 514, 3600 + 514, 3584 + 514, 3360 + 514 for the five lists. (4614 is attained: N22's multisets C12; the five numbers are all met in the tests: part 3.)
- (ii) If |N_7(B) \ F_0| > 2796, then B is one full group at a level of 5 with sizes (18,1,1,1,1) or (13,6,1,1,1), N_5(B) \ F_0 = ∅ and |N′(B)| ≤ 3432 + 432 = **3864** (by (B7); changed after the second report, its change 1; as returned: 3898, by Remark D alone).
- (iii) In every other case |N′(B)| ≤ 3552 + 2796 + 330 + 92 + 8 + 2 = 6780. (After the reports: 3552 + 2540 + 432 = 6524 given Statement 13, and 4614 for every B that is not heavy given Statement 14; both the second referee's.)
- (B7) (As returned this stood in a parenthesis as "a by-product of the proof of (ii)"; made a numbered clause with its own "Given" after the second report, its change 1.) *Given: Statement 6; Lemma B17 (B5) (the 3432); Tool 1 with the numbers 350 and 1848 of `tab7.py` (3); (F2).* **For every multiset B of twenty-two elements, heavy or not, |N_7(B) \ F_0| ≤ 3432**, and 3432 is attained (N22 says so of its structure ((16,1^6); 0); part 3). It sharpens N22's Lemma C22 (7), which has 3466 ("Crude for 3466: I do not claim that it is attained"), and the last line of N22's Lemma C22; by the second referee "O23's Proposition R4 also has 3466 per level" and "I found it in no earlier text". So the 3898 of Remark D can be read as 3864. Asserted by `nh22.py` from the run `blocks-28` on (part 3).
(6780 is crude: it adds the largest numbers of the single primes over all multisets left by (i) and (ii). The largest |N′| that I and N22 met for a multiset that is not heavy is 4614. I do not claim that the largest value is 4614. That was the standing as returned; after the reports: the largest value is 4614, Statement 14, the second referee's.)

**Statement 9 (Corollary NH22c: the form in which a row text can take this).** *Given: Statement 8; N22's Lemma N22 (b), (d).* For every multiset B of twenty-two elements on every odd modulus: |N′(B)| ≤ 8206; |N′(B)| > 7714 only if B is one full group (6,4,4,4,4) at a level of 5; **if B is not one full group at a level of 5 with one of the ten lists of five even sizes, |N′(B)| ≤ 6780** (6000 given Statement 10; 4614 given Statement 14, the second referee's, added after the reports); if B is heavy, N22's Lemma N22 (b) has, list by list (written beside their lists after the second report, its change 5; the numbers and their order are N22's): (6,4,4,4,4): 8206; (6,6,4,4,2): 7714; (8,4,4,4,2): 7682; (6,6,6,2,2): 7264; (8,6,4,2,2): 7234; (8,8,2,2,2): 6786; (10,4,4,2,2): 7522; (10,6,2,2,2): 7134; (12,4,2,2,2): 7242; (14,2,2,2,2): 7144, "7128 in place of 7144 given R14a's Fact E16"; each is above 6780.

**Statement 10 (Proposition NH22⁺: 6000 in place of 6780; written second, with less time: Statement 8 does not depend on it).** *Given: Statements 6, 7 and 8 with their proofs; (F1) in both directions, (F2), Lemma G (i), (ii), (iii), (★1), (★2), (D7), Fact E, Fact E14; Tool 1; (8.2), (8.4), (8.6), (8.8) (N of two, four, six, eight elements lies in F_0), Lemma N (ten elements: |N′| ≤ 2), Lemma N12 (twelve: |N′| ≤ 8), as T20 and N22 quote them; Lemma C22 (5) (the list of the structures of the lower level when two levels of 5 have signings); Lemma A22; the table of `tab7.py` (5).* Let B be a multiset of twenty-two elements that is not heavy. Then **|N′(B)| ≤ 6000**. More exactly:
- (iv) Let i be a level of 5 with exactly one full group H, whose five sizes are even and at most 8, with at most eight other elements (|H| ≥ 14), and with some signing outside F_0(B) bad at 5^i. Then **N′(B) = (Pure_i(B) \ F_0) ∪ A(B)** and |N′(B)| ≤ 4100 + 514 = 4614. (Statement 8 (i′) is the case |H| = 20.)
- (v) Let B = H ∪ {u, u′}, H a class of B modulo 5^(i−1) of twenty elements with classes of sizes (10,4,2,2,2) or (12,2,2,2,2) modulo 5^i. Then N′(B) ⊂ (Pure_i(B) \ F_0) ∪ A(B) ∪ T ∪ X, where T is the set of the signings outside F_0 that are bad at some 5^k·m with k > i (at most 192 for (10,4,2,2,2), at most 256 for (12,2,2,2,2)) and X is empty for (10,4,2,2,2) and has at most 4 signings for (12,2,2,2,2) (twelve equal signs t on the class of twelve, −t on the eight other elements of H, opposite signs on u, u′). So |N′(B)| ≤ 3360 + 514 + 192 = **4066** and 3168 + 514 + 256 + 4 = **3942**. (Added after the second report, its change 4: **4066 is attained**, by the multiset of Z_875 of part 3 with one residue modulo 11 for each of its eleven pairs, on Z_9625: the referee's count, and mine with two programs, part 3. For 3942 and 3950 the largest values met are 3936 and 3946; the referee's: 3936 and 3944.)
- (vi) Let level i of 5 have two full groups, (13,1,1,1,1) and (1,1,1,1,1), which are all of B. Then N′(B) ⊂ (Pure_i(B) \ F_0) ∪ A(B) ∪ X with |X| ≤ 4 (one sign v on the four single elements of the first group, −v on its class of thirteen, one sign on the second group), and |N′(B)| ≤ 3432 + 514 + 4 = **3950**.
- (vii) If B is not heavy and |N_5(B) \ F_0| > 2772, then B is as in (iv), (v) or (vi). So in every other case that is not (ii) of Statement 8, |N′(B)| ≤ 2772 + 2796 + 330 + 92 + 8 + 2 = **6000**. (After the reports: 2772 + 2540 + 432 = 5744 given Statement 13, and 4614 given Statement 14; both the second referee's.)
(Still crude, for the same reason as 6780. In the tests the exceptional signings occur: 4 under (12,2,2,2,2), and 2 of the 4 that (vi) allows; 192 and 256 at the higher levels are met; part 3.)

### Statements added after the two referees' reports

(Everything in this section is **ADDED AFTER THE REPORTS**. Each statement is the referee's whose it is named; I checked each argument line by line (part 2, where the referee's words stand with my notes), and programs of mine assert each as far as part 3 says. **Nobody has read them as they stand here.** Statements 1 to 10 keep their main clauses and their own proofs, which need less; what was changed in them after the reports is marked in place and listed in part 8.)

**Statement 11 (twenty elements: the fourth number, the common cofactor, the forms and the sums). ADDED AFTER THE REPORTS: the first referee's (its E1, E2, E3, E4).** *Given: Statements 1, 2, 3 with their proofs; (F1) in both directions, (F2), (F3), Lemma G, (Z), (D7), (★1), (★2), (8.3), (8.4), Tool 1, Lemma F7.* Let A have twenty elements and η ∈ N′(A).
- (R) If a signing ζ of a multiset is bad at p^j·f (p prime, p ∤ f) and level j of p is not live for the multiset, then ζ is bad at f.
- (a) No signing outside F_0(A) is bad at 13^c·7^(l_1)·11^a with all its top levels live. So the second number of Statement 2 (P) for q = 13 never occurs: g(η) is 7^(l_1), 11^a·7^(l_1) or 13^c·7^(l_1), and in Statement 3 (I) the second minimal divisor is 13^c·7^(l_1).
- (b) (Y) If η is bad at p^i·t and at q^j·t, with p ≠ q primes at least 5 that do not divide t, then η is bad at t. (Y2) The same for p^i·t and p^(i′)·t with i < i′.
- (c) Every member of M(η) is one of: 5^k; 7^(l_1)·5^k (k ≥ 0); 11^a·7^(l_1); 11^a·5^k; 13^c·7^(l_1); 13^c·5^k; 17^b·5^k (k ≥ 1 in the three forms q^l·5^k with q ≥ 11). So a minimal divisor has at most two primes.
- (d) If η is bad at q^l·5^k with k ≥ 1, q ∈ {11, 13, 17} and level l of q live, and v is the sign of the single elements of the full group of q, then σ(η) ∈ {−4v, 6v, 16v} for q = 11, {8v, 18v} for q = 13, 12v for q = 17; and (N) at least four classes modulo 5^k, other than the class of the single elements, have a sum of signs other than 0.

**Statement 12 (twenty elements: the pairs of minimal divisors; |Exc(A)| ≤ 26). ADDED AFTER THE REPORTS: the first referee's (its E5 with its Lemma Z).** *Given: Statement 11; Statement 2 (L); Statement 3 (I); Fact E20 (ii) (the numbers 20 and 6).* For every multiset A of twenty elements and every η ∈ N′(A): |M(η)| ≤ 2, and |M(η)| = 2 exactly in three cases: (α) {5^k, 13^c·7^(l_1)}, twenty equal signs; (β) {11^a·5^k, 13^c·7^(l_1)}, σ(η) = ±6; (γ) {13^c·5^k, 11^a·7^(l_1)}, σ(η) = ±18. So every signing of Exc(A) is of the kind 11 or 13 at divisors prime to 15, **|Exc(A)| ≤ 20 + 6 = 26**, and Exc(A) ∩ N_17(A) = ∅. It uses **Lemma Z**: η is not bad at both 7^(l_1)·5^k and q^l·5^(k′) (q ∈ {11, 13}, all levels live, k ≠ k′). **Given this statement:** Statement 3 (II) holds with 26 beside its 120; Statement 4 (3) with 1906 + 26 = **1932** beside its 2026 (so |N′(A)| + |Exc(A)| > 1932 only under (4,4,4,4,4) or (6,4,4,4,2)); Statement 5 with |S| ≤ |N′(A)| + 26 ≤ 1932 outside the lists of H20. The largest |Exc(A)| known is 12 (Statement 3 (IV)), so the largest value lies between 12 and 26. (The referee: "Lemma Z was written last and is the least checked."; I went through it line by line and found no gap. If it fell, what remains proved is, in the referee's words: "|Exc(A)| ≤ 26 for every A with at most one live level of 5, |Exc(A)| ≤ 92 + 26 = 118 always, and every signing of Exc(A) is of type (α), (β), (γ) or has minimal divisors 7^(l_1)·5^k and q^·5^(k′) with k ≠ k′.")

**Statement 13 (twenty-two elements: more than 2540 signings at 7 leave none at 5). ADDED AFTER THE REPORTS: the second referee's (its E1 with its remark (D′)); one step for ((16,1^6); 0) added by me.** *Given: Statement 6 with its table; Statement 8 (ii) and (B7) with their proofs; Tool 1 with the numbers of `tab7.py` (6) for seven, twelve, fifteen and seventeen elements; T20's Lemma A15 and T17's Lemma B17 (B5) ("at most one level"); (8.4); (F1), (F2); Lemma G; Remark D.*
- (D′) Let k be a level of 5 such that no level j < k is live for B, no signing outside F_0 is bad at 5^k, and some class of B modulo 5^k has exactly one element. Then no signing outside F_0 is bad at a power of 5.
- **If |N_7(B) \ F_0| > 2540, then N_5(B) \ F_0 = ∅ and |N′(B)| ≤ 3864.** So 2796 can be read as 2540 in Statement 8 (iii) (6524 beside its 6780) and in Statement 10 (vii) (**5744** beside its 6000: the number that part 7 as returned named and did not prove). And |N_7(B) \ F_0| ≤ 2772 unless the first live level of 7 is one full group ((16,1^6); 0) or ((13,4,1^5); 0): Tool B's 2796 is not attained.

**Statement 14 (twenty-two elements that are not heavy: at most 4614, and 4614 is the largest value). ADDED AFTER THE REPORTS: the second referee's (its Theorem E with its E2, E3, E4, E5).** *Given: Statement 13; Statement 10 (v) for (12,2,2,2,2) and (vi); Statement 8 (B7); (F1) in both directions, (F2), Lemma G, Fact E, (8.2) to (8.8), Lemma N, Lemma N12, Tool 1, Lemma A22; N22's Lemma C22 (the list of the structures of the lower level when two levels of 5 have signings; (11), (13), (17), (19)); the table of `tab7.py` (6).* Let B have twenty-two elements and not be heavy.
- (E2) If a level i of 5 has exactly two full groups, both with odd sizes, which are all of B, and they are not (13,1,1,1,1) with (1,1,1,1,1), then N′(B) = (Pure_i(B) \ F_0) ∪ A(B) and |N′(B)| ≤ 2772 + 514 = 3286.
- (E3) Let i be the lowest level with a signing outside F_0 bad at 5^i, and let level i have exactly one full group H, with even sizes whose largest and least add up to at most 12. Then (a) no level below i is live; (b) N′(B) ⊂ (Pure_i(B) \ F_0) ∪ A(B) ∪ T, T being the set of the signings outside F_0 that are bad at some 5^k·m with k > i; T is empty unless a class modulo 5^i has ten or twelve elements, and |T| ≤ 192, 192, 192, 256 for ((10,4,2^3); 2), ((10,2^4); 4), ((4,2^4); 10), ((2^5); 12). So |N′(B)| ≤ (Tool 1's number) + |T| + 514: at most 4614, 4354, 4114, 4098, 4066, 3874, … . (It holds Statement 10 (iv) and the (10,4,2,2,2) half of (v) as one argument: the second referee's change 7.)
- (E4) If the lowest level with a signing outside F_0 is ((1^5), (11,1^4); 2): N′(B) = (Pure_i(B) \ F_0) ∪ A(B), at most 1848 + 514.
- (E5) If it is ((1^5), (1^5); 12): if the twelve other elements are one class modulo 5^i, the same, at most 1848 + 514; if not, |Pure_i(B) \ F_0| ≤ 1008.
- (Theorem E) **|N′(B)| ≤ 4614; with N22's multisets C12 the largest |N′| of a multiset of twenty-two elements that is not heavy is exactly 4614.** |N′(B)| > 4484 only if the lowest level of 5 with a signing is one full group (4,4,4,4,4) with two other elements.

## 2. The proofs

Throughout: for a prime p, a level j with p^j ∥ d and x a root of unity of order d/p^j, (F1) says that a signing is bad at d exactly if every group at level j of p is flat at x; for d = p^j, x = 1 and "flat" is "p equal sums of signs". A group at a level j′ > j lies in one class modulo p^j.

**Proof of Statement 1 (Fact O13).** Thirteen signs do not add up to 0, so ζ is not bad at 1. By (F2), ζ is bad at some m* | m, m* > 1, all of whose top levels are live for the thirteen elements; by (F3) a prime q with a live level has q − 1 ≤ 12, so the primes of m* are among 7, 11, 13. *m* is a prime power q^l:* q | σ(ζ) by (Z), and σ(ζ) is odd with |σ(ζ)| ≤ 13: ±7, ±11 or ±13. *m* has at least two primes:* let q ∈ {11, 13} be its largest prime, q^l ∥ m*, e″ = m*/q^l > 1 (prime to 3 and to q), x of order e″. By (F1) every group at level l of q is flat at x, and some group G at level l is full (the level is live). q = 13: G is the thirteen elements, with sizes (1^13); by Lemma G (ii) they have one sign: σ(ζ) = ±13. q = 11: G has eleven occupied subclasses among thirteen elements, so G with the number of elements outside it is ((1^11); 2), ((2,1^10); 1), ((3,1^10); 0) or ((2,2,1^9); 0). In each of them G has a single element b_0, with sign v, and every single element of G has the sign v ((★2)). A subclass of two elements of G is excluded by (★2): so ((1^11); 2) or ((3,1^10); 0). ((1^11); 2): the two other elements lie in groups at level l that are not full (two elements do not fill eleven subclasses); by (★1) each occupied subclass U of such a group has ζ|U bad at e″ and |U| ≠ 1; so the two are one subclass with a bad signing, which has opposite signs (the fact on two elements): σ(ζ) = 11v. ((3,1^10); 0): for the subclass T of three, (ζ|T, −v) is a signing of four elements bad at e″ ((★2)), of sum 0 ((8.4)): σ(T) = v and σ(ζ) = 11v. ∎

**Proof of Statement 2 (Fact E20⁺).** *(P).* (R16a's proof of Fact E20 (ii) and of Remark E20′, without the counts.) Let η ∉ F_0(A) be bad at e′ > 1 prime to 15 with its top levels live, q the largest prime of e′, q^l ∥ e′, e″ = e′/q^l (its primes are at least 7 and below q), x of order e″. By (F3) q ≤ 19. By (F1) every group at level l of q is flat at x; level l is live.

*q = 19.* A full group at level l has nineteen occupied subclasses among twenty elements: (2,1^18), excluded by (★2) (a subclass of two beside a single element), or (1^19) with one element outside, which is a subclass of one element in a group that is not full, excluded by (★1). So q ≠ 19.

*q = 17.* There is one full group G (two need 34 elements), and it has a single element b_0, with sign v (seventeen subclasses of at least two need 34). The R = 20 − |G| ≤ 3 other elements lie in groups that are not full, in subclasses U with |U| ≠ 1, 3 ((★1)): R ∈ {0, 2}. |G| = 18: (2,1^16), excluded by (★2). |G| = 20: (4,1^16), (3,2,1^15) or (2,2,2,1^14); the last two have a subclass of two ((★2)); in (4,1^16), for the subclass T of four, (η|T, −v) is a signing of five elements bad at e″ ((★2)), against (D7) (five signs do not add up to 0). So q ≠ 17.

*q = 7.* e′ = 7^l with l live; by Fact E20 (i) no level of 7 below l is live: l = l_1. By (Z), 7 | σ(η), and σ(η) is even, not 0, at most 20 in absolute value: ±14.

*q = 11.* e′ = 11^l·7^m. l is the one live level a of 11. m = 0 is impossible by (Z) (11 | σ(η), even, not 0, |σ(η)| ≤ 20). So m ≥ 1, level m of 7 is live (a top level of e′), and m = l_1 by Fact E20 (i): e′ = 11^a·7^(l_1). There is one full group G at level a (two need 22), with a single element b_0, sign v (eleven subclasses of at least two need 22); every single element of G has the sign v ((★2)). R = 20 − |G| ≤ 9 elements lie outside G, in subclasses U of groups that are not full; η|U is bad at e″ = 7^m and |U| ≠ 1, 3 ((★1)); by (D7) for |U| ≤ 7: |U| is even and σ(U) = 0, or |U| = 7 with seven equal signs (so |U| ≠ 5); |U| = 8: σ(U) = 0 (Fact E); |U| = 9: σ(U) = ±7 ((O⁺)). So the sizes of the outside subclasses are among 2, 4, 6, 7, 8, 9, and: R is even and the outside elements add up to 0; or R ∈ {7, 9} (as 7, or 9, or 7 + 2) and they add up to ±7. A subclass T of G with r ≥ 2 elements has r ≤ 20 − 10 = 10, and ζ_T = (η|T, −v) is a signing of the r + 1 elements T ∪ {b_0} bad at 7^m ((★2)): r ≠ 2; r ≠ 4 ((D7): five signs); r = 3, 5: σ(ζ_T) = 0 ((D7)), so σ(T) = v; r = 7, 9: σ(ζ_T) = 0 (Fact E: eight, ten elements), so σ(T) = v; r = 6: seven equal signs ((D7)): σ(T) = −6v; r = 8: σ(ζ_T) = ±7 ((O⁺), nine elements): σ(T) = 8v or −6v; r = 10: σ(ζ_T) = ±7 ((O⁺), eleven elements at a power of 7): σ(T) = 8v or −6v. So every subclass of G of odd size (the single elements included) has sum v, and every subclass of even size (6, 8 or 10 elements) has sum 8v or −6v. If no subclass of G has even size: |G| is odd (eleven odd sizes), so R is odd, R ∈ {7, 9}, and σ(η) = 11v ± 7: 18v or 4v. If some subclass has even size: |G| ≥ 6 + 10 = 16, so R ≤ 4 is even with outside sum 0, |G| is even, an even number of the eleven sizes are odd, so the number of even sizes is odd, and it is 1 (three need 18 + 8 = 26 elements): σ(η) = 10v + 8v or 10v − 6v. So σ(η) ∈ {±4, ±18}.

*q = 13.* l is the one live level c of 13; the primes of e″ are among 7, 11. e″ = 1 is impossible by (Z) (13 | σ(η), even, not 0, |σ(η)| ≤ 20). One full group G (two need 26), with a single element b_0, sign v (thirteen subclasses of at least two need 26); the single elements of G have the sign v. R = 20 − |G| ≤ 7; an outside subclass U has |U| ≠ 1, 3 ((★1)) and, by (D7) (|U| ≤ 7): |U| even with σ(U) = 0, or |U| = 7 with seven equal signs, U one full group (1^7) at a level j of 7 with 7^j | e″. So R is even with outside sum 0, or R = 7, one subclass, sum ±7, and then 7 | e″. A subclass T of G with r ≥ 2 elements has r ≤ 20 − 12 = 8; ζ_T = (η|T, −v) is bad at e″ ((★2)): r ≠ 2; r ≠ 4 ((D7)); r = 3, 5: σ(T) = v ((D7)); r = 7: σ(T) = v (Fact E, eight elements); r = 6: seven equal signs, σ(T) = −6v, and T ∪ {b_0} is one full group (1^7) at a level j of 7 with 7^j | e″ ((D7)); r = 8: σ(ζ_T) = ±7 ((O⁺), nine elements), σ(T) = 8v or −6v, and 7 | e″: ζ_T is not bad at 1 (nine signs), so by (F2) it is bad at some m* > 1 dividing e″ with its top levels live for the nine elements; 11 has no live level for nine elements ((F3)); so m* is a power of 7. If no subclass of G has even size: |G| is odd, R is odd, R = 7, G = (1^13), σ(η) = 13v ± 7: 20v or 6v, and 7 | e″. If some subclass has even size: |G| ≥ 6 + 12 = 18, R ≤ 2 is even with outside sum 0, |G| is even, an even number of the thirteen sizes are odd, so the number of even sizes is odd, and it is 1 (three need 18 + 10 = 28): σ(η) = 12v + 8v or 12v − 6v: 20v or 6v, and 7 | e″ (the subclass of six or of eight). So σ(η) ∈ {±6, ±20} and 7 | e″. The exponent of 7 in e′ is a live level (a top level of e′), so it is l_1 by Fact E20 (i); the exponent of 11 in e′ is 0 or a live level of 11, that is a. So e′ = 13^c·7^(l_1) or 13^c·7^(l_1)·11^a.

The three sets of sums, {±14}, {±4, ±18}, {±6, ±20}, are pairwise disjoint: "exactly one".

*(L).* Let D_15 be the set of the divisors e > 1 prime to 15 at which η is bad; 1 is not such a divisor (σ(η) ≠ 0), and D_15 is not empty by hypothesis. Let e′ be a member of D_15 that is minimal under divisibility. Its top levels are live: if for a prime q with q^j ∥ e′ the level j were not live, η would be bad at e′/q by (F2), and e′/q is prime to 15 and is not 1: a smaller member of D_15. So (P) applies to e′. By the sums all minimal members of D_15 have the same largest prime q. For q = 7 and for q = 11 (P) leaves one number; for q = 13 it leaves two, one of which divides the other, so at most one of them is minimal. So D_15 has exactly one minimal member g(η), and every member of D_15, being a multiple of a minimal member, is a multiple of g(η). ∎

**Proof of Statement 3 (Lemma U20).** Let M = M(η). D(η) is not empty and 1 ∉ D(η). The members of M have their top levels live (Setting). A member of M that is prime to 15 is a minimal member of the set D_15 of Statement 2 (L) (a divisor of it in D(η) is prime to 15), so it is g(η): **M has at most one member prime to 15, and it is g(η).**

*(I).* (R16a's proof of Lemma U18 (I), with the cases that twenty elements add.) By (Z), σ(η) is divisible by 5, even, not 0, |σ(η)| ≤ 20: ±10 or ±20. 5^k ∈ M (a proper divisor of 5^k in D(η) would be a smaller power of 5). Let e_2 ∈ M, e_2 ≠ 5^k, k_2 = v_5(e_2), e_2 = 5^(k_2)·m with m prime to 15. k_2 ≥ k is impossible (5^k would divide e_2 properly, or e_2 = 5^k). *k_2 = 0:* e_2 = g(η), and by Statement 2 σ(η) ∈ {±14, ±4, ±18, ±6, ±20}; with σ(η) ∈ {±10, ±20}: σ(η) = ±20, twenty equal signs, and g(η) is of the kind 13. *0 < k_2 < k is impossible:* then m > 1 (5^(k_2) is not in D(η), by the choice of k), and level k_2 of 5 is live (a top level of e_2). I show that η is bad at 5^(k_2), against the choice of k. (a) η is bad at 5^k, so by (F1) with x = 1 every group at level k has five equal sums and a total divisible by 5; a class K modulo 5^(k_2) is a union of groups at level k (classes modulo 5^(k−1), and k − 1 ≥ k_2), so **σ(K) is divisible by 5**; and |K| ≠ 1 (a single element would be alone in its group at level k, with sums (±1, 0, 0, 0, 0)). (b) By (F1) (p = 5, level k_2, a root x of order m) every group at level k_2 is flat at x. Let H be a full group at level k_2; its five classes have at least two elements each by (a), so any two of them, K_a and K_b, have at most 20 − 6 = 14 elements together, and ζ = (η|K_a, −η|K_b) is a signing of K_a ∪ K_b bad at m (Lemma G (i)) whose sum σ(K_a) − σ(K_b) is divisible by 5. Let r = |K_a| + |K_b|. r even, r ≤ 12: the sum is 0 (Fact E). r = 14: the sum is 0 or ±14 (Fact E14), and ±14 is not divisible by 5: 0. r odd, r ≤ 11: the sum is ±7 or ±11 ((O⁺)); r = 13: ±7, ±11 or ±13 (Statement 1); none is divisible by 5: impossible. So H has five equal sums. An element outside the full groups of level k_2 lies in a subclass U of a group that is not full; U is a class modulo 5^(k_2), so 5 | σ(U); |U| ≤ 20 − 10 = 10 (some group at level k_2 is full, with at least ten elements); η|U is bad at m ((★1) with the prime 5); for |U| even σ(U) = 0 (Fact E); for |U| odd, at most 9, σ(U) = ±7 ((O⁺)), not divisible by 5: impossible. So every group at level k_2 has five equal sums, and η is bad at 5^(k_2) by (F1) (the converse, x = 1). Hence M ⊂ {5^k, g(η)}, and g(η) ∈ M only if η has twenty equal signs. If η has twenty equal signs and is bad at some e prime to 15, then g(η) ∈ D(η), no power of 5 divides g(η), and a proper divisor of g(η) in D(η) would be prime to 15: g(η) ∈ M.

*(II).* The primes of the members of M are among 5, 7, 11, 13, 17: they have live levels, so they are at most 19 ((F3)), and a member with the prime 19 would have all its top levels live and largest prime 19, so that η ∈ N_19(A) = ∅ (Lemma C20). Let no member of M have a prime q ≥ 11: the primes are among 5, 7. If η is bad at a power of 5: by (I), M = {5^k} or M = {5^k, g(η)} with 13 | g(η): the second is excluded. Otherwise no member of M is a power of 5, so every e ∈ M is 7^j·5^(k′) with j ≥ 1, k′ ≥ 0 and level j of 7 live; by Lemma F7, j = l_1: the members are numbers 7^(l_1)·5^(k′), which divide one another: |M| = 1. Hence, if |M| ≥ 2, some e ∈ M has a prime q ≥ 11; its largest prime is 11, 13 or 17 and its top levels are live, so η ∈ N_11(A) ∪ N_13(A) ∪ N_17(A), and these sets have at most 92, 26, 2 signings (Lemma C20 (11), (13), (17)).

*(III).* (The two steps of R16a's proofs of Lemma U18 (III) and Lemma N20h.) Let A be one full group at level i of 5 with sizes s ∈ H20 and classes c_1, …, c_5, η ∈ N′(A), e ∈ M and k′ = v_5(e). If k′ ≥ 1, level k′ is live, so k′ ≥ i (A lies in one class modulo 5^(i−1), so below level i no group has two occupied subclasses). *k′ > i is impossible:* a full group G′ at level k′ lies in one class c_t, so |c_t| ∈ {6, 8} (none for (4,4,4,4,4)). Write e = 5^(k′)·e″; all groups at level k′ are flat at a root of order e″, which is prime to 15. The elements of c_t outside G′ lie in groups at level k′ inside c_t that are not full (a second full group needs five more elements, ten in all), in subclasses U with |U| ≠ 1, 3 ((★1)); they number |c_t| − |G′| ≤ 3: 0 or 2. So |G′| is 6 or 8, with five occupied subclasses: (2,1,1,1,1), (4,1,1,1,1), (3,2,1,1,1) or (2,2,2,1,1), each with a single element b_0 (sign v) and a subclass T of two or of four elements. Two: excluded by (★2). Four: (η|T, −v) is a signing of five elements bad at e″, against (D7). *k′ = i:* write e = 5^i·m, m prime to 15; A is the one group at level i, and it is flat at a root of order m. For (4,4,4,4,4), two classes D, D′ give a signing (η|D, −η|D′) of eight elements bad at m: σ(D) = σ(D′) (Fact E; for m = 1 by definition). The four other lists have a class Q of two, and for every other class D (at most eight elements), (η|D, −η|Q) is a signing of at most ten elements bad at m: σ(D) = σ(Q). So η has five equal sums and is bad at 5^i ((F1), the converse, x = 1); 5^i divides e, and e is minimal: e = 5^i. *k′ = 0:* e = g(η). So M ⊂ {5^i, g(η)}. If |M| = 2, η is bad at 5^i and at g(η): by (I) η has twenty equal signs; five equal sums 4 or −4 need five classes of at least four elements: the list (4,4,4,4,4). Conversely, under (4,4,4,4,4) the signing with twenty equal signs is bad at 5^i, and if it is bad at some e prime to 15, M = {5^i, g(η)} by (I); the same for its negative. (For the four lists with a class of two this can also be read off the sums: five equal sums are ±2, so σ(η) = ±10, which is no sum of Statement 2.)

*(IV).* Part 3. ∎

**Proof of Statement 4 (Corollary U20c).** (1) By Statement 3 (III), Exc(A) is empty or the set of the two signings with twenty equal signs. By Lemma N20h, N′(A) ⊂ (Pure_i(A) \ F_0) ∪ E(A), |Pure_i(A) \ F_0| = 2050 and |N′(A)| ≤ 2178. If Exc(A) ≠ ∅, the signing with twenty equal signs is bad at g of the kind 13 (Statement 3 (I)), so a signing of E(A) with largest prime 13 exists; by Fact E20 (ii) no signing outside F_0 is bad at a power of 7, and E(A) has at most 20 + 6 signings (every signing of E(A) is bad at some e′ > 1 prime to 15 with its top levels live, of largest prime 7, 11 or 13; the first kind is then empty); the two signings with twenty equal signs lie in both Pure_i(A) and E(A); so |N′(A)| ≤ 2050 + 26 − 2 = 2074 and |N′(A)| + |Exc(A)| ≤ 2076. (2) Statement 3 (III) and Lemma N20h. (3) If A is one full group (10,4,2,2,2) or (12,2,2,2,2) at a level of 5, |N′(A)| ≤ 1904, 1842 (Lemma N20 (b); added after the first report, its change 4: that lemma is stated under "|N_5(B) \ F_0(B)| > 1024", and the two hypotheses agree because Tool 1's 1680 and 1584 for these two lists are exact, as T20 says in Lemma C20 (5); T20's Remark R2 has 1840 for (12,2,2,2,2), and 1842 is valid); if A is not one full group with one of the seven heavy lists, |N′(A)| ≤ 1906 (Remark R1); and |Exc(A)| ≤ 120 (Statement 3 (II)): at most 2026. The last sentence (changed after the first report, its change 1, in its words; as returned it had the false "2076, 1928, 1920, 1808, 2026 are at most 2048"): the numbers of (2) and (3), 2048, 1928, 1920, 1808, 2026, are at most 2048; 1928, 1920, 1808 are at most 2026; the 2076 of (1) belongs to (4,4,4,4,4). ∎

**On Statement 5 (Remark S).** R16a's proof of Lemma I20 (a): "Let ε_1 ≠ ε_2 in S have the same η. … They agree on C ∪ P and have the same τ; τ = ±2 would fix both signs of P′; so τ = 0, both pairs have opposite signs, and ε_2 = −ε_1 on P′"; and its end: "So η ∈ Exc(A). Hence |S| ≤ |N′(A)| + |Exc(A)|". With τ = σ(P) = 0, η = (ε|C, −ε|P) has opposite signs on P, so η does not have twenty equal signs. So the number of η with two signings of S is at most |Exc(A)| less the signings with twenty equal signs that it holds, and |S| ≤ |N′(A)| + that number. Under a list of H20, Exc(A) has no other signing (Statement 3 (III)): η is injective on S. The numbers: Statement 4 ((1): 2178 − 0, or 2074 + 0; (2); (3)). I have not written Lemma I20 (a) out for twenty-two elements; the remark is conditional on it. ∎

**Proof of Statement 6 (Fact L7).** (N22's proof of Lemma C22 (7), the case of a full group with a single element.) If no full group at level l has a single element: Lemma C22 (7). Let G be a full group at level l with a single element. A signing of N_7(B) is bad at some 7^(l′)·5^k with l′ a live level of 7 and k ≥ 0. By Lemma F22 a signing bad at such a divisor with l′ > l exists only if B is one full group (10,2^6) or (7,5,2^5) at level l, which has no single element: so l′ = l. Tool B with q = 7, 𝒟 = the powers of 5 (1 included) and the numbers n(r), ω(u) of the "Given" (valid for 𝒟 by the sources that N22 names: (8.3), (8.4), (8.5), (8.6), Lemma A7, (8.8), Lemma A9, Lemma N, Lemma A11, Lemma N12, Lemma A13, Lemma N14, Lemma A15, Lemma N16 (e), Lemma B17 (B5)): the signings bad at 7^l·5^k for some k ≥ 0 number at most 2·∏_(r_t ≥ 2) n(r_t)·W(R), W(R) being the largest product over the ways to distribute the R other elements over subclasses of groups that are not full (factor ω) and further full groups (factor 2·∏ n(r_t) for one with a single element). A further full group G′ without a single element has at least fourteen elements, so G has at most eight: G = (2,1^6), whose number is 0 (n(2) = 0), or G = (1^7); then the fifteen others are G′ = (2^7) and one element, which is a subclass of one element of a group that is not full (no signing, Lemma G (iii)), or G′ = (3,2^6): there (N22's lines) "with P a subclass of two and T the subclass of three, (ε|T, −ε|P) is a signing of five elements bad at 5^k, with five equal signs ((8.5)), and every other subclass of two has the sum of P ((8.4)): 2 patterns, so at most 2·2 = 4 signings", below the number 1848 that the table has for ((1^7); 15). So in every case the number of signings is at most the number that `tab7.py` (1) computes for the structure (sizes of G; R), with W(R) the largest product over subclasses of groups that are not full and further full groups with a single element; the program goes through all 498 structures and asserts: 3466 at ((13,4,1^5); 0), 3432 at ((16,1^6); 0), at most 2796 elsewhere. ∎

**Proof of Statement 7 (Fact L5).** Tool 1 gives, for a level i with full groups G_1, …, G_k (sizes of one parity each) and R other elements, at most Σ over (s_1, …, s_k) with Σ s_j ≠ 0 of ∏_j ∏_t C(r_(j,t), (r_(j,t) + s_j)/2), times Z(R), signings outside F_0 bad at 5^i, and none if some full group has sizes of both parities or R is odd. `tab7.py` (2) computes this number for all 197 structures of twenty-two elements with full groups of one parity each and asserts that it is above 3552 exactly for the fourteen structures named. ∎

**Proof of Statement 8 (Lemma NH22).** By Lemma C22, N′(B) is contained in the union of the N_q(B) \ F_0, q ∈ {5, 7, 11, 13, 17, 19}, and |N_11(B) \ F_0| ≤ 330, |N_13(B)| ≤ 92, |N_17(B)| ≤ 8, |N_19(B)| ≤ 2.

*(i).* Let B be not heavy and |N_5(B) \ F_0| > 3552. N_5(B) is the union of the Pure_k(B) over the live levels k of 5. If two levels had signings outside F_0 bad at their powers, |N_5(B) \ F_0| ≤ 3552 (Lemma C22 (5), B not heavy). So one level i has them all, N_5(B) \ F_0 = Pure_i(B) \ F_0, and Tool 1's number for the structure of level i is above 3552. By Statement 7 that structure is one full group that is all of B with a heavy list, which is excluded (B would be heavy), or one full group H with sizes (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2) or (8,4,4,2,2) and two other elements u, u′. H is a group at level i: a class of B modulo 5^(i−1); it has twenty elements, so i ≥ 2.

*(i′).* Let B = H ∪ {u, u′}, H a class of B modulo 5^(i−1) with twenty elements and five classes c_1, …, c_5 modulo 5^i with sizes s ∈ H20. *The live levels of 5.* For k < i: H lies in one class modulo 5^k, so B meets at most three classes modulo 5^k: level k is not live. Level i is live. For k > i: a full group at level k lies in one class of B modulo 5^i and has at least five elements; the classes of B modulo 5^i are c_1, …, c_5 and the classes of u and u′, which are not among the c_t (u, u′ are not in the class H modulo 5^(i−1)); so the full group lies in a class c_t of six or eight elements. Now let ε ∈ N′(B). By (F2) it is bad at some e′ > 1 prime to 3 with all its top levels live; write e′ = 5^k·m, m prime to 15. *k = 0:* ε ∈ A(B). *k > i is impossible:* the argument of the proof of Statement 3 (III), "k′ > i is impossible", word for word (it uses only that the full group at level k lies in a class c_t of six or eight elements, that the groups at level k inside c_t are flat at a root of order m, prime to 15, and (★1), (★2), (D7)). *k = i:* every group at level i is flat at a root x of order m. For H: under (4,4,4,4,4) two classes D, D′ give a signing (ε|D, −ε|D′) of eight elements bad at m, of sum 0 (Fact E; for m = 1 by definition); under the four other lists every class D (at most eight elements) and the class Q of two give a signing of at most ten elements bad at m, of sum 0. So H has five equal sums. A group at level i that holds u or u′ has at most two elements and is not full, so it has an empty subclass, all its slices are 0, and for each occupied subclass U of it ε|U is bad at m (Lemma G (iii)); |U| = 1 is impossible; so {u, u′} is one subclass, and it has sum 0 (the fact on two elements). So every group at level i has five equal sums, and ε is bad at 5^i ((F1), the converse, x = 1): ε ∈ Pure_i(B) \ F_0. Hence N′(B) ⊂ (Pure_i(B) \ F_0) ∪ A(B); the other inclusion is clear. By Tool 1, |Pure_i(B) \ F_0| ≤ 2050·Z(2), 1920·Z(2), 1800·Z(2), 1792·Z(2), 1680·Z(2) = 4100, 3840, 3600, 3584, 3360 for the five lists, and |A(B)| ≤ 514 (Lemma A22).

*(ii).* (T20's proof of Remark R1, for twenty-two.) Let |N_7(B) \ F_0| > 2796 and l the first live level of 7. By Statement 6 some full group at level l has a single element (otherwise at most 1458), and the structure of every such group is ((16,1^6); 0) or ((13,4,1^5); 0): level l is one full group G that is all of B. Every ε ∈ N_7(B) \ F_0 is bad at some 7^l·5^k; by (F1) (p = 7, a root x of order 5^k) G is flat at x, so the single elements have one sign v and are congruent modulo 5^k (Lemma G (ii)), and for a subclass T with at least two elements and a single element b_0, (ε|T, −v) is a signing of T ∪ {b_0} bad at 5^k (Lemma G (i)).

*((16,1^6); 0), with the class T of sixteen and a single element b_0.* ε ↦ ζ(ε) = (ε|T, −ε(b_0)) maps N_7(B) \ F_0 into P5(A), A = T ∪ {b_0} (seventeen elements), and it is injective (the five other single elements have the sign ε(b_0)). So |P5(A)| > 2796 > 2772; for seventeen elements P5(A) = N_5(A) (a signing of seventeen elements is not bad at 1, and by (F2) a signing bad at a power of 5 is bad at 5^j for a live level j). By Lemma B17 (B5), some level k_0 of 5 has the structure ((13,1,1,1,1); 0) for A, that is, A is one full group (13,1,1,1,1) at level k_0. No signing of A is bad at 5^k for a k ≠ k_0 (this is in (B5), "at most one level"; directly: for k > k_0 an element that is alone in its class modulo 5^(k_0) is alone in its group at level k, which has the sums (±1, 0, 0, 0, 0); for k < k_0, A lies in one class modulo 5^k, a group with one occupied subclass, whose sum is not 0 for seventeen signs). So every ε ∈ N_7(B) \ F_0 is bad at 7^l·5^k for k = k_0 only, and the five other single elements of G are congruent to b_0 modulo 5^(k_0). So B lies in one class modulo 5^(k_0 − 1), and its classes modulo 5^(k_0) are those of A with five elements added to the class of b_0: (18,1,1,1,1) if b_0 is in the class of thirteen of A, (13,6,1,1,1) if b_0 is one of the four single elements of A.

*((13,4,1^5); 0), with the classes T_13, T_4 and the single elements b_0, …, b_4.* Let ε ∈ N_7(B) \ F_0 be bad at 7^l·5^k. (ε|T_4, −v) is a signing of the five elements F = T_4 ∪ {b_0} bad at 5^k. Five signs do not add up to 0; so k ≥ 1, and by (F1) with x = 1 every group of F at level k has five equal sums; a group that is not full has an empty subclass and so all sums 0; so some group of F at level k is full: the five elements of F lie in one class modulo 5^(k−1) and in five classes modulo 5^k. This fixes k: let k_1 be this one level. In a full group (1^5) with five equal sums the five signs are equal: ε = −v on T_4. So every ε ∈ N_7(B) \ F_0 is bad at 7^l·5^(k_1), has ε|T_4 = −v, and is determined by (ε|T_13, −v), a signing of the fourteen elements A′ = T_13 ∪ {b_0} bad at 5^(k_1). So A′ has more than 2796 signings bad at this one power 5^(k_1) (sum 0 included). If a group of A′ at level k_1 is full, Tool 1 allows at most 350 such signings; if none is full and A′ meets at least two classes modulo 5^(k_1), every group has sums 0, the classes have even sizes with sum 0 each, and there are at most Z(12)·Z(2) = 1848 (`tab7.py` (3) asserts both numbers). So A′ lies in one class modulo 5^(k_1). The single elements are congruent to b_0 modulo 5^(k_1), and the four elements of T_4 lie in the four other classes modulo 5^(k_1) of the class of b_0 modulo 5^(k_1 − 1). So B is one full group at level k_1 of 5 with sizes (18,1,1,1,1).

*(B7).* (As returned: "The by-product".) In the case ((16,1^6); 0), |N_7(B) \ F_0| ≤ |P5(A)| ≤ 3432 (Lemma B17 (B5)); in the case ((13,4,1^5); 0) it is at most the number of the signings of A′ bad at 5^(k_1), which is C(14,7) = 3432 when A′ lies in one class modulo 5^(k_1) and at most 1848 otherwise; every other structure has at most 2796 (Statement 6). So |N_7(B) \ F_0| ≤ 3432 for every B.

*In both cases* B lies in one class modulo 5^(k−1) and has five classes modulo 5^k, one of them (four of them) with exactly one element, for k = k_0 or k_1: by Remark D, N_5(B) \ F_0 = ∅ and |N′(B)| ≤ 3898; with (B7) in the place of the 3466 of Lemma C22 (7): |N′(B)| ≤ 3432 + 330 + 92 + 8 + 2 = 3864. (B is not heavy; so (ii) holds for every B.)

*(iii).* Let B be not heavy, with |N_5(B) \ F_0| ≤ 3552 and |N_7(B) \ F_0| ≤ 2796: 3552 + 2796 + 330 + 92 + 8 + 2 = 6780.

*The bound.* A multiset B that is not heavy falls under (i), and then under (i′) with at most 4614; or under (ii) with at most 3898; or under (iii) with at most 6780. ∎

**Proof of Statement 9.** N22's Lemma N22 (b), (d) for the heavy lists; Statement 8 for the others; 6780 is below the ten numbers. ∎

**Proof of Statement 10 (Proposition NH22⁺).** B is not heavy throughout.

*(iv).* Let ε_0 ∉ F_0 be bad at 5^i. By (F1) with x = 1 every group at level i has five equal sums under ε_0; a group that is not full has an empty subclass, so its sums are 0 and its occupied subclasses have even size. So the R = 22 − |H| ≤ 8 elements outside H lie in classes U modulo 5^i of even size: at most four classes, each of at most eight elements. R ≥ 2 (for R = 0, B would be one full group with five even sizes: heavy); so the sizes of H are five even numbers of at most 8 with sum at most 20: H is (4,4,4,4,4) or has a class Q of two elements. *The live levels of 5.* k < i: H lies in one class modulo 5^k and the other elements in at most four classes modulo 5^k; a full group at level k needs five classes modulo 5^k inside one class modulo 5^(k−1): the class of H and four others, which are then four classes U of exactly two elements (R = 8); then all of B is that group, with sizes (14,2,2,2,2), and B is heavy. So no level k < i is live. k > i: a full group at level k lies in one class of B modulo 5^i and has at least five elements: a class of H or a class U, of six or eight elements. Now let ε ∈ N′(B); by (F2) it is bad at some e′ = 5^k·m > 1 with its top levels live, m prime to 15. k = 0: ε ∈ A(B). k > i is impossible: the argument of the proof of Statement 3 (III), "k′ > i is impossible" (a full group inside a class of six or eight elements). k = i: every group at level i is flat at a root of order m. H has five equal sums (as in Statement 8 (i′): Fact E for eight elements under (4,4,4,4,4), for at most ten elements with the class Q of two otherwise). In a group that is not full every occupied subclass U has ε|U bad at m (Lemma G (iii)), and U has an even number of at most eight elements: σ(U) = 0 (Fact E; for m = 1 by definition). So ε is bad at 5^i ((F1), the converse, x = 1). Hence N′(B) ⊂ (Pure_i(B) \ F_0) ∪ A(B); the other inclusion is clear. Tool 1's number for a structure of this kind is at most 4100 (`tab7.py` (5)), and |A(B)| ≤ 514 (Lemma A22).

*(v).* Let c_1 (ten or twelve elements), c_2, …, c_5 be the classes of H modulo 5^i. No level k < i of 5 is live (as in Statement 8 (i′): B meets at most three classes modulo 5^k). Let ε ∈ N′(B) be bad at e′ = 5^k·m > 1 with its top levels live, m prime to 15. *k = 0:* ε ∈ A(B). *k = i:* every group at level i is flat at a root of order m; as in Statement 8 (i′), {u, u′} is one subclass with sum 0. For (10,4,2,2,2): with a class Q of two, every other class D (at most ten elements) gives a signing (ε|D, −ε|Q) of at most twelve elements bad at m, of sum 0 (Fact E): five equal sums, ε ∈ Pure_i(B). For (12,2,2,2,2): two classes of two have equal sums (Fact E, four elements); for the class D = c_1 of twelve and a class Q of two, (ε|D, −ε|Q) is a signing of fourteen elements bad at m: of sum 0, and then H has five equal sums and ε ∈ Pure_i(B); or with fourteen equal signs (Fact E14): ε = t on D and −t on Q, and, the classes of two having equal sums, −t on all eight elements of c_2, …, c_5; with the two patterns of sum 0 on {u, u′} and t = ±1 these are at most 4 signings: the set X. *k > i* (for any k > i and any m prime to 15, live or not): every group at level k lies in one class c of B modulo 5^i, so by (F1) for the multiset c the signing ε|c of c is bad at 5^k·m: ε|c ∈ N(c) for every class c of B modulo 5^i. A class of one element has no bad signing: so {u, u′} is one class. On the classes of two and of four elements N lies in F_0 ((8.2), (8.4)): their sums are 0. σ(ε) ≠ 0, so ε|c_1 ∈ N′(c_1): at most 2 patterns for ten elements (Lemma N), at most 8 for twelve (Lemma N12). So T has at most 2·Z(4)·2^3·2 = 192 signings for (10,4,2,2,2) and at most 8·2^4·2 = 256 for (12,2,2,2,2). Tool 1 gives |Pure_i(B) \ F_0| ≤ 3360, 3168 (the structures ((10,4,2,2,2); 2), ((12,2,2,2,2); 2)).

*(vi).* Let G_1 = (13,1,1,1,1) and G_2 = (1,1,1,1,1) be the two groups at level i; they are two classes modulo 5^(i−1). For k < i, B meets at most two classes modulo 5^k: level k is not live. If ε were bad at some 5^k·m with k > i, every group at level k would be flat at a root of order m; an element that is alone in its class modulo 5^i (there are nine) is a group of one element at level k, which is not flat (Lemma G (iii)). So a signing ε ∈ N′(B) is bad at some e′ = 5^k·m > 1 with its top levels live and k ∈ {0, i}. k = 0: ε ∈ A(B). k = i: G_2 is flat at a root x of order m: its five elements have one sign (Lemma G (ii)), five equal sums. G_1 is flat: its four single elements have one sign v, and for the class D of thirteen and a single element b, (ε|D, −v) is a signing of the fourteen elements D ∪ {b} bad at m (Lemma G (i)): of sum 0, so σ(D) = v, G_1 has five equal sums and ε is bad at 5^i; or with fourteen equal signs (Fact E14): ε = −v on D; with v = ±1 and the sign of G_2 these are at most 4 signings: X. Tool 1 gives |Pure_i(B) \ F_0| ≤ 3432.

*(vii).* Let |N_5(B) \ F_0| > 2772, and let i be the lowest level with a signing outside F_0 bad at 5^i. *Two levels have such signings:* by Lemma C22 (5) level i is one of the structures listed there. The four heavy ones are excluded. "A full group (12,2,2,2,2) and a class of two" and "a full group (10,4,2,2,2) and a class of two": the full group is a class H of B modulo 5^(i−1) with twenty elements: (v). For the others the signings of N_5(B) \ F_0 are bad at 5^i, at most Tool 1's number of level i, or at 5^(i″) for some i″ > i, and then, by (F1) for each class c modulo 5^i as in (v), their restriction to every class c lies in N(c); the classes of at most eight elements have sum 0 ((8.2), (8.4), (8.6), (8.8)), so the class of ten or twelve carries a signing of N′, at most 2 or 8 patterns: "a full group (10,2,2,2,2) and four further elements": 2520 + 2·2^4·6 = 2712; "a full group (2,2,2,2,2), a class of ten and a class of two": 1848 + 2·2^5·2 = 1976; "a full group (2,2,2,2,2) and a class of twelve": 1848 + 8·2^5 = 2104; "a full group (4,2,2,2,2) and a class of ten": 2016 + 2·6·2^4 = 2208 (`tab7.py` (5) forms these sums; they are N22's, from the table in its proof): all at most 2772. *One level:* N_5(B) \ F_0 = Pure_i(B) \ F_0 and Tool 1's number of the structure of level i is above 2772; by `tab7.py` (5) the structure is heavy (excluded), or one full group of five even sizes of at most 8 with at most eight other elements ((iv) applies: some signing outside F_0 is bad at 5^i), or ((10,4,2,2,2); 2) or ((12,2,2,2,2); 2) ((v)), or the two full groups (13,1,1,1,1), (1,1,1,1,1) ((vi)). *The bound.* (iv): at most 4614; (v): at most 4066; (vi): at most 3950; Statement 8 (ii): at most 3898; in every other case |N_5(B) \ F_0| ≤ 2772 and |N_7(B) \ F_0| ≤ 2796, and with Lemma C22 (11), (13), (17), (19): 2772 + 2796 + 432 = 6000. ∎

### Proofs of what was added after the reports

(Each argument is the referee's named in the statement. It stands below in the referee's own words, copied from its report by a shell command (the quoted lines), and before it what I checked, line by line, and where I added a step. Read by nobody.)

**Proof of Statement 11 and of Statement 12** (the first referee's section 5, quoted below; in it "E1" to "E5" are Statement 11 (a), (b), (c), (d) and Statement 12). What I checked:
- (R): (F1) for p at level j with a root x of order f: every group is flat; a group that is not full has an empty subclass, so all its slices are 0, and the sum of all slices is the value at x.
- (a): in the four structures of q = 13 of the proof of Statement 2 the full group has at least eleven single elements ((1^13); (6,1^12) and (8,1^12); (6,3,1^11)), all congruent modulo e″ and so modulo 11^a; the at most nine other elements lie in derived multisets of at most nine elements, for which 11 has no live level ((F3)); by (R) every class modulo 11^a of a derived multiset carries a signing bad at 7^(l_1) and so has at least two elements. So A meets at most 1 + 4 classes modulo 11^a (the referee counts 1 + 5), and eleven are needed.
- (b): the value F(ζ_t) is the sum over the groups of p equal slices, so it lies in p·Z[ζ_t], and likewise in q·Z[ζ_t]; with 1 = up + wq, x = pα = qβ gives α = q(uβ + wα), so F(ζ_t) = pq·β with β an algebraic integer; every conjugate of F(ζ_t) is a sum of twenty roots of unity, at most 20 < 35 ≤ pq in absolute value; so the norm of β is an integer below 1 in absolute value: β = 0. (Y2): p² ≥ 25 > 20.
- (c): the dichotomy (D) case by case (the sizes of G″ for at most nine or exactly eleven elements; for r = 5 the six elements carry a signing bad at a pure power 5^k, and a live level of 5 for them would be (2,1,1,1,1), with sizes of both parities, or (1^5) with one element alone in a group that is not full: I read the referee's "(★2), (★1)" there as these two facts of Tool 1); for q = 13 the four counts; for q = 11 the three ways (7,4,1^9), (6,5,1^9), (6,4,2,1^8) to part twenty into eleven sizes with one of at least six and another of at least four are all, and nineteen elements leave one outside.
- (d): |1 + 5j| ≥ 1 + 3|j| for every integer j and 5|u| ≥ 3|u|; m is odd because σ(η) is even and q is odd; (N) as written.
- Statement 12: items 1 to 6 of "E5" one by one against the seven forms of (c): every pair of forms is covered ((L) for two members prime to 15; (I) for a power of 5; items 1, 2, 3 by (b); item 4 by the sums; items 5, 6 by Lemma Z), and a third member would have to pair with both others. Lemma Z: (S); the case k > k′ (4·5 + 1 = 21 elements); the case k < k′: (i); (ii) (two full groups of 7 have at least eleven single elements: fourteen subclasses, none of two elements, s + 3·(14 − s) ≤ 20); (iii): Φ(y) = 5 because y^(5^(k′−1)) = 1 for k < k′; 3·7 ≡ 1 modulo 5; every conjugate of 5γ is at most 20/7 + 2 < 5 in absolute value; σ + 7εv ≠ 0 by (d). I found no gap.

> Notation: F(x) = Σ_b η_b x^b. If a signing ζ is bad at 5^k, every group g at level k of 5 has five equal class sums s_g(ζ), and σ(ζ) = 5·Σ_g s_g(ζ) (Tool 1).
> 
> **(R)** If ζ is bad at p^j·f (p ∤ f) and level j of p is not live for its multiset, ζ is bad at f. By (F1) every group has an empty subclass, so all slices at a root of order f are 0, and so is their sum.
> 
> **E1. The fourth number of (P) never occurs.** No signing outside F_0 is bad at 13^c·7^(l_1)·11^a with all top levels live; so g(η) is 7^(l_1), 11^a·7^(l_1) or 13^c·7^(l_1).
> 
> *Proof.* With the proof of (P), q = 13, e″ = 7^(l_1)·11^a: G has at least ten single elements (thirteen subclasses, none of two, twenty elements), all congruent to b_0 modulo e″ (★2). The other at most ten elements lie in derived multisets (T ∪ {b_0} with at most nine elements, U with at most seven) whose signings are bad at e″. Such a multiset has no live level of 11 (F3), so by (F1) for 11 each of its classes modulo 11^a is bad at 7^(l_1) and has at least two elements. So A meets at most 1 + 5 classes modulo 11^a, and level a is not live. ∎
> 
> **E2. Common cofactor.**
> - (Y) If η (twenty elements) is bad at p^i·t and at q^j·t, with p ≠ q primes ≥ 5 not dividing t, then η is bad at t.
> - (Y2) The same for p^i·t and p^(i′)·t with i < i′.
> 
> *Proof.* By (F1) for p at level i with x = ζ_t, every group has p equal slices, so F(ζ_t) ∈ p·Z[ζ_t]; likewise for q. So F(ζ_t) = pq·β with β an algebraic integer. All conjugates of F(ζ_t) have absolute value ≤ 20 < 35 ≤ pq, so the norm of β is an integer below 1 in absolute value: β = 0. For (Y2): each class modulo p^i is a union of groups at level i′, so its slice is in p·Z[ζ_t]; the groups at level i have p equal such slices, so F(ζ_t) ∈ p²·Z[ζ_t], and p² ≥ 25 > 20. ∎
> 
> (The author's remark in part 7 on 5^k·7^l and 5^k·11^a is the case t = 5^k.)
> 
> **E3. Minimal divisors have at most two primes.** Every member of M(η) is one of: 5^k; 7^(l_1)·5^k (k ≥ 0); 11^a·7^(l_1); 11^a·5^k; 13^c·7^(l_1); 13^c·5^k; 17^b·5^k (k ≥ 1 in the last four mixed forms).
> 
> *Proof.* Let e ∈ M with largest prime q, e = q^l·e″. For q = 5, 7 this is Lemma F7.
> 
> - *q = 17:* as in the text, G = (4,1^16); the five elements T ∪ {b_0} have live levels of 5 only, so by (R) ζ_T is bad at 5^k ∥ e″, η is bad at 17^b·5^k, and e is that number; k ≥ 1 by (Z).
> - *q = 13:* derived multisets have at most nine elements, no live level of 11, so by (R) and minimality e = 13^c·7^j·5^k.
> - *Dichotomy (D):* a signing ζ of at most nine, or exactly eleven, elements bad at 7^j·5^k (j, k ≥ 1) is bad at 5^k or at 7^j. If it is not bad at 5^k, level j of 7 is live for its multiset (≥ 7 elements); if not bad at 7^j, level k of 5 is live (≥ 5 elements). The last two are (R). If level j of 7 is live: a full group G″ with single elements of sign w, no subclass of two (★2). A subclass T″ of r ≥ 3 has r ≤ 5 and (ζ|T″, −w) is bad at 5^k:
>   - r = 3: four elements, bad at 1 by (R), σ(T″) = w.
>   - r = 5: six elements; a live level of 5 would be (2,1^4) or (1^5) plus one, excluded by (★2), (★1); so σ(T″) = w.
>   - r = 4: G″ has ten elements and the eleventh is alone outside, excluded by (★1).
>   
>   Outside G″: subclasses of two or four, sum 0. So ζ is bad at 7^j by (F1), converse. (For ten elements (D) fails: (4,1^6).)
> - *q = 13, j, k ≥ 1:* every derived signing is bad at 5^k or at 7^j. If all at 5^k, η is bad at 13^c·5^k; if all at 7^j, at 13^c·7^j; both are proper divisors. So there are a derived ζ_1 not bad at 7^j (|T| ≥ 4 or |U| ≥ 5) and another ζ_2 not bad at 5^k (|T| ≥ 6 or |U| ≥ 7). With the eleven other subclasses: 4 + 6 + 11, 6 + 12 + 5, 4 + 12 + 7, 13 + 5 + 7 all exceed 20.
> - *q = 11:* e = 11^a·7^j·5^k. A subclass of nine does not occur ((9,1^10) leaves one element outside; (9,2,1^9) has a subclass of two), nor an outside subclass of ten. So derived multisets have at most nine or exactly eleven elements, and (D) applies. Two subclasses of G need |G| ≥ 4 + 6 + 9 = 19; nineteen leaves one outside. Twenty:
>   - (7,4,1^9): the subclass of seven gives eight elements, where a live level of 7 is (2,1^6) or (1^7) plus one, excluded.
>   - (6,5,1^9): the subclass of five gives six elements, where a live level of 5 is excluded.
>   - (6,4,2,1^8): excluded by (★2).
>   
>   With an outside subclass: 6 + 10 + 5, 7 + 4 + 10, 11 + 5 + 7 exceed 20.
> - 11^a and 13^c alone are excluded by (Z). ∎
> 
> **E4. Sums at q^l·5^k.** Let η be bad at q^l·5^k, k ≥ 1, q ∈ {11, 13, 17}, level l live, v the sign of the single elements of the full group G. Then:
> - σ(η) ∈ {−4v, 6v, 16v} for q = 11; {8v, 18v} for q = 13; 12v for q = 17.
> - (N) At least four classes modulo 5^k, other than the class c of the single elements, have a nonzero sum of signs.
> 
> *Proof.* Each subclass T of G has σ(T) = v·(1 + 5j_T) and each outside subclass has σ(U) = 5u_U·v, by (Z) for ζ_T and η|U. So σ·v = q + 5m, with 20 ≥ Σ|σ(T)| + Σ|σ(U)| ≥ q + 3|m| and m odd. For (N): for a class K ≠ c modulo 5^k, σ(η|K) = Σ_T s_g(ζ_T) + Σ_U s_g(η|U) =: S(g), where g is the group of K. Also Σ_g S(g) = (σ − qv)/5 ≠ 0. So some group has S(g) ≠ 0, and its classes other than c have that sum. ∎
> 
> **E5. The pairs; |Exc(A)| ≤ 26.** For every η ∈ N′(A), |M(η)| ≤ 2, and |M(η)| = 2 exactly in three cases:
> - (α) {5^k, 13^c·7^(l_1)}, twenty equal signs;
> - (β) {11^a·5^k, 13^c·7^(l_1)}, σ = ±6;
> - (γ) {13^c·5^k, 11^a·7^(l_1)}, σ = ±18.
> 
> So every signing of Exc(A) is of the kind 11 or 13 at divisors prime to 15, and **|Exc(A)| ≤ 20 + 6 = 26** (Fact E20 (ii)). More exactly, |Exc(A)| ≤ 6 + (the number of signings of the kind 11 with sum ±18). Also Exc(A) ∩ N_17(A) = ∅. With this, Statement 4 (3) reads 1906 + 26 = 1932, and Statement 5 gives |S| ≤ |N′(A)| + 26 outside the lists of H20.
> 
> *Proof.* By (L) at most one member is prime to 15; by (I) a power of 5 in M gives {5^k} or (α). Otherwise write A_p(k) = p^·5^k (k ≥ 1), B_q = q^·7^(l_1).
> 
> 1. A_p(k), A_q(k), same k: (Y) with t = 5^k gives bad at 5^k. Excluded.
> 2. A_p(k), A_p(k′): (Y2). Excluded.
> 3. A_7(k) with B_q: (Y), t = 7^(l_1). A_q(k) with B_q: (Y), t = q^. B_11 with B_13: (L). Excluded.
> 4. Sums (E4, Statement 2):
>    - 7^(l_1) has ±14, which is no sum of E4.
>    - A_17 has ±12, which is no sum of B_11, B_13, A_11, A_13.
>    - A_11 with A_13: {4, 6, 16} against {8, 18}. Excluded.
>    - A_11 with B_13: ±6, which is (β). A_13 with B_11: ±18, which is (γ).
> 5. A_17(k) with A_7(k′), k′ ≠ k: G_17 = (4,1^16), all twenty elements in one class modulo 5^(k−1), classes (16,1,1,1,1) modulo 5^k. So no level below k is live; for k′ > k apply Lemma Z's first case.
> 6. A_7(k) with A_q(k′), q ∈ {11, 13}, k ≠ k′: Lemma Z.
> 
> A third member would have to pair with both others; none does. ∎
> 
> **Lemma Z.** η ∈ N′(A) is not bad at both 7^(l_1)·5^k and q^·5^(k′) (q ∈ {11, 13}, levels live, k ≠ k′).
> 
> *(S)* If η is bad at p^i·5^j, p ≥ 7, and j > j′ ≥ 1, every class modulo 5^(j′) with at most four elements has sum 0. It is a union of groups at level j that are not full, so each of its classes modulo 5^j is bad at p^i with fewer than p elements, hence bad at 1 by (R).
> 
> *Proof of Lemma Z.*
> 
> - *k > k′:* by (N), four classes modulo 5^(k′) outside c have nonzero sum; by (S) each has at least five elements. With b_0 ∈ c that is 21.
> - *k < k′:* by (S), classes modulo 5^k with at most four elements have sum 0. Level l_1 of 7 has one or two full groups.
>   - (i) *One full group with a single element b′* (sign w, class d). As in (N): Σ_g S(g) = (σ − 7w)/5 ≠ 0. So four classes outside d have nonzero sum, twenty elements, and b′ ∈ d: 21.
>   - (ii) *Two full groups* (each has a single element; signs w_1, w_2; classes d_1, d_2). Σ_g S(g) = (σ − 7w_1 − 7w_2)/5 ≠ 0, since |σ| ∉ {0, 14} by E4. So three classes outside d_1, d_2 have nonzero sum, fifteen elements. The two groups have at least eleven single elements, all in d_1 ∪ d_2: 26.
>   - (iii) *One full group without a single element.* Let y = ζ_(5^k). F(ζ_(5^(k′))) = qv·ζ^(b_0). So Σ_b η_b X^b − qv·X^(b_0) is a multiple of Φ(X) = 1 + X^(5^(k′−1)) + … + X^(4·5^(k′−1)), and Φ(y) = 5. So F(y) = qv·y^(b_0) + 5H. Also F(y) = 7s, s the common slice. So s ≡ 3qv·y^(b_0) modulo 5, that is s = −εv·y^(b_0) + 5γ with ε = 2 (q = 11), ε = 1 (q = 13). The conjugates of s are at most 20/7 < 3 in absolute value, so γ = 0. So for every subclass T″, the signing (η|T″, v) of T″ with ε copies of b_0 is bad at 5^k. As in (N): Σ_g S(g) = (σ + 7εv)/5 ≠ 0. So four classes outside the class of b_0 have nonzero sum, twenty elements, and b_0: 21. ∎

**Proof of Statement 13** (the second referee's E1 with its remark (D′), quoted below). What I checked, and one step that I add:
- (D′) as written.
- By Statement 6 and its table, more than 2540 signings in N_7(B) \ F_0 need a full group with a single element at the first live level of 7 that is all of B, with one of five structures: the two of Statement 8 (ii) and (a) ((14,3,1^5); 0), (b) ((11,6,1^5); 0), (c) ((11,4,3,1^4); 0).
- **The step that I add** (the referee: "Two are Statement 8 (ii)"; but that proof has the threshold 2796). ((13,4,1^5); 0): the proof of Statement 8 (ii) holds with 2540 in the place of 2796, since it needs only more than 1848. ((16,1^6); 0): now |P5(A)| > 2540 for the seventeen elements A = T ∪ {b_0}; by Lemma B17 (B5) one level k_0 has all of P5(A), and by Tool 1 for seventeen elements (3432 at (13,1,1,1,1), 2772 at (11,3,1,1,1), then at most 2520: `tab7.py` (6)) A is one full group (13,1,1,1,1) or (11,3,1,1,1) at level k_0. The five other single elements are congruent to b_0 modulo 5^(k_0). So B is one full group at level k_0 with sizes (18,1,1,1,1), (13,6,1,1,1), (16,3,1,1,1), (11,8,1,1,1) or (11,6,3,1,1): in each a class of exactly one element, and Remark D applies.
- (a), (b), (c): each line; the count N_7 ≤ 3·(the number of signings of A bad at the one level), so at least 847 (2540/3 = 846.67); the numbers 924 and 756 for fifteen, 104 and 504 for twelve, 6 and 4 for seven elements by `tab7.py` (6); the lists of sizes of B; the three hypotheses of (D′) at each use (two or three classes below the level; a full group with sizes of both parities, or a group of seventeen elements in one class, which is odd; a class of one element).
- In every case N_5(B) \ F_0 = ∅, and with (B7) |N′(B)| ≤ 3432 + 432 = 3864. In (a), (b), (c) |N_7(B) \ F_0| ≤ 3·924 = 2772; every other structure has at most 2540.

> **A remark (D′).** Let k be a level of 5 such that (α) no level j < k is live, (β) no signing outside F_0 is bad at 5^k, (γ) some class of B modulo 5^k has exactly one element. Then no signing outside F_0 is bad at a power of 5.
> *Proof.* For j < k, (F2) repeatedly gives "bad at 1". For j > k the element of (γ) is a group of one element at level j, which has not five equal sums. ∎
> **E1. If |N_7(B) \ F_0| > 2540, then N_5(B) \ F_0 = ∅ and |N′(B)| ≤ 3864.** So 2796 can be read as 2540 in Statement 8 (iii) (6524) and in Statement 10 (5744, the author's unproved number). Also |N_7 \ F_0| ≤ 2772 outside the two top structures.
> 
> *Given:* Statement 6 with its table; Statement 8 (ii) with its proof and by-product; Tool 1 with my numbers for seven, twelve and fifteen elements (`rtabE.out`); T20's Lemma A15 ("at most one level"); (8.4); (F1), (F2); Lemma G; Remark D.
> 
> *Proof.* By Statement 6 a full group at the first live level l of 7 has a single element, and every such group has a number above 2540. So it is all of B with one of five structures. Two are Statement 8 (ii). In the others let b_0 be a single element. Every ε ∈ N_7 \ F_0 is bad at some 7^l·5^k. The single elements have one sign v and are congruent modulo 5^k. For every other subclass T, ζ_T = (ε|T, −v) is bad at 5^k on T ∪ {b_0}.
> 
> - **(a) ((14,3,1^5); 0).**
>   - ζ on T_3 ∪ {b_0} has sum 0 ((8.4)), so 3 patterns, and ε ↦ (ζ_(T_14), ε|T_3) is injective. So A = T_14 ∪ {b_0} has |P5(A)| ≥ 847.
>   - By Lemma A15 one level k_0 has all of P5(A), and by Tool 1 for fifteen (924, then 756) A is one full group (11,1,1,1,1) at level k_0. So k = k_0 for every ε.
>   - The four elements T_3 ∪ {b_0} carry a signing bad at 5^(k_0) with no full group, so their classes are even: T_3 ≡ b_0, or one element ≡ b_0 and the two others form a class P.
>   - If T_3 ≡ b_0, or P lies in the class of A modulo 5^(k_0 − 1), then B is one full group at level k_0 with sizes (18,1,1,1,1), (11,8,1,1,1), (16,3,1,1,1), (13,6,1,1,1) or (11,6,3,1,1): Remark D.
>   - Otherwise B = Q ∪ P with Q a class modulo 5^(k_0 − 1), full with sizes (16,1,1,1,1) or (11,6,1,1,1). Apply (D′): two classes below; both parities; a class of one.
> - **(b) ((11,6,1^5); 0).** Let F = T_6 ∪ {b_0} and A = T_11 ∪ {b_0}.
>   - Seven signs do not add up to 0, so some group of F at level k is full with sizes of one parity: (3,1,1,1,1), or (1^5) with the two others as one class P of another group. No class of F has five elements, so this level k_1 is the only one.
>   - F has at most 6 signings bad at 5^(k_1) (Tool 1: 6, 4), 3 for each v. So A has at least 847 signings bad at 5^(k_1). With a full group there are at most 104; without one and with two classes at most 504. So A lies in one class modulo 5^(k_1), and sixteen elements are congruent to b_0.
>   - F = (3,1,1,1,1): B is one full group (18,1,1,1,1) or (16,3,1,1,1): Remark D.
>   - F = (1^5) and P, with b_0 in the full group: B = Q ∪ P with Q = (16,1,1,1,1): (D′).
>   - F = (1^5) and P, with b_0 ∈ P: B is seventeen elements in one class modulo 5^(k_1) and a full group (1^5) elsewhere. Apply (D′): two classes below; the group of the seventeen is not full and has an odd class; a class of one.
> - **(c) ((11,4,3,1^4); 0).**
>   - T_4 ∪ {b_0} is one full group (1^5) at one level k_1 with ε|T_4 = −v (as in Statement 8 (ii)).
>   - T_3 has 3 patterns, so A = T_11 ∪ {b_0} has at least 847 signings bad at 5^(k_1) and lies in one class.
>   - T_3 ∪ {b_0} is as in (a): (18,1,1,1,1) or (16,3,1,1,1) (Remark D), or Q ∪ P with Q = (16,1,1,1,1) ((D′)).
> 
> In every case N_5 \ F_0 = ∅ and |N′| ≤ 3432 + 432. In (b) and (c), N_7 ≤ 3·924 = 2772. ∎

**Proof of Statement 14** (the second referee's E2 to E5 and Theorem E, quoted below; its "E1" is Statement 13). What I checked:
- E2: a group has at most seventeen elements; with least size 1 its largest size is at most 13, and 13 only for (13,1,1,1,1), whose partner is (1,1,1,1,1): excluded; with least size 3 it is (3,3,3,3,3) or (5,3,3,3,3); so largest plus least is at most 12 and Fact E applies to every class with a least class.
- E3 (a): the signing with sum 2 on each of the five classes of a full group Q at a level k < i and sum 0 on every other class exists (all classes modulo 5^k are even and those of Q are not empty), is bad at 5^k and has sum 10. (b) as written; a class outside H has at most 22 − 10 = 12 elements.
- E4, E5 as written (Tool 1: 2·C(11,6)·Z(2) = 1848; 2·Z(12) = 1848; 2·Z(10)·Z(2) = 1008).
- **The case list of Theorem E against my own table of the 197 structures** (`tab7.py` (6), which asserts it): every structure is in exactly one case: heavy 10; one even full group with other elements: E3 18 and ((12,2,2,2,2); 2) 1; two odd full groups that are all of B: E2 32 and (vi) 1; E4 1; E5 1; one odd full group 60 (the number of other elements is then odd and Tool 1 gives no signing: such a level is not the lowest level with a signing); left 73, each with at least two full groups, so none is on N22's two-level list, whose members have one full group, and the largest number of Tool 1 among them is 1512. The referee's "133 structures left" are these 73 and 60. 1512 + 2540 + 432 = 4484; in E5's second case 1008 + 2540 + 432 = 3980; the largest number of E3 is 4100 + 0 + 514 = 4614, the next 4354.

> **E2. Two odd full groups.** Let level i of 5 have exactly two full groups, both with odd sizes, which are all of B, and not (13,1,1,1,1) with (1,1,1,1,1). Then **N′(B) = (Pure_i(B) \ F_0) ∪ A(B) and |N′(B)| ≤ 2772 + 514 = 3286.**
> 
> *Given:* (F1), (F2), Lemma G, Fact E, Tool 1, Lemma A22.
> 
> *Proof.*
> - For k < i, B meets two classes modulo 5^k: not live.
> - Ten sizes of at least 3 need thirty elements, so B has a class of one element modulo 5^i, and no signing is bad at 5^k·m for k > i.
> - So ε ∈ N′ is in A(B) or bad at 5^i·m with m prime to 15.
> - A group has at most seventeen elements. Its largest and least sizes add up to at most 12 unless it is (13,1,1,1,1) (least size 1: largest at most 11; least size 3: (3^5) or (5,3^4)).
> - So every class D and a least class Q give a signing (ε|D, −ε|Q) of an even number of at most twelve elements bad at m, with sum 0 (Fact E). Both groups have five equal sums, and ε is bad at 5^i.
> - Tool 1's numbers for these 32 structures are at most 2772. ∎
> **E3. One even full group at the lowest level.** Let i be the lowest level with a signing ε_0 ∉ F_0 bad at 5^i. Let level i have exactly one full group H, with even sizes whose largest and least add up to at most 12. Then:
> - (a) no level below i is live;
> - (b) **N′(B) ⊂ (Pure_i \ F_0) ∪ A(B) ∪ T**, where T is the set of the signings outside F_0 bad at some 5^k·m with k > i;
> - T = ∅ unless a class modulo 5^i has ten or twelve elements; |T| ≤ 192, 192, 192, 256 for ((10,4,2^3); 2), ((10,2^4); 4), ((4,2^4); 10), ((2^5); 12).
> 
> So |N′| ≤ (Tool 1) + |T| + 514, at most 4614, 4354, 4114, 4098, 4066, … (`rtabE2.out`). This contains Statement 10 (iv) and the (10,4,2,2,2) half of (v).
> 
> *Given:* (F1) both directions, (F2), Lemma G, Fact E, (8.2) to (8.8), Lemma N, Lemma N12, Tool 1, Lemma A22.
> 
> *Proof.*
> - Under ε_0 every class modulo 5^i is even: those of H by hypothesis, the others because they have sum 0.
> - (a) Let Q be a full group at a level k < i. All classes modulo 5^k are even, as unions of classes modulo 5^i. The signing with sum 2 on each of Q's five classes and sum 0 on every other class is bad at 5^k and has sum 10. This contradicts the choice of i.
> - (b) Let ε ∈ N′ be bad at 5^k·m with its top levels live. k = 0 gives A(B); 0 < k < i is excluded by (a).
> - For k = i: a least class Q of H and any class D give at most twelve elements, with sum 0 (Fact E). A class outside H is even with at most twelve elements, with sum 0. So ε is bad at 5^i.
> - For k > i: ε restricted to every class c modulo 5^i lies in N(c). Classes of at most eight have sum 0, so a class of ten or twelve carries one of at most 2 or 8 patterns (Lemma N, Lemma N12), and the others their patterns of sum 0. ∎
> **E4.** Let the lowest level i with a signing outside F_0 be ((1^5), (11,1^4); 2). Then N′ = (Pure_i \ F_0) ∪ A(B), at most 1848 + 514.
> *Proof.* B meets three classes below i. There are classes of one element. The group (1^5) has one sign. The class of eleven with a single element is twelve elements (Fact E). The two others form one class with sum 0. ∎
> **E5.** Let the lowest level i be ((1^5), (1^5); 12).
> - If the twelve others are one class modulo 5^i: the same proof (three classes below; Fact E for twelve), and |N′| ≤ 1848 + 514.
> - If not: |Pure_i \ F_0| ≤ 2·Z(10)·Z(2) = 1008.
> **Theorem E. Every multiset of twenty-two elements that is not heavy has |N′| ≤ 4614; with N22's C12 the largest value is exactly 4614.**
> 
> *Given:* E1 to E5; Statement 10 (v) for (12,2,2,2,2) and (vi); the by-product; N22's Lemma C22 (the two-level list; (11) to (19)); Tool 1 with `rtabE2.out`.
> 
> *Proof.*
> - If no signing outside F_0 is bad at a power of 5: at most 3432 + 432 = 3864.
> - Otherwise |N_7 \ F_0| ≤ 2540 (E1). Let i be the lowest level with such a signing and S its structure.
> - S has exactly one full group. It is even (an odd one would make R odd) and R ≥ 2. Then E3 gives at most 4614, or S = ((12,2,2,2,2); 2) and Statement 10 (v) gives 3942.
> - S is two odd full groups that are all of B: E2 (3286) or (vi) (3950).
> - S is as in E4 or E5: at most 2362, or see the next case with 1008.
> - Every other S is not on N22's two-level list (all of whose members have one full group). So one level has all, and |N_5 \ F_0| is at most Tool 1's number, which is at most 1512 for the 133 structures left (1008 in E5's second case). Then |N′| ≤ 1512 + 2540 + 432 = 4484. ∎
> 
> **Corollary.** |N′| > 4484 needs level i = ((4,4,4,4,4); 2). Then |N′| = 4100 + |A(B)|, which is 4614 exactly under Lemma A22's last clause (the sums ±14, ±22 or ±2 against ±10, ±20), and at most 4612 otherwise.

(Of the "Corollary" at the end of the quotation I state only the first sentence, in Statement 14: more than 4484 needs the structure ((4,4,4,4,4); 2), by the numbers above (4614, then 4484 and 4354). Its second sentence, on who has exactly 4614, I did not check.)


## 3. The tests

**Programs** (all in `round22/u20/`; every run through `cap2g.sh`, one thread, at most two at a time). Mine: `tab7.py` (the tables that the proofs quote), `exc20.py` (twenty elements: Statements 2, 3, 4), `nh22.py` (twenty-two elements: Statements 8, 9, 10), `o13.py` (Statement 1), `xcheck.py` (the two counters against each other). Copied and not changed: `cnt22.py` and `build22.py` (N22's), `lib18.py` (R16a's); `gen20.py` is R16a's `u18.py`, lines 17 to 275 (its builders), with a head that sets the seed and the number of elements.

**How a count is made.** `cnt22.bad_sets(B, n)` gives, for every divisor d of n, the exact set of the signings (first sign +) that are bad at d: candidates by a sum of powers modulo a prime, each candidate then tested with the whole integer vector of Z[ζ_d]; a bad signing is always a candidate, so the sets are exact. Counts are doubled (a signing and its negative). The moduli are prime to 3; "all divisors" below means all divisors of the modulus used, so a multiset is tested only at the primes that its modulus has.

**What `exc20.py` asserts** (twenty elements; for EVERY signing η of N′(A) of every multiset A that a run makes, with D(η) and its minimal members computed from the sets):
- Statement 2 (L) and the sums and forms of (P): the members of D(η) prime to 5, if any, have a least one under divisibility; its largest prime is 7, 11 or 13, 7 divides it, and |σ(η)| is 14, or 4 or 18, or 6 or 20 accordingly. (That its exponents are the live levels l_1, a, c is NOT asserted.)
- Statement 3 (I): if D(η) holds a power of 5, |σ(η)| is 10 or 20; and if moreover η has two or more minimal divisors, then η has twenty equal signs and they are exactly two, a power of 5 and a number prime to 5 that is divisible by 13.
- Statement 3 (II): if η has two or more minimal divisors, one of them has a prime q ≥ 11; and |Exc(A)| ≤ 120 for every A.
- Statement 3 (III): if A is one full group at a level of 5 with a list of H20, a signing with two or more minimal divisors has twenty equal signs and the list is (4,4,4,4,4).
- Statement 4: (1) under (4,4,4,4,4): |N′| + |Exc| ≤ 2178, |Exc| ≤ 2, and |N′| ≤ 2074 if Exc is not empty; (2) under the four other lists: Exc empty and |N′| ≤ 2048, 1928, 1920, 1808; (3) otherwise |N′| + |Exc| ≤ 2026. Also T20's |N′| ≤ 2178, and ≤ 1906 outside T20's seven heavy lists.
The families: `blocks`, `tmpl`, `plan` are R16a's builders (random blocks at each prime; one full group with single elements at a prime, the other subclasses placed to be bad at other primes; a signing first, then two or three "plans" that make it bad at chosen divisors: this is the family that makes signings with two minimal divisors); `h20` (mine): a list of H20 at level 1 or 2 of 5, and at 7, 11, 13 a planned signing of the kinds 7, 11, 13; `two5` (mine): two live levels of 5; `climb` (mine): from a planned multiset with Exc not empty, moves of one residue, kept if |Exc| does not fall; `named`: R16a's two multisets and the record's C ∪ P, C ∪ P′.

**What `nh22.py` asserts** (twenty-two elements; for every multiset B that a run makes, heavy or not: |N′(B)| ≤ 8206; and for every B that is not heavy):
- N22's (5): |N_5(B) \ F_0| ≤ 4100; Statement 8: |N′(B)| ≤ 6780.
- Statement 8 (i): if |N_5(B) \ F_0| > 3552, then some class of B modulo 5^(i−1) has exactly twenty elements and five classes modulo 5^i with one of the four lists.
- Statement 8 (i′): whenever such a class H exists with a list of H20: the set N′(B) EQUALS the set of the signings outside F_0 that are bad at 5^i or at a divisor prime to 5, and |N′(B)| ≤ (4100, 3840, 3600, 3584, 3360) + 514.
- Statement 8 (ii): if |N_7(B) \ F_0| > 2796: B is one full group at a level of 5 with sizes (18,1,1,1,1) or (13,6,1,1,1), |N_5(B) \ F_0| = 0 and |N′(B)| ≤ 3898 (the program's line for (ii) keeps 3898; the 3864 of (ii) as it stands now is asserted through Statement 13 in the runs made after the reports).
- Statement 10 (in the runs from `five2-24` on): (iv) the equality of sets and 4614; (v) at most 0, 4 signings outside Pure_i, A(B) and the divisors with a higher power of 5, at most 192, 256 at those, and 4066, 3942; (vi) at most 4 signings outside Pure_i and A(B), and 3950; (vii) if |N_5(B) \ F_0| > 2772, one of the three structures; and |N′(B)| ≤ 6000.
- Statement 8 (B7), as returned "the by-product of Statement 8 (ii)" (in the runs `blocks-28` and `seven-29` only; the run `seven-27` started in the second in which the line was written into the program, so I do not count it): |N_7(B) \ F_0| ≤ 3432 for every multiset, heavy or not.
(N_5, N_7 are computed by N22's `analyse`: the signings outside F_0 bad at a divisor all of whose levels are live for B and whose largest prime is 5, 7.) NOT asserted for single multisets: Statement 6's "at most the number of the structure of every full group with a single element" (only its consequences (ii) and the sums); N22's numbers for the heavy lists.
The families: `five`: H ∪ {u, u′} with a list of H20 (and (10,4,2,2,2), (12,2,2,2,2)) modulo 25, the primes 7, 11, 13 structured or random; `seven`: a full group with single elements at 7 from the top of Tool B's list, modulo 5 placed so that every subclass with a single element has many signings bad at a power of 5; `five2`: the structures of Statement 10; `blocks`: R16a's random blocks; `climb`: from a multiset of these families (or the residues at 7 of one and at 5 of another), moves of one residue, heavy multisets not entered, kept if |N′| (or |N′| + min(|N_5|, |N_7|)) does not fall; `named`: the multisets written in the program.


**(1) The tables** (`tab7.py`, output `tab7.out`, whole; "all assertions hold" is its last line):

```
(1) twenty-two, level of 7, a full group with a single element (498 structures), from the top: ((13,4,1^5); 0): 3466; ((16,1^6); 0): 3432; ((11,6,1^5); 0): 2796; ((11,4,3,1^4); 0): 2796; ((14,3,1^5); 0): 2772; ((9,8,1^5); 0): 2540; ((9,5,4,1^4); 0): 2540; ((12,5,1^5); 0): 2520; ((10,7,1^5); 0): 2450; ((7^2,4,1^4); 0): 2450; ((9,6,3,1^4); 0): 2286; ((9,4,3^2,1^3); 0): 2286
    W(R), R = 0..15: [1, 0, 2, 0, 6, 2, 20, 6, 70, 20, 254, 70, 932, 252, 3466, 924]
    with R > 0, from the top: ((11,4,1^5); 2): 1864; ((11,1^6); 5): 1864; ((4,1^6); 12): 1864; ((14,1^6); 2): 1848; ((1^7); 15): 1848; ((9,6,1^5); 2): 1524
(2) twenty-two, one level of 5, sum not 0 (197 structures); those with more than 3552: ((6,4^4); 0): 7692; ((6^2,4^2,2); 0): 7200; ((8,4^3,2); 0): 7168; ((6^3,2^2); 0): 6750; ((10,4^2,2^2); 0): 6720; ((8,6,4,2^2); 0): 6720; ((12,4,2^3); 0): 6336; ((10,6,2^3); 0): 6300; ((8^2,2^3); 0): 6272; ((14,2^4); 0): 6006; ((4^5); 2): 4100; ((6,4^3,2); 2): 3840; ((6^2,4,2^2); 2): 3600; ((8,4^2,2^2); 2): 3584
    the next: ((1^5) and (13,1^4); 0): 3432; ((10,4,2^3); 2): 3360; ((8,6,2^3); 2): 3360; ((12,2^4); 2): 3168
(3) fourteen, one level of 5 with a full group, sum 0 included, from the top: ((6,2^4); 0): 350; ((4^2,2^3); 0): 320; ((4,2^4); 2): 208; ((2^5); 4): 204
    no full group, at least two classes (even sizes, sums 0): at most 1848
(4) 3552 + 2796 + 330 + 92 + 8 + 2 = 6780 ; 4100 + 514 = 4614 ; 3466 + 330 + 92 + 8 + 2 = 3898
    twenty elements: 92 + 26 + 2 = 120 ; 1906 + 120 = 2026 ; 2050 + 26 = 2076
(5) twenty-two, one level of 5, sum not 0: the structures that are not heavy, not (one full group of five even sizes of at most 8 with at most eight other elements), not ((10,4,2^3); 2), ((12,2^4); 2), ((13,1^4) and (1^5); 0), from the top: ((3,1^4) and (11,1^4); 0): 2772; ((1^5) and (11,3,1^3); 0): 2772; ((10,2^4); 4): 2520; ((5,1^4) and (9,1^4); 0): 2520; ((1^5) and (9,5,1^3); 0): 2520; ((7,1^4) and (7,1^4); 0): 2450; ((1^5) and (7^2,1^3); 0): 2450; ((3^2,1^3) and (9,1^4); 0): 2268
    one full group of five even sizes of at most 8 with at most eight other elements, from the top: ((4^5); 2): 4100; ((6,4^3,2); 2): 3840; ((6^2,4,2^2); 2): 3600; ((8,4^2,2^2); 2): 3584; ((8,6,2^3); 2): 3360; ((4^4,2); 4): 3072; ((6,4^2,2^2); 4): 2880; ((6^2,2^3); 4): 2700
    two levels (Tool 1 for the lower level + the bound for T(B, i)): {'(12,2,2,2,2) and a class of two': 3424, '(10,4,2,2,2) and a class of two': 3552, '(10,2,2,2,2) and four further elements': 2712, '(2,2,2,2,2), a class of ten and a class of two': 1976, '(2,2,2,2,2) and a class of twelve': 2104, '(4,2,2,2,2) and a class of ten': 2208}
    3360 + 192 + 514 = 4066 ; 3168 + 256 + 4 + 514 = 3942 ; 3432 + 4 + 514 = 3950 ; 2772 + 2796 + 330 + 92 + 8 + 2 = 6000
(6) one level of 5, Tool 1: seven elements (sum 0 included), the two largest: [6, 4]; twelve elements with a full group (sum 0 included): at most 104; twelve elements, no full group, two classes: at most 504; fifteen elements (sum not 0), the two largest: [924, 756]; seventeen elements (sum not 0), the three largest: [3432, 2772, 2520]
    2540 / 3 = 846.67; 3 * 924 = 2772; 3432 + 432 = 3864
    the 197 structures by the case of Statement 14 (number of structures; largest number of Tool 1): [('(v) for (12,2,2,2,2)', 1, 3168), ('(vi)', 1, 3432), ('E2', 32, 2772), ('E3', 18, 4100), ('E4', 1, 1848), ('E5', 1, 1848), ('heavy', 10, 7692), ('left', 73, 1512), ('one odd full group (the number of other elements is odd: no signing)', 60, 0)]
    E3: Tool 1 + the bound for the higher levels + 514, from the top: ((4^5); 2): 4100 + 0 + 514 = 4614; ((6,4^3,2); 2): 3840 + 0 + 514 = 4354; ((6^2,4,2^2); 2): 3600 + 0 + 514 = 4114; ((8,4^2,2^2); 2): 3584 + 0 + 514 = 4098; ((10,4,2^3); 2): 3360 + 192 + 514 = 4066; ((8,6,2^3); 2): 3360 + 0 + 514 = 3874
    the largest: E2: 2772 + 514 = 3286; E4: 1848 + 514 = 2362; E5: 1848 + 514 = 2362; left: 1512 + 2540 + 432 = 4484
all assertions hold
```

**(2) Twenty elements** (`exc20.py`; "half count" = signings with first sign +). The run `named` whole (lines cut at 330 characters) and the run `h20-13` without its printed examples (lines cut at 125); of the other runs one line each, every number copied from the output by the script `mk.sh` ("0" where the output has no such line). The runs `plan-11` and `tmpl-12` asserted Statement 4 in the weaker form of part 7.

`exc20-named.out`:

```
R16a's Remark U20 455 [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104] N' = 2054 Exc = 2 classes {5: (4, 4, 4, 4, 4), 7: (14, 1, 1, 1, 1, 1, 1), 13: (8, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)}
R16a's Remark E20' 1001 [0, 0, 924, 847, 133, 420, 707, 994, 280, 567, 854, 140, 427, 714, 715, 429, 143, 858, 572, 286] N' = 26 Exc = 0 classes {7: (14, 1, 1, 1, 1, 1, 1), 11: (10, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1), 13: (8, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)}
the record's C + P with P = the pair 19483: 385 [54, 54, 91, 91, 92, 92, 95, 95, 233, 233, 262, 262, 265, 265, 270, 270, 341, 341, 349, 349] N' = 2048 Exc = 0 classes {5: (6, 4, 4, 4, 2), 7: (4, 4, 4, 2, 2, 2, 2), 11: (2, 2, 2, 2, 2, 2, 2, 2, 2, 2)}
the record's C + P with P = the pair 82098: 385 [54, 54, 91, 91, 92, 92, 93, 93, 95, 95, 262, 262, 265, 265, 270, 270, 341, 341, 349, 349] N' = 2048 Exc = 0 classes {5: (6, 4, 4, 4, 2), 7: (4, 4, 4, 2, 2, 2, 2), 11: (2, 2, 2, 2, 2, 2, 2, 2, 2, 2)}
mode named seed 1: all assertions passed
  (E) signings of kind 11: 10
  (E) signings of kind 13: 6
  (E) signings of kind 7: 128
  (I) signings bad at a power of 5: 2945
  largest N' + Exc outside H20: 26
  largest N' + Exc under (4, 4, 4, 4, 4): 2056
  largest N' + Exc under (6, 4, 4, 4, 2): 2048
  multisets: 4
  multisets with Exc not empty: 1
  one full group of H20 at a level of 5: (4, 4, 4, 4, 4): 1
  one full group of H20 at a level of 5: (6, 4, 4, 4, 2): 2
  signings of N' (half count): 3088
  with at least two minimal divisors (half count): 1
  largest |Exc| met: 2 at (455, [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104], 2054)
  signings with at least two minimal divisors, by (minimal divisors, |sum|, pure power of 5) (half counts):
    ((5, 91), 20, 'bad at a power of 5'): 1
```

`exc20-h20-13.out`:

```
mode h20 seed 13: all assertions passed
  (E) signings of kind 11: 29259
  (E) signings of kind 13: 8059
  (E) signings of kind 7: 92692
  (I) signings bad at a power of 5: 7666164
  largest N' + Exc outside H20: 128
  largest N' + Exc under (4, 4, 4, 4, 4): 2178
  largest N' + Exc under (6, 4, 4, 4, 2): 2048
  largest N' + Exc under (6, 6, 4, 2, 2): 1928
  largest N' + Exc under (8, 4, 4, 2, 2): 1920
  largest N' + Exc under (8, 6, 2, 2, 2): 1808
  multisets: 8864
  multisets with Exc not empty: 274
  one full group of H20 at a level of 5: (4, 4, 4, 4, 4): 2320
  one full group of H20 at a level of 5: (6, 4, 4, 4, 2): 2335
  one full group of H20 at a level of 5: (6, 6, 4, 2, 2): 1161
  one full group of H20 at a level of 5: (8, 4, 4, 2, 2): 1154
  one full group of H20 at a level of 5: (8, 6, 2, 2, 2): 1152
  signings of N' (half count): 7795900
  with at least two minimal divisors (half count): 274
  largest |Exc| met: 2 at (455, [105, 285, 25, 35, 91, 301, 371, 441, 154, 224, 434, 84, 428, 168, 233, 413, 272, 112, 402, 1
  signings with at least two minimal divisors, by (minimal divisors, |sum|, pure power of 5) (half counts):
    ((5, 91), 20, 'bad at a power of 5'): 221
    ((25, 91), 20, 'bad at a power of 5'): 53
```

- `exc20-plan-11`: all assertions passed; multisets: 4360; with Exc not empty: 3755; largest |Exc|: 8; largest N′ + Exc outside H20: 964; signings of N′ (half count): 536498, of them of the kinds 7, 11, 13 at divisors prime to 15: 0, 14956, 7768; with two minimal divisors (half counts): ((55, 91), 6, 'at none'): 2418; ((65, 77), 18, 'at none'): 1622; ((5, 91), 20, 'bad at a power of 5'): 325.
- `exc20-tmpl-12`: all assertions passed; multisets: 12386; with Exc not empty: 0; largest |Exc|: 0; largest N′ + Exc outside H20: 1680; signings of N′ (half count): 218459, of them of the kinds 7, 11, 13 at divisors prime to 15: 1068, 2051, 509; with two minimal divisors (half counts): none.
- `exc20-climb-14`: all assertions passed; multisets: 12152; with Exc not empty: 164; largest |Exc|: 8; largest N′ + Exc outside H20: 1680; signings of N′ (half count): 401318, of them of the kinds 7, 11, 13 at divisors prime to 15: 0, 9085, 1713; with two minimal divisors (half counts): ((65, 77), 18, 'at none'): 161; ((55, 91), 6, 'at none'): 58; ((5, 91), 20, 'bad at a power of 5'): 12.
- `exc20-two5-17`: all assertions passed; multisets: 3464; with Exc not empty: 0; largest |Exc|: 0; largest N′ + Exc outside H20: 1904; signings of N′ (half count): 1229765, of them of the kinds 7, 11, 13 at divisors prime to 15: 7228, 0, 0; with two minimal divisors (half counts): none.
- `exc20-plan-15`: all assertions passed; multisets: 2361; with Exc not empty: 2046; largest |Exc|: 8; largest N′ + Exc outside H20: 964; signings of N′ (half count): 323146, of them of the kinds 7, 11, 13 at divisors prime to 15: 0, 8653, 4138; with two minimal divisors (half counts): ((55, 91), 6, 'at none'): 1276; ((65, 77), 18, 'at none'): 913; ((5, 91), 20, 'bad at a power of 5'): 204.
- `exc20-blocks-16`: all assertions passed; multisets: 7103; with Exc not empty: 0; largest |Exc|: 0; largest N′ + Exc outside H20: 1840; signings of N′ (half count): 526678, of them of the kinds 7, 11, 13 at divisors prime to 15: 5952, 0, 0; with two minimal divisors (half counts): none.
- `exc20-climb-18`: all assertions passed; multisets: 6142; with Exc not empty: 94; largest |Exc|: 4; largest N′ + Exc outside H20: 1680; signings of N′ (half count): 389809, of them of the kinds 7, 11, 13 at divisors prime to 15: 0, 6243, 1181; with two minimal divisors (half counts): ((65, 77), 18, 'at none'): 80; ((55, 91), 6, 'at none'): 44; ((5, 91), 20, 'bad at a power of 5'): 9.

**(3) Twenty-two elements** (`nh22.py`). The run `named`: the multisets written in the program with their counts (lines cut at 215 characters; without the lines by list), and the run `five2-24` with its lines on Statement 10 (v), (vi); of the other runs one line each, copied in the same way (N5, N7 stand for |N_5(B) \ F_0|, |N_7(B) \ F_0|; "0" where the output has no such line: the runs 21, 22, 23 have no line on Statement 10; the lines by list for (i′) and (iv) are in the files). The runs `five-21`, `seven-22`, `climb-23` asserted Statement 8 without Statement 10.

`nh22-named.out`:

```
N22 C12 form n = 1925 B = [0, 0, 461, 461, 845, 845, 1690, 1690, 1710, 1710, 1730, 1730, 1750, 1750, 1845, 1845, 1865, 1865, 1885, 1885, 1905, 1905] {'F0': 705432, 'Nprime': 4614, 'pure5': 4100, 'a': 514, 'pure7': 5
N22 C13 form n = 385 B = [0, 0, 35, 55, 70, 77, 105, 110, 140, 154, 165, 175, 210, 220, 231, 245, 275, 280, 308, 315, 330, 350] {'F0': 705432, 'Nprime': 3754, 'pure5': 0, 'a': 70, 'pure7': 0, 'N5': 0, 'a5': 0, 'N7':
(16,1^6) at 7, (13,6,1,1,1) at 5 n = 35 B = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 7, 9, 19, 21, 24, 28, 29, 34] {'F0': 705432, 'Nprime': 3432, 'pure5': 0, 'a': 0, 'pure7': 0, 'N5': 0, 'a5': 0, 'N7': 3432, 'a7':
(13,4,1^5) at 7, (18,1,1,1,1) at 5 n = 35 B = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 5, 8, 10, 20, 22, 25, 29, 30] {'F0': 705432, 'Nprime': 3432, 'pure5': 0, 'a': 0, 'pure7': 0, 'N5': 0, 'a5': 0, 'N7': 3432, 'a7
(11,6,1^5) at 7, (16,3,1,1,1) at 5 n = 35 B = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 5, 8, 10, 20, 22, 25, 29, 30] {'F0': 705432, 'Nprime': 2772, 'pure5': 0, 'a': 0, 'pure7': 0, 'N5': 0, 'a5': 0, 'N7': 2772, 'a7
(11,6,1^5) at 7, (18,1,1,1,1) at 5 n = 35 B = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 5, 8, 10, 15, 15, 20, 22, 25, 29, 30] {'F0': 705432, 'Nprime': 2772, 'pure5': 0, 'a': 0, 'pure7': 0, 'N5': 0, 'a5': 0, 'N7': 2772, '
(14,3,1^5) at 7 n = 35 B = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 7, 10, 14, 15, 15, 15, 20, 21, 25, 28, 30] {'F0': 705432, 'Nprime': 2772, 'pure5': 0, 'a': 0, 'pure7': 0, 'N5': 0, 'a5': 0, 'N7': 2772, 'a7': 0} classes {
Statement 10 (v): (12,2,2,2,2) and a class of two, the class of twelve in six pairs modulo 7 n = 175 B = [0, 0, 20, 20, 25, 25, 50, 50, 55, 55, 75, 75, 76, 76, 90, 90, 100, 100, 150, 150, 160, 160] {'F0': 705432, 'N
Statement 10 (vi): (13,1,1,1,1) and (1,1,1,1,1), the class of thirteen in six pairs and one modulo 7 n = 175 B = [0, 0, 6, 20, 25, 25, 41, 50, 50, 55, 75, 75, 76, 90, 100, 100, 111, 125, 146, 150, 150, 160] {'F0': 7
Statement 10 (v): (10,4,2,2,2) and a class of two, the class of ten (2,2,2,2,2) modulo 125 n = 875 B = [0, 0, 10, 10, 50, 50, 100, 100, 145, 145, 251, 251, 255, 255, 380, 380, 515, 515, 525, 525, 575, 575] {'F0': 70
Statement 10 (v): (12,2,2,2,2) and a class of two, the class of twelve (4,2,2,2,2) modulo 125 n = 875 B = [0, 0, 0, 0, 10, 10, 50, 50, 100, 100, 145, 145, 251, 251, 255, 255, 400, 400, 450, 450, 515, 515] {'F0': 705
mode named seed 1: all assertions passed
  (i): not heavy with N5 > 3552: 1
  (ii): N7 > 2796: 3
  (ii): largest N' met: 3754
  Statement 10 (v) (10, 4, 2, 2, 2) with 2 other elements: 1
  Statement 10 (v) (10, 4, 2, 2, 2) with 2 other elements: largest N': 4064
  Statement 10 (v) (10, 4, 2, 2, 2) with 2 other elements: largest number at the higher levels: 192
  Statement 10 (v) (10, 4, 2, 2, 2) with 2 other elements: largest number outside Pure, A and the higher levels: 0
  Statement 10 (v) (12, 2, 2, 2, 2) with 2 other elements: 2
  Statement 10 (v) (12, 2, 2, 2, 2) with 2 other elements: largest N': 3936
  Statement 10 (v) (12, 2, 2, 2, 2) with 2 other elements: largest number at the higher levels: 256
  Statement 10 (v) (12, 2, 2, 2, 2) with 2 other elements: largest number outside Pure, A and the higher levels: 4
  Statement 10 (vi) (13,1,1,1,1) and (1,1,1,1,1): 1
  Statement 10 (vi) (13,1,1,1,1) and (1,1,1,1,1): largest N': 3854
  Statement 10 (vi) (13,1,1,1,1) and (1,1,1,1,1): largest number outside Pure and A: 2
  Statement 10 (vii): not heavy with N5 > 2772: 5
  largest N5 + N7 among the multisets that are not heavy: 4612
  largest N7 among the multisets that are not heavy: 3432
  multisets: 12
  not heavy: 12
  the largest |N'| met among the multisets that are not heavy: 4614 at (1925, [0, 0, 461, 461, 845, 845, 1690, 1690, 1710, 1710, 1730, 1730, 1750, 1750, 1845, 1845, 1865, 1865, 1885, 1885, 1905, 1905], {'F0': 705432
```

`nh22-five2-24.out`:

```
mode five2 seed 24: all assertions passed
  (i): not heavy with N5 > 3552: 336
  Statement 10 (v) (10, 4, 2, 2, 2) with 2 other elements: 575
  Statement 10 (v) (10, 4, 2, 2, 2) with 2 other elements: largest N': 4064
  Statement 10 (v) (10, 4, 2, 2, 2) with 2 other elements: largest number at the higher levels: 192
  Statement 10 (v) (10, 4, 2, 2, 2) with 2 other elements: largest number outside Pure, A and the higher levels: 0
  Statement 10 (v) (12, 2, 2, 2, 2) with 2 other elements: 592
  Statement 10 (v) (12, 2, 2, 2, 2) with 2 other elements: largest N': 3936
  Statement 10 (v) (12, 2, 2, 2, 2) with 2 other elements: largest number at the higher levels: 256
  Statement 10 (v) (12, 2, 2, 2, 2) with 2 other elements: largest number outside Pure, A and the higher levels: 4
  Statement 10 (vi) (13,1,1,1,1) and (1,1,1,1,1): 1221
  Statement 10 (vi) (13,1,1,1,1) and (1,1,1,1,1): largest N': 3946
  Statement 10 (vi) (13,1,1,1,1) and (1,1,1,1,1): largest number outside Pure and A: 2
  Statement 10 (vii): not heavy with N5 > 2772: 2871
  heavy: 8
  largest N5 + N7 among the multisets that are not heavy: 4612
  largest N7 among the multisets that are not heavy: 550
  multisets: 3731
  the largest |N'| met among the multisets that are not heavy: 4614 at (1925, [27, 117, 182, 252, 372, 477, 537, 542, 557, 62
```

- `nh22-five-21`: all assertions passed; multisets: 3747, heavy among them: 0; not heavy with N5 > 3552: 1921; with N7 > 2796: 0; with N5 > 2772 (Statement 10 (vii)): 0; largest N5 + N7: 4612; largest N7: 512; largest |N′| that is not heavy: 4614.
- `nh22-seven-22`: all assertions passed; multisets: 9716, heavy among them: 135; not heavy with N5 > 3552: 0; with N7 > 2796: 518; with N5 > 2772 (Statement 10 (vii)): 0; largest N5 + N7: 3432; largest N7: 3432; largest |N′| that is not heavy: 3684.
- `nh22-climb-23`: all assertions passed; multisets: 6320, heavy among them: 15; not heavy with N5 > 3552: 1342; with N7 > 2796: 7; with N5 > 2772 (Statement 10 (vii)): 0; largest N5 + N7: 4612; largest N7: 3432; largest |N′| that is not heavy: 4612; climbs: 53, largest |N′| and largest |N′| + min(N5, N7) at the end of a climb: 4612, 4496.
- `nh22-climb-25`: all assertions passed; multisets: 4871, heavy among them: 6; not heavy with N5 > 3552: 720; with N7 > 2796: 1; with N5 > 2772 (Statement 10 (vii)): 1424; largest N5 + N7: 4612; largest N7: 3432; largest |N′| that is not heavy: 4614; climbs: 40, largest |N′| and largest |N′| + min(N5, N7) at the end of a climb: 4614, 5060.
- `nh22-five-26`: all assertions passed; multisets: 1488, heavy among them: 0; not heavy with N5 > 3552: 735; with N7 > 2796: 0; with N5 > 2772 (Statement 10 (vii)): 1064; largest N5 + N7: 4612; largest N7: 512; largest |N′| that is not heavy: 4614.
- `nh22-seven-27`: all assertions passed; multisets: 3903, heavy among them: 51; not heavy with N5 > 3552: 0; with N7 > 2796: 209; with N5 > 2772 (Statement 10 (vii)): 0; largest N5 + N7: 3432; largest N7: 3432; largest |N′| that is not heavy: 3684.
- `nh22-blocks-28`: all assertions passed; multisets: 1652, heavy among them: 163; not heavy with N5 > 3552: 0; with N7 > 2796: 0; with N5 > 2772 (Statement 10 (vii)): 0; largest N5 + N7: 1848; largest N7: 512; largest |N′| that is not heavy: 1848.
- `nh22-seven-29`: all assertions passed; multisets: 2774, heavy among them: 35; not heavy with N5 > 3552: 0; with N7 > 2796: 148; with N5 > 2772 (Statement 10 (vii)): 0; largest N5 + N7: 3432; largest N7: 3432; largest |N′| that is not heavy: 3434.
- The five numbers of Statement 8 (i′) in the run `nh22-five-21` (the largest |N′| met for H ∪ {u, u′} under (4,4,4,4,4), (6,4,4,4,2), (6,6,4,2,2), (8,4,4,2,2), (8,6,2,2,2), in this order): 4614 4354 4114 4098 3874.


**(4) Thirteen elements** (`o13.py`, output `o13-32.out`, whole; a first run, `o13-31`, stopped on an error of R16a's builder for thirteen elements, a draw that the program now skips):

```
seed 32: 121394 multisets of thirteen elements on moduli prime to 15, 59507 of them with a bad signing; asserted: every bad signing has |sum| 7, 11 or 13
bad signings by (|sum|, primes of the divisor) (half counts, one for each divisor): [((7, (7,)), 146218), ((7, (7, 11)), 369), ((7, (7, 11, 17)), 8), ((7, (7, 13)), 453), ((7, (7, 17)), 156), ((11, (7, 11)), 53686), ((11, (11,)), 96896), ((11, (11, 13)), 10), ((11, (11, 17)), 11), ((13, (7, 11, 13)), 1), ((13, (7, 13)), 159), ((13, (11, 13)), 20), ((13, (13,)), 24570)]
```


**(5) The two counters against each other** (`xcheck.py` on `xcheck.in`, output `xcheck.out`, whole): the multisets that the text names; twenty elements: |N′|, |Exc| and the table of the signings with two minimal divisors by `cnt22` and by `lib18`; twenty-two elements: |N′| by both.

```
twenty, n = 455, A = [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]: |N'| = 2054, |Exc| = 2 by both programs; signings with at least two minimal divisors (|sum|, minimal divisors): [((20, (5, 91)), 2)]
twenty, n = 5005, A = [629, 1716, 1574, 884, 143, 3639, 4164, 1980, 4234, 4899, 3149, 3254, 4374, 4914, 2659, 572, 2589, 489, 4134, 3429]: |N'| = 58, |Exc| = 2 by both programs; signings with at least two minimal divisors (|sum|, minimal divisors): [((6, (55, 91)), 2)]
twenty, n = 5005, A = [4340, 2695, 4718, 4991, 4585, 3010, 3717, 1820, 3145, 3695, 2859, 4655, 3325, 1715, 3255, 3535, 340, 1750, 3750, 2430]: |N'| = 38, |Exc| = 2 by both programs; signings with at least two minimal divisors (|sum|, minimal divisors): [((18, (65, 77)), 2)]
twenty, n = 5005, A = [1189, 143, 2694, 2204, 2939, 715, 3861, 1679, 3432, 4794, 4689, 4584, 3674, 2904, 3184, 4004, 2574, 4444, 3674, 4164]: |N'| = 106, |Exc| = 8 by both programs; signings with at least two minimal divisors (|sum|, minimal divisors): [((6, (55, 91)), 4), ((18, (65, 77)), 4)]
twenty, n = 5005, A = [3500, 1330, 2573, 2205, 3145, 3860, 2485, 3145, 4165, 2310, 3920, 2065, 285, 2001, 3325, 142, 2275, 1429, 4725, 3290]: |N'| = 106, |Exc| = 8 by both programs; signings with at least two minimal divisors (|sum|, minimal divisors): [((6, (55, 91)), 4), ((18, (65, 77)), 4)]
twenty, n = 455, A = [105, 285, 25, 35, 91, 301, 371, 441, 154, 224, 434, 84, 428, 168, 233, 413, 272, 112, 402, 147]: |N'| = 2054, |Exc| = 2 by both programs; signings with at least two minimal divisors (|sum|, minimal divisors): [((20, (5, 91)), 2)]
twenty-two, n = 1925, B = [0, 0, 461, 461, 845, 845, 1690, 1690, 1710, 1710, 1730, 1730, 1750, 1750, 1845, 1845, 1865, 1865, 1885, 1885, 1905, 1905]: |N'| = 4614 by both programs
twenty-two, n = 35, B = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 7, 9, 19, 21, 24, 28, 29, 34]: |N'| = 3432 by both programs
twenty-two, n = 35, B = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 5, 8, 10, 20, 22, 25, 29, 30]: |N'| = 3432 by both programs
twenty-two, n = 175, B = [0, 0, 6, 20, 25, 25, 41, 50, 50, 55, 75, 75, 76, 90, 100, 100, 111, 125, 146, 150, 150, 160]: |N'| = 3854 by both programs
twenty-two, n = 875, B = [0, 0, 10, 10, 50, 50, 100, 100, 145, 145, 251, 251, 255, 255, 380, 380, 515, 515, 525, 525, 575, 575]: |N'| = 4064 by both programs
all equal (asserted)
```

**Clause by clause: does a program of mine ASSERT it?**
- Statement 1: asserted by `o13.py` on thirteen elements at moduli prime to 15 (the sums; the counts are in (4)).
- Statement 2: (L) asserted for every signing; (P): the sums by the largest prime of the least divisor and "7 divides it" asserted; the exponents (l_1, a, c) not asserted. The kinds 11 and 13 are few (the numbers "of the kinds 7, 11, 13" in (2)).
- Statement 3: (I), (II), (III) asserted for every signing of N′ of every multiset of the runs; |Exc| ≤ 120 asserted and far from met (12 in the first referee's multiset, counted by me after the reports; my own runs met 8; after the reports |Exc| ≤ 26 is asserted too). (I)'s exception is met (minimal divisors {5, 91}, {25, 91}); a signing bad at a power of 5 with two minimal divisors and not twenty equal signs is asserted not to occur and did not. (IV): counts ((2) and (5)).
- Statement 4: (1), (2), (3) asserted (in the runs after `tmpl-12`; before, in the weaker form of part 7). Met: 2178 and 2048, 1928, 1920, 1808 under the five lists (run `h20-13`); outside them the largest value met is 1904 (run `two5-17`, "largest N′ + Exc outside H20"; in that run no multiset has Exc not empty, and 1904 is T20's number for the list (10,4,2,2,2), which that family builds); in the runs that have multisets with Exc not empty the value outside H20 is at most 1680, so the sum 1906 + 120 of (3) is far from met.
- Statement 5: not tested.
- Statement 6: the table asserted by `tab7.py`; for multisets only through Statement 8 (ii) and the by-product.
- Statement 7: the table asserted by `tab7.py`.
- Statement 8: (i), (i′) (as an equality of sets), (ii), and 6780 asserted. The five numbers of (i′) are all met (the last line of (3)); (ii) is met by multisets with |N_7| = 3432. The by-product |N_7| ≤ 3432: asserted in the last two runs of the family with large numbers at 7 and of `blocks` (`blocks-28`, `seven-29`); met with 3432. The sum of (iii) is NOT probed: in no multiset of the runs are |N_5 \ F_0| and |N_7 \ F_0| both large ("largest N5 + N7" in (3): at most 4612, with N_7 = 512 of the kind "bad at 7^l"; the climbs for |N′| + min(N5, N7) ended at 5060 at most).
- Statement 9: 8206 asserted; N22's ten numbers not asserted here.
- Statement 10: (iv) (equality of sets), (v), (vi), (vii) and 6000 asserted in the runs from `five2-24` on; the exceptional signings occur (4 for (12,2,2,2,2); for the two odd groups I met 2 of the 4 that (vi) allows, the two others lay in A(B)); 192 and 256 at the higher levels are met (the block `nh22-five2-24.out`).

**(6) After the reports.** The three programs were patched once (`patch_after.py`); every run below asserts everything that the earlier runs asserted, and in addition:
- `exc20.py`, for every signing of N′ of every multiset. Statement 11: (a) no signing is bad at a divisor with the three primes 7, 11, 13 all of whose levels are live, and the least divisor prime to 5 has not these three primes; (b) (Y), (Y2) for every pair of divisors p^i·t, q^j·t of the modulus: a signing bad at both is bad at t, and for t = 1 there is none; (c) every minimal divisor has one of the eight sets of primes {5}, {7}, {5, 7}, {7, 11}, {5, 11}, {7, 13}, {5, 13}, {5, 17} (its exponents are not asserted); (d) the sums at every divisor q^l·5^k with level l of q live ((N) is not asserted). Statement 12: at most two minimal divisors; two only in the types (α), (β), (γ), told by the primes of the two and by |σ|; Lemma Z for every pair of divisors 7^a·5^k, q^b·5^(k′) of the modulus with k ≠ k′ and all four levels live; |Exc(A)| ≤ 26; |N′(A)| + |Exc(A)| ≤ 1932 outside the lists of H20.
- `nh22.py`, for every multiset that is not heavy. Statement 13: if N7 > 2540, then N5 = 0 and |N′| ≤ 3864. Statement 14: E2 as an equality of sets, with 3286; E3 (a), E3 (b) as an inclusion of sets, and the number of signings at the higher levels at most its bound; E4 and E5 (one class of twelve) as equalities of sets, with 1848 + 514; E5 (several classes): at most 1008 signings at 5^i; Theorem E: |N′| ≤ 4614.
- `tab7.py`, part (6) (it stands in the block (1) above): the numbers of Statement 13 for seven, twelve, fifteen and seventeen elements, and the split of the 197 structures by the cases of Statement 14 (asserted: 10 heavy, 18 of E3, 1 for (v) with (12,2,2,2,2), 32 of E2, 1 of (vi), 1 of E4, 1 of E5, 60 with one odd full group and no signing, 73 left, each of these with at least two full groups and at most 1512).
New families: `zq` (twenty elements: two live levels of 5 beside 7 and 11 or 13, in a third of the draws modulo 121 or 169 with pairs outside the full group; a signing planned to be bad at q^l·5 and not at 5); `e22` (twenty-two elements: the structures of E2 to E5 at the second level of 5, with 125 for the higher levels). Named: the first referee's two multisets and the second referee's multiset on Z_9625. Of each run the lines on the multisets and the lines that begin "after:" (what the new assertions met):

`exc20-named2.out`:

```
the first referee's multiset with |Exc| = 12 (R16a's A_X with two more copies of 3430) 5005 [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430] N' = 90 Exc = 12 classes {5: (16, 1, 1, 1, 1), 7: (14, 1, 1, 1, 1, 1, 1), 11: (8, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1), 13: (6, 
the first referee's multiset with |N'| = 2074 and |Exc| = 2 (R16a's Remark E20' with classes (4,4,4,4,4) modulo 5) 5005 [1001, 3003, 2926, 3850, 4137, 3423, 3710, 1995, 4284, 567, 3857, 1141, 427, 4718, 715, 2431, 1144, 1859, 2574, 2288] N' = 2074 Exc = 2 classes {5: (4, 4, 4, 4, 4), 7: (14, 1, 1, 1, 1, 1, 1), 11: (10, 1, 1, 1, 
mode named seed 1: all assertions passed
  after: signings bad at some q^l 5^k, q = 11, 13, 17, level l live (half count, one for each divisor): 78
  multisets: 8
  multisets with Exc not empty: 5
  largest |Exc| met: 12 at (5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430], 90)
```

`exc20-zq-21.out`:

```
mode zq seed 21: all assertions passed
  after: Lemma Z: pairs of divisors 7^a 5^k, q^b 5^k2, k != k2, all levels live (one for each multiset): 1946
  after: Lemma Z: signings bad at one divisor of such a pair (half count): 6156
  after: signings bad at some q^l 5^k, q = 11, 13, 17, level l live (half count, one for each divisor): 17949
  multisets: 3840
  largest |Exc| met: 0 at None
```

`exc20-plan-22.out`:

```
mode plan seed 22: all assertions passed
  after: signings bad at some q^l 5^k, q = 11, 13, 17, level l live (half count, one for each divisor): 17748
  multisets: 1075
  multisets with Exc not empty: 922
  largest |Exc| met: 8 at (5005, [2205, 2870, 315, 505, 1785, 350, 2221, 2364, 4375, 3640, 2310, 4305, 648, 4725, 2001, 2001, 4080, 3937, 2345, 3290], 86)
```

`exc20-h20-23.out`:

```
mode h20 seed 23: all assertions passed
  after: signings bad at some q^l 5^k, q = 11, 13, 17, level l live (half count, one for each divisor): 0
  multisets: 1215
  multisets with Exc not empty: 37
  largest |Exc| met: 2 at (2275, [1932, 532, 1232, 207, 1547, 497, 2222, 597, 287, 1637, 1337, 2212, 1967, 1442, 1267, 792, 1377, 1827, 1127, 252], 2054)
```

`exc20-two5-24.out`:

```
mode two5 seed 24: all assertions passed
  after: Lemma Z: pairs of divisors 7^a 5^k, q^b 5^k2, k != k2, all levels live (one for each multiset): 12
  after: Lemma Z: signings bad at one divisor of such a pair (half count): 0
  after: signings bad at both divisors of a pair p^i t, q^j t, and then at t (half count, one for each pair): 965
  after: signings bad at some q^l 5^k, q = 11, 13, 17, level l live (half count, one for each divisor): 0
  multisets: 1168
  largest |Exc| met: 0 at None
```

`nh22-named2.out`:

```
ADDED AFTER THE REPORTS: the second referee's multiset with 4066 (Statement 10 (v)): the multiset on Z_875 above with one residue modulo 11 for each of its eleven pairs n = 9625 B = [0, 0, 575, 575, 2001, 2001, 2675, 2675, 2770, 2770, 4385, 4385, 5350, 5350, 7255, 7255, 7525, 7525, 8255, 8255, 8390, 8390] {'F0': 705432, 'Nprime': 4066, 'pure5': 3552, 'a': 514, 'pure7': 512, 'N5': 3552, 'a5': 0, 'N7': 512, 'a7': 512, 
mode named seed 1: all assertions passed
  Statement 10 (vii): not heavy with N5 > 2772: 7
  after: E3: largest N': 4614
  after: E3: largest number at the higher levels (outside Pure and A): 192
  after: E3: one even full group at the lowest level, largest + least size <= 12: 5
  after: Statement 13: N7 > 2540: 6
  after: largest N7 when N5 > 0: 550
  largest N5 + N7 among the multisets that are not heavy: 4612
  largest N5 among the multisets that are not heavy: 4100
  largest N7 among the multisets that are not heavy: 3432
  multisets: 14
```

`nh22-e22-31.out`:

```
mode e22 seed 31: all assertions passed
  Statement 10 (vii): not heavy with N5 > 2772: 142
  after: E2: largest N': 3284
  after: E2: two odd full groups that are all of B: 643
  after: E3: largest N': 4612
  after: E3: largest number at the higher levels (outside Pure and A): 256
  after: E3: one even full group at the lowest level, largest + least size <= 12: 953
  after: E4: (1^5), (11,1^4) and two: 341
  after: E4: largest N': 2362
  after: E5 (one class): largest N': 2362
  after: E5 (several classes): largest number at 5^i: 1008
  after: E5: (1^5), (1^5) and one class of twelve: 351
  after: E5: (1^5), (1^5) and twelve in several classes: 296
  after: largest N7 when N5 > 0: 512
  largest N5 + N7 among the multisets that are not heavy: 4612
  largest N5 among the multisets that are not heavy: 4100
  largest N7 among the multisets that are not heavy: 512
  multisets: 2702
```

`nh22-seven-32.out`:

```
mode seven seed 32: all assertions passed
  after: Statement 13: N7 > 2540: 357
  heavy: 29
  largest N5 + N7 among the multisets that are not heavy: 3432
  largest N5 among the multisets that are not heavy: 0
  largest N7 among the multisets that are not heavy: 3432
  multisets: 2342
```

`nh22-five2-33.out`:

```
mode five2 seed 33: all assertions passed
  Statement 10 (vii): not heavy with N5 > 2772: 812
  after: E3: largest N': 4612
  after: E3: largest number at the higher levels (outside Pure and A): 192
  after: E3: one even full group at the lowest level, largest + least size <= 12: 519
  after: largest N7 when N5 > 0: 550
  largest N5 + N7 among the multisets that are not heavy: 4612
  largest N5 among the multisets that are not heavy: 4100
  largest N7 among the multisets that are not heavy: 550
  multisets: 1056
```

`nh22-climb-34.out`:

```
mode climb seed 34: all assertions passed
  Statement 10 (vii): not heavy with N5 > 2772: 733
  after: E3: largest N': 4100
  after: E3: largest number at the higher levels (outside Pure and A): 0
  after: E3: one even full group at the lowest level, largest + least size <= 12: 555
  after: Statement 13: N7 > 2540: 2
  after: largest N7 when N5 > 0: 550
  heavy: 8
  largest N5 + N7 among the multisets that are not heavy: 4100
  largest N5 among the multisets that are not heavy: 4100
  largest N7 among the multisets that are not heavy: 2772
  largest value at the end of a climb (|N'| + min(N5, N7)): 4404
  largest value at the end of a climb (|N'|): 3600
  multisets: 2502
```

`xcheck2.out` (the three multisets named after the reports, by both counters):

```
twenty, n = 5005, A = [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]: |N'| = 90, |Exc| = 12 by both programs; signings with at least two minimal divisors (|sum|, minimal divisors): [((6, (55, 91)), 6), ((18, (65, 77)), 6)]
twenty, n = 5005, A = [1001, 3003, 2926, 3850, 4137, 3423, 3710, 1995, 4284, 567, 3857, 1141, 427, 4718, 715, 2431, 1144, 1859, 2574, 2288]: |N'| = 2074, |Exc| = 2 by both programs; signings with at least two minimal divisors (|sum|, minimal divisors): [((20, (5, 91)), 2)]
twenty-two, n = 9625, B = [0, 0, 575, 575, 2001, 2001, 2675, 2675, 2770, 2770, 4385, 4385, 5350, 5350, 7255, 7255, 7525, 7525, 8255, 8255, 8390, 8390]: |N'| = 4066 by both programs
all equal (asserted)
```

**After the reports: clause by clause, and whether each constant is met** (the numbers are in the lines "after:" above).
- Statement 11 (a): asserted; (b): asserted for every pair of divisors of every modulus; signings of N′ that are bad at both divisors of such a pair, and then at the common cofactor, occur in the run `two5-24` (its line "after: signings bad at both divisors of a pair"); in the other runs after the reports none occurs, so there the assertion is empty; (c): asserted for every minimal divisor (the sets of primes; not the exponents); (d): the sums asserted for every signing bad at a divisor q^l·5^k with level l live (the lines "after: signings bad at some q^l 5^k"); (N) not asserted.
- Statement 12: "at most two" and the three types asserted for every signing; all three types are met (run `plan-22`: (β) and (γ); the named multisets: (α)); |Exc| ≤ 26 asserted, the largest value met is 12 (the first referee's multiset); 1932 asserted and far from met. Lemma Z: asserted for every pair of divisors of its form with all levels live; the run `zq-21` has such pairs in the multisets and signings bad at one divisor of a pair counted in its two lines "after: Lemma Z", and none bad at both; its case k < k′ is not probed by a planned signing (part 7).
- Statement 13: asserted; multisets with N7 > 2540 occur in the run `seven-32` (its line "after: Statement 13"), all with N5 = 0; the largest N7 in a multiset with N5 > 0 is in the lines "after: largest N7 when N5 > 0" (512 in the run `e22-31`).
- Statement 14: E2 asserted as an equality of sets (largest |N′| met 3284; the bound is 3286); E3 (a), (b) asserted, 256 signings at the higher levels met (the bound for ((2^5); 12)), largest |N′| met 4612 in the run `e22-31` and 4614 on the named multisets; E4 and E5 (one class) asserted as equalities of sets, and their 1848 + 514 = 2362 is met; E5 (several classes): 1008 is met; Theorem E: 4614 asserted for every multiset that is not heavy in every run after the reports, and met.
- The three counts asked for: |Exc| = 12 with |N′| = 90; |N′| = 2074 with |Exc| = 2; |N′| = 4066 on Z_9625: each by `cnt22` and by `lib18` (`xcheck2.out`), and asserted in the runs `named2`.

## 4. What is used from the texts, and whether I read its proof

- **Q3**: (F1), (F2), (F3), the two trivial facts, Lemma G: statements read in `quarter/three/result.md`; of the proofs only Lemma G's line.
- **N1**: (8.3), (8.4): as T20's and N22's "Given" lists quote them; N1 not opened.
- **R14a**: (Z), (D7): statements read in place; proofs not read.
- **T18**: Tool 1 and Fact E: statements read in place; proofs not read.
- **T20**: Fact E14, Lemma F7, Lemma C20, Lemma N20, Remark R1, Tool 2′: statements and proofs read (the proof of Remark R1 is the model of Statement 8 (ii)); of Lemma N20 (b) I use the numbers 1904 and 1842, of Remark R1 the number 1906 (the first referee's remark there; by T20's head read as new by one other referee).
- **R16a**: "Setting and words", the small facts (O⁺), (O⁺c), (★1), (★2) with their proofs; Fact E18⁺, Lemma U18, Fact E20, Lemma N20h, Remark E20′: statements and proofs read (Lemma U18's proof is the model of Statement 3; the proofs of Fact E20 (ii) and Remark E20′ are written out again as Statement 2 (P)); Remark U20 and Remark X: statements read; Lemma I20: statement and the proof of (a) read (Statement 5 is conditional on it for twenty-two); Proposition 1: statement and proof read.
- **T17**: Lemma B17 (B5): statement and proof read; "heavy at 5" looked up in its part 0.
- **T21**: Tool B: statement read; proof not read. Remark 22: read (it says which steps of the proof for the setting M fail at twenty-two elements: 11 with two full groups or with (2^11), 13 with a piece of eleven elements; nothing here uses it, and N22's lemmas, which I take, are the ones that treat these).
- **N22**: Lemma S22, Lemma F22, Lemma A22, Lemma N22, Proposition O6, Remark D: statements read; the proof of Remark D read; of the proof of Lemma C22 the paragraph "The numbers", the case q = 7 (all of it) and the end of the case q = 5 (from "So more than 4100 needs a heavy list") read, the two-level argument for 5 not read (I use its statement: 3552 in Statement 8, the list of the structures in Statement 10); its `tab22.out` read and held against my `tab7.out` by eye (the entries that both print agree: the twelve numbers at 7 from the top, W(R), the ten heavy numbers, the next eight numbers at 5, the two-level sums).
- **The plan** (`round22/plan/plan22.md`): read whole. I lean on it for nothing that is proved here; from it are the leads: the form of (b) ("4100 + (the third number at 7) + 432"), the number 7564 that the main row would need, and the two questions of (a).
- **Programs of others, copied into my folder and used**: N22's `cnt22.py` (the exact counter; its own tests against a count from the definition are in its `__main__`; I ran none of them again) and `build22.py`; R16a's `lib18.py` (a second exact counter, used for the cross-check of part 3) and the builders of its `u18.py` (as `gen20.py`, head changed as its first lines say).
- **After the reports**: the two reports (`round22/report-referee-u20a.md`, `round22/report-referee-u20b.md`) read whole; of the referees' folders I saw the lists of file names and opened no file. The sections 5 of the two reports are quoted in part 2 and were checked line by line. T20's Remark R2 (1840) and the sentence of Lemma C20 (5) that Tool 1's numbers for the heavy lists are exact: statements read before. N22's Lemma N22 (b) with "7128 in place of 7144 given R14a's Fact E16": statement read. O23's Proposition R4 (3466 "per level"): the second referee's word; O23 not opened. The two row texts named in part 0: not read; what part 0 says of them is the coordinator's.

## 5. Whose is what

- **The questions** (what is true of the minimal divisors at twenty; Exc under (6,4,4,4,2); a bound for N′ outside the heavy lists below 7998) are the brief's and the plan's. The plan also has the lead for (b): T20's Remark R1 one size up with "the third number of N22's list at 7".
- **Statement 1** (thirteen elements): R16a's (O⁺) with thirteen added; the argument is R16a's proof of (O⁺) with the two cases that thirteen elements add. I did not find it in a text, and I did not search all of them: the string "±13" does not occur in R16a, R14a, R10, T20 (grep); it occurs in T15, T17, T19, T21, K21, T23, K23 (the texts of the odd sizes, where 13 is a prime of the setting M), which I did not open for it.
- **Statement 2**: (P) is R16a's (the proofs of its Fact E20 (ii) and Remark E20′; the first referee's there for the sums), written out; (L), the least divisor prime to 15 for twenty elements, is R16a's Fact E18⁺ (ii) one size up; R16a does not state it for twenty; the two lines that draw it from (P) are mine.
- **Statement 3**: (I) is R16a's Lemma U18 (I) with its proof; what is new is the exception (twenty equal signs with the kind 13), which R16a's Remark U20 (its first referee's) shows by one multiset, and the three cases that twenty elements add to the proof (fourteen elements by T20's Fact E14, thirteen by Statement 1, two full groups (2,2,2,2,2)). (II) is Lemma U18 (II) with T20's Lemma F7 in the place of Q3's Remark 6.1 and N_17 added; the number 120 is the sum of T20's three numbers. (III) is Lemma U18 (III) and Lemma N20h's proof; that Exc(A) = ∅ under (6,4,4,4,2) is the plan's question ("whether Exc(A) is empty for (6,4,4,4,2) I do not know"), and the plan already has the reason by the sums ("the signings at the power of 5 have sums ±10 and those at divisors prime to 15 have sums ±14, ±4, ±18, ±6 or ±20 (R16a's Remark E20′), so that clash cannot occur there"); what the plan lacked is that a minimal divisor 5^k·m with m > 1 does not occur, which is R16a's Lemma N20h's proof. (IV): the multiset on Z_455 is R16a's first referee's; the kinds {55, 91} and {65, 77} are R16a's (Lemma U18 (IV), Remark X (c) names them for twenty elements); the multisets with them here were met by R16a's builder `planned`.
- **Statement 4** and **Statement 5**: mine, by putting Statement 3 beside T20's and R16a's numbers; that a signing η with two signings of S has opposite signs on P is in R16a's proof of Lemma I20 (a) ("τ = 0, both pairs have opposite signs"); R16b's Proposition 1 says, by the plan, that η is "one-to-one on the signings with τ ≠ 0", which is the same fact from the other side.
- **Statement 6**: N22's (proof of Lemma C22 (7)); the table by a program of my own gives N22's numbers.
- **Statement 7**: N22's table of Tool 1 (its `tab22.out`, line "every other structure, from the top"), computed again.
- **Statement 8**: (ii) is T20's Remark R1 (its first referee's argument) one size up, as the plan proposed; the plan expected "4100 + (the third number) + 432" = 7328. (i) and (i′), which bring the sum to 6780, are R16a's Lemma N20h's argument for twenty elements with two more elements; I did not find them in a text (N22's part 3 has the count 4614 for its multisets C12 and no bound of this kind). The number 6780 is mine and crude. The by-product (at most 3432 at 7) is a line of the same proof; N22 has 3466 for it and says "Crude for 3466: I do not claim that it is attained". Statement 10 is the same argument for further structures of 5 (with the sets T(B, i) and T″ of T20's and N22's proofs for the lists with a class of ten or twelve); the number 6000 is mine and crude.
- **The tests**: the counter is N22's, the builders `blocks`, `tmpl`, `planned` are R16a's; the families `h20`, `two5`, `climb` (twenty), `five`, `seven`, `five2`, `climb` (twenty-two), the test of thirteen elements, the table program and the cross-check are mine.
- **After the reports.** Statements 11 and 12 are the first referee's (its E1 to E5 with (R), (Y), (Y2), (D), (N), (S) and Lemma Z); mine in them: the check, the count 1 + 4 in Statement 11 (a), and the wording. The lead for 26 stood in my part 7 as returned ("which would give |Exc(A)| ≤ 26"), with the case t = 5^k of the referee's (Y); the proof is the referee's. Statement 13 is the second referee's (its E1 and (D′)); the number 5744 and the lead (the three structures, "with one more step") stood in my part 7 as returned; the step for ((16,1^6); 0) between 2541 and 2796 signings is mine. Statement 14 is the second referee's (its Theorem E with E2 to E5); mine: the case list held against my table (the referee's "133 structures left" are 73 and 60 in my table). The multisets with |Exc(A)| = 12 and with |N′| = 2074 are the first referee's; the count 4066 on Z_9625 is the second referee's, on my multiset of Z_875 with residues modulo 11. That the by-product should be a clause of its own ((B7)), and where it stands against N22 and O23, are the second referee's words. That Statement 10 (iv) and half of (v) are one argument, and that "no level below i is live" follows at once at the lowest level with a signing, are the second referee's (its change 7; both are in its E3).

## 6. What I am least sure of, in the order in which a referee should attack

1. **Statement 10** (6000), written second and faster than the rest. Attack: (iv), the live levels below i when eight elements lie outside H (my claim: five classes modulo 5^k need four classes of exactly two elements, and then B is heavy with (14,2,2,2,2)); (vii), the two-level structures: I take the LIST from N22's Lemma C22 (5) as it stands and form the four numbers 2712, 1976, 2104, 2208 again (Tool 1 for the lower level plus the bound for the signings at higher levels); and the function `kind10` of `tab7.py`, which decides which of the 197 structures count as covered by (iv), (v), (vi). If Statement 10 falls, Statement 8 (6780) stands: it does not use it.
2. **Statement 2 (P)**, the case lists for the primes 11 and 13 (which sizes a subclass can have, "exactly one even size", and 7 | e″ in every case): everything in Statement 3 rests on the three disjoint sets of sums and on the least divisor prime to 15. It is R16a's argument, but I wrote it out again, and the test asserts it only on the multisets that the builders make (signings of the kinds 11 and 13 are few: the counts are in part 3).
3. **Statement 3 (I), the step 0 < k_2 < k**: the pairs of classes with thirteen and with fourteen elements (Statement 1; Fact E14), and the use of (★1) for the prime 5. The proof says that the configuration does not exist, so a test can only fail to meet it; and multisets with two live levels of 5 beside 7, 11, 13 are thin in my families (moduli with 25 or 125: some of R16a's list, the family `h20` in a fifth of its draws, a third of the climbs, and the family `two5`, which I made for this step and which met no signing of the kinds 11 and 13).
4. **Statement 3 (II)**: the tests met three kinds of signings with two minimal divisors only ({5^k, 91}, {55, 91}, {65, 77}). Two minimal divisors with a common prime (say 5·7·13 and 5·11) are not excluded by (II) when a prime q ≥ 11 is present, and the builder `planned` gives up when two plans use one prime: the families hardly probe them. The bound 120 does not depend on this; a description of Exc(A) would.
5. **Statement 8 (ii)**: that Tool B's number bounds |N_7(B) \ F_0| for EVERY full group with a single element (Statement 6), the use of T17's (B5) for the class of sixteen with one single element, and the step "A′ lies in one class modulo 5^(k_1)" (the numbers 350 and 1848).
6. **Statement 8 (i′) and Statement 10 (iv)**: R16a's argument for twenty elements with further elements outside the full group: the live levels of 5, and that {u, u′} must be one class.
7. **Statement 6**: N22's proof restated; the case of a further full group of 7 without a single element.
8. **Statement 5** is conditional on a lemma that a row text must state for twenty-two elements.
9. **The counters**: every test uses N22's `cnt22.py`; R16a's `lib18.py` agrees with it on the eleven multisets of `xcheck.in` (part 3), no more.

**After the reports: of what is new, in the order in which a second look should attack.**
1. **Statement 14, the case list of Theorem E**: that every structure of the lowest level of 5 with a signing falls under exactly one of E2, E3, E4, E5, Statement 10 (v) for (12,2,2,2,2), (vi) or the 73 "left" (my program asserts the split of the 197 structures, and that each of the 73 has at least two full groups); and the step "not on N22's two-level list, so one level has all the signings at powers of 5": it leans on N22's list being complete, whose proof I did not read.
2. **Lemma Z of Statement 12**, case (iii) (the congruence modulo 5 in Z[y] and γ = 0) and case (ii); the referee calls the lemma its least checked; I found no gap, in one reading.
3. **Statement 13**: my added step for ((16,1^6); 0), and the lists of the sizes of B in (a), (b), (c) with the three hypotheses of (D′).
4. **Statement 11 (c)**, the dichotomy (D): it fails for ten elements (the referee says so), and what carries it is that every derived multiset has at most nine or exactly eleven elements.
5. **The tests of what is new** are short runs of mine (one to three minutes each); Lemma Z's case k < k′ is not probed by a planned signing (part 7).

## 7. What I tried that failed, what is not done, slips

- **As returned: no better bound for |Exc(A)| than 120** (after the reports: 26, Statement 12, the first referee's, which proves what I tried here: its (Y) is the general form of my remark on 5^k·7^l and 5^k·11^a; the largest value lies between 12 and 26). I tried to show that every signing of Exc(A) is of the kind 11 or 13 at divisors prime to 15, which would give |Exc(A)| ≤ 26 and fits everything the tests met (the three kinds of part 3; the largest |Exc(A)| met in my runs was 8; a multiset with |Exc(A)| = 12 exists, the first referee's). I can exclude two minimal divisors 5^k·7^l and 5^k·11^a with one and the same k (a pair of classes of unequal sums at level k would carry a signing of at most seventeen elements bad at a power of 7 and at a power of 11, whose sum would be divisible by 77, by (Z)); I could not exclude the general case, and I state nothing of it. So there is no description of the signings with two minimal divisors beyond Statement 3.
- **As returned: the largest |N′| outside the heavy lists was not determined** (after the reports: it is 4614, Statement 14, the second referee's; and the 5744 named below is proved, Statement 13, the second referee's with one step of mine): between 4614 (met; Statement 8 (i′) shows it is the most for H ∪ {u, u′}) and 6000 (Statement 10; 6780 by Statement 8 alone). What I see and did NOT prove: the three next structures of 7, ((11,6,1^5); 0), ((11,4,3,1^4); 0), ((14,3,1^5); 0), go as the two of Statement 8 (ii), with one more step (a multiset with a full group of 5 that has a class of one element and sizes of both parities, and further elements outside that group, has no signing outside F_0 bad at a power of 5 when no lower level is live); that would put 2540 in the place of 2796 and give 5744. Below that the list at 7 goes on (2540, 2540, 2520, 2450, 2450, 2286, 2286, … , all above the 1864 of the structures with elements outside the group), and the list at 5 has the two odd structures with 2772: a bound near 4614 needs another idea (a trade between the two primes, not a sum of single bounds).
- **What the numbers mean for the rows** (my arithmetic, checked by a shell command, from the plan's table; the plan's numbers are its own): with the Rules' numbers for "II other" and III, the multisets that are not heavy would close the rows (14,4,4), (10,8,4), (12,6,4) outright if |N′| were at most 6030, 5142, 4894 (131498 − 100100 − 3264 − 22104; 131498 − 100800 − 4532 − 21024; 131498 − 100980 − 3400 − 22224). 6000 is below the first of these and not below the two others. For the main row the plan's arithmetic needed about 7564 (7412 if the class of eighteen exceeds 8432 by 166): both numbers here are below.
- **The twenty minutes of exact counting at the start**: I counted the record's two sub-multisets C ∪ P of twenty elements at the divisors prime to 3 (|N′| = 2048 and Exc empty for each: part 3), R16a's multiset of Remark U20, and then went to the families. I counted no multiset of twenty-two elements at ALL divisors (with the powers of 3): my role is about divisors prime to 3; so nothing here bears on whether some multiset has more than 836930 bad signings, and I looked for none.
- **Not done**: no test of Statement 5 (it is conditional and about the row). No written proof for the three structures named above. The families for twenty-two elements are built ones and climbs from them; the one family that is not built towards a structure of the statements (`blocks`, R16a's random blocks) met at most 1848 signings of N′ in a multiset that is not heavy, so it tests the bounds little.
- **Slips of process.** (1) Once, while two test runs were going, I ran a short Python script that edited `exc20.py` (through the wrapper): three processes of mine for about a second (the rule is two). (2) An assertion of my own table program failed at its first run for part (5) (I had the two full groups of (vi) in the wrong order in the key); fixed; no number changed. (3) The assertions of the test programs grew while the runs went: the runs `exc20-plan-11`, `exc20-tmpl-12` asserted the corollary in a weaker form (2180 under (4,4,4,4,4), 2048 elsewhere), and the runs `nh22-five-21`, `nh22-seven-22`, `nh22-climb-23` asserted Statement 8 only (the program as they ran it is kept as `nh22.as-run-21-22-23.py`; runs 21 and 22 ran it before the mode `climb` was added, with the same `check` and builders); the later runs assert everything that part 3 lists. (4) I wrote the assertion of the by-product (|N_7| ≤ 3432) into `nh22.py` while a chain of its runs was going; the run `seven-27` started in the same second, so I do not know whether it had the line; `blocks-28` and `seven-29` have it. (5) Part files of this text were patched in place with the editor and `sed` (single sentences); `result.md` itself is put together by a shell script (`mk.sh`), which copies the outputs and types no number.
- **After the reports: what I could not do, and what is left.** (1) The largest |Exc(A)| is not determined (between 12 and 26). (2) Lemma Z is probed by signings planned to be bad at q^l·5 in multisets in which level 2 of 5 is live too (my family `zq`; this is its case k > k′, and moduli with 121 and 169 are among them); for its case k < k′ (a signing bad at q^l·5^(k′) with k′ the higher of two live levels of 5) I built no planned signing: in my recipe such a signing keeps all elements but at most three pairs in one class modulo 5, so the lower level is not live. By its report the first referee's runs `two5p` and `lift` probe Lemma Z as well. (3) Statement 5 is still untested. (4) The corollary of the second referee's Theorem E on who has exactly 4614 (under Lemma A22's last clause) I did not check and do not state. (5) The first referee's offer to assert the exponents l_1, a, c of Statement 2 (P) in my own program: not done (its program asserts them). (6) Slips of process after the reports: none that I know of; the three programs were changed by one patch script (`patch_after.py`; the programs as returned are kept as `*.as-returned.py`), and every run after the reports was made with the patched programs, one process at a time.

## 8. Changes after the two referees' reports (read by nobody)

The text as returned is `result.as-returned.md`; `result.changes-after-referees.diff` is the difference. Every numbered change of the two reports, with what I did:

**The first referee** (`report-referee-u20a.md`, Statements 1 to 5).
1. *The false sentence of arithmetic at the end of the proof of Statement 4*: **made as asked**, in the report's words.
2. *"The largest |Exc(A)| met is 8"*: **made** in Statement 3 (II) and (IV), part 0, part 3 and part 7 (part 6 had no such sentence): "A multiset with |Exc(A)| = 12 exists", the referee's on Z_5005; counted by me, with two programs: |N′| = 90, |Exc| = 12, six signings with minimal divisors {55, 91} and six with {65, 77} (part 3).
3. *Statement 4 (1): 2074 is attained*: **made**; the referee's example counted by me, with two programs: |N′| = 2074, |Exc| = 2.
4. *The hypothesis of T20's Lemma N20 (b) in the proof of Statement 4 (3), and T20's Remark R2*: **made as asked**.
5. *Offered.* "One of three" for "one of the four numbers": **taken as Statement 11 (a)**; Statements 2 and 3 keep their wording (they need less). The exponents l_1, a, c of (P): **not made** in my program (the referee's asserts them; part 3 says so). The 26 for 120: **taken as Statement 12**, after going through E1 to E5 and Lemma Z line by line, with 26, 1932 and "|S| ≤ |N′(A)| + 26" beside the numbers of Statements 3 (II), 4 (3) and 5.

**The second referee** (`report-referee-u20b.md`, Statements 6 to 10).
1. *The by-product as a numbered clause of Statement 8 with its own "Given", and (ii) with 3864*: **made**: clause (B7); (ii) now has 3864 where it had 3898.
2. *The "Given" lists*: **made**: Statement 6 now lists (F1), Lemma G (i) and (iii), (8.5) and says which W(R) the table has; Statement 8 lists the fact on two elements and no longer (F3).
3. *2796 is Tool B's number and is not attained*: **made** (Statement 6), with Statement 13 for the 2772.
4. *Statement 10 (v): 4066 is attained*: **made**; counted by me on Z_9625, with two programs: |N′| = 4066.
5. *Statement 9: each of the ten numbers beside its list, and 7128*: **made as asked**.
6. *Part 7: the 5744, and "exactly 4614"*: **made**: Statement 13 (the referee's E1, with one step added by me for ((16,1^6); 0)) and Statement 14 (the referee's Theorem E); part 7 says what stood as returned.
7. *Small.* One argument for (iv) and half of (v), and "no level below i is live" at once: **made otherwise**: Statement 10 keeps its two proofs, and Statement 14 (E3) has the one argument, with a note there. Part 0's "with a list of H20": **made** ("one of four lists of H20"). Part 3 on Statement 6 for single multisets: **made otherwise**: part 3 now says that the referee's program asserts it; mine still does not.

**What the referees drew and the text did not** (the coordinator's order of worth): (a) the second referee's E1: **Statement 13**; (b) its Theorem E with E2 to E5: **Statement 14**, whole; (c) the first referee's E5 with Lemma Z: **Statement 12**; (d) its E1 and E3, with E2 and E4, which (c) needs: **Statement 11**. Not taken: the corollary of Theorem E on who has exactly 4614 (not checked).

**Numbers of numbered statements that changed.** Statement 8 (ii): 3864 for 3898. Nothing else changed; added beside existing numbers, each given a statement added after the reports: 26 beside 120 (Statement 3 (II)); 1932 beside 2026 (Statement 4 (3)); 6524 beside 6780 and 5744 beside 6000 (Statements 8 (iii), 10 (vii), given Statement 13); 4614 beside 6780 and 6000 (given Statement 14). Said to be attained now: 2074 (Statement 4 (1)), 4066 (Statement 10 (v)); said not to be attained: Tool B's 2796 (Statement 6).

**Programs.** `exc20.py`, `nh22.py`, `tab7.py` were patched once by `patch_after.py` (the programs as returned: `*.as-returned.py`); `mk.sh` puts the text together (as returned: `mk.as-returned.sh`). The outputs of the runs made after the reports are `exc20-named2`, `exc20-zq-21`, `exc20-plan-22`, `exc20-h20-23`, `exc20-two5-24`, `nh22-named2`, `nh22-e22-31`, `nh22-seven-32`, `nh22-five2-33`, `nh22-climb-34`, `xcheck2`, and `tab7.out` (run again, with its part (6)).
