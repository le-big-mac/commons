# The row (8,6,4) of eighteen elements is closed: at most 57586 bad signings (role R8)

## 0. In short

**(This part was rewritten after the two referees' reports. The text that the referees read is `result.as-returned.md`; the differences are in `result.changes-after-referees.diff`; part 8 lists every change, and every changed or added place is marked where it stands.)**

**It is the full statement for my row, not a smaller one: every multiset of eighteen elements whose first split is (8,6,4) has at most 57604 bad signings, and in fact at most 57586 = 48620 + 8966 (Theorem R8; unchanged by the reports).**

*Standing.* The text as returned was written by one instance in one sitting. It has since been read by two fresh referees, each alone and each briefed to assume that it is wrong, **one look each so far**. The first (the structure of 5: Statement N14⁺⁺, the facts (L), (L′), (M), Lemma E864 (2) and (3), Remark R8′ (b)): "I found no gap, and no test of mine failed. Every statement of my part holds as written." and "One sentence is wrong as worded:" Remark R8′ (b) on what the 168 needs (now replaced in its words). The second (the frame: Lemma E864 (1) and (4), Theorem R8, Remark R8′, T16's Remark P86′ with its 208): "I found no gap in my part. Lemma E864 (1) and (4), Theorem R8, Remark R8′ (a) to (c) and T16's Remark P86′ (208) all hold." and "Two things in the text are wrong or out of date: its "best known" count is beaten by a multiset I built (57528 bad signings, against its 57496), and one sentence of part 3 is false." (both changed in its words). **What I add now has been read by nobody but me:** the statements that the referees drew and the text had not (Fact (S), Lemma E864⁺, Remark E864″, Remark R8″: they are the referees', written out and checked line by line by me, with one clause and its proof of my own, marked), their proofs, the changed sentences, and the tests added after the reports. A referee will read them as new.

*What the row stands on* (unchanged): T16's Remark P86′ (at most 208 pairs for a class of eight beside a class of six; a remark added after T16's reports, without which the row stays open; by its report the second referee re-derived every number of it and of T16's Lemma S8); T18's Lemma N18 (b), (c), (d) with Lemma C18 (5) (now cited from T18's final text; the clauses used are the same); and the lemmas for ten, twelve and fourteen elements at divisors prime to 3 (T16's Statement N10⁺, T12's Lemma N12, T14's Lemma N14 with Statement N14⁺⁺ from its proof).

*What is proved, as returned:* **Lemma E864**: with n_X, n_Y, n_Z the numbers |N′| of the ten, twelve, fourteen elements that are left when the class of eight, of six, of four is taken out, (1) |S′| ≤ (n_Y·n_Z + n_X·n_Z + n_X·n_Y)/2; (2) |S′| ≤ 34 if the multiset is one full group (4,4,4,4,2) at a level of 5; (3) |S′| ≤ 142 if it is one full group (6,4,4,2,2); (4) |S′| + |N′(B)| ≤ 662 always; and **Theorem R8**: Bad \ F_0 ≤ 7056 + 1248 + 662 = 8966. The reduction of T18's third referee, which the brief asked me to check first, is right (given Remark P86′ and Lemma N18 the row needs |S′| + |N′(B)| ≤ 680, that is |S′| ≤ 136 under (4,4,4,4,2) and ≤ 168 under (6,4,4,2,2)); and by the first referee's change 1 these two inequalities need neither Statement N14⁺⁺ (ii), (iii), nor (C), (C′), nor the count 20 (Remark R8′ (b)).

*What is added after the reports* (the referees' statements, unread): **under (4,4,4,4,2), |S′| ≤ 16, attained** (16, 8, 4 in its three cases), so |S′| + |N′(B)| ≤ 560 there, and a multiset of the row with that structure has at most 8864 bad signings outside F_0, attained; **under (6,4,4,2,2), |S′| ≤ 136, and ≤ 34 if n_X ≠ 0** (with, mine, n_Y ∈ {0, 8} whenever n_X ≠ 0); the seven sums of (4) are now 560, 648, 660, 658, 662, 466 and 606 (the last given T18's Remark N18′); (1) holds for pairs bad at one common divisor; |III \ F_0| > 1224 needs the 3-split (4,2,2) of the class of eight and a class of six that splits deeper.

**Remark (what the row's number is now; added after the reports).** *Given: Theorem R8; Lemma E864⁺ (4⁺); the count of the second referee's multiset (part 3).* The largest number of bad signings outside F_0 of a multiset with this first split lies between **8908** (57528 bad signings: the second referee's multiset on Z_4725, which is the multiset of T18's third referee with the class of ten in five pairs at a second level of 5; recounted here with two programs: 7056 + 120 + 1248 + 484) and **8966** (57586). The referees' sharper statements lower three of the seven sums but **not the row's bound**: the largest sum is still 662, so there is no new theorem. The bound is carried by the sums 662, 660, 658 and 648 against the 680 that the row needs, each resting on ONE number of T18's Lemma N18 (b) (484, 482, 480, 512); with 516 for the 484 the row would read 694 and be open (this is the full text of Remark R8″ in short).

*Not proved:* that 8966 or 662 is attained; the row without Remark P86′; anything about the rows (14,2,2) and (10,4,4).

*Tests.* As returned (part 3): no assertion of a statement failed; 44721 multisets of eighteen elements with the first split (8,6,4), 277233 of fourteen elements and 214893 pairs of classes went through exact counts over all signings, and Statement N14⁺⁺ was held against every multiset of fourteen elements on Z_35 that meets all seven classes modulo 7 (2203076 multisets, one from each orbit of the symmetries). Added after the reports (part 3, the last block): 15416 multisets of eighteen elements went through the earlier assertions again and through new ones (Fact (S) signing by signing; 16, 8, 4; 136, 34 and n_Y ∈ {0, 8}; 560 and 648; the pairs at one common divisor; III above 1224), no assertion failed, and 16, 8, 4 and 560 are each met; the referees' multisets are recounted (57528 on Z_4725; |S′| = 18 on Z_105; the planted pair on Z_189 with |III \ F_0| = 0 and 240); climbs with the structure of 5 held met at most 604, 530, 544 for |S′| + |N′(B)| under (10,2,2,2,2), (6,6,2,2,2), (8,4,2,2,2), against the bounds 662, 660, 658: **these three sums are not probed from near** (all the numbers of this paragraph are put in by program).

Written between 01:36 UTC (the time stamp of my first file) and 03:04 UTC on 30 November 2026 (the text as returned), and revised after the reports between 04:05 and 04:35 UTC of the same day (by command).


## 1. What is claimed (numbered statements, each with its "Given")

**Setting and words.** As in T18: n odd, B a multiset of eighteen elements of Z_n, independent uniform signs; counts are numbers of signings of 262144 (48620 of them have sum 0). Group at level i of the p-tree, subclasses, slice, flat, full, live, the structure (sizes; R), F_0(A), N(A), N′(A) = N(A) \ F_0(A), the 3-split, the split level j_0, II(B), III(B), σ(C), v_3(d): as T18 and T16 use them. "The first live level of 5 of A": the least i such that some class of A modulo 5^(i−1) meets all five classes modulo 5^i inside it (T16's words). Throughout, B has 3-split (8,6,4) with the classes **X** (eight elements), **Y** (six), **Z** (four) modulo 3^(j_0);
- **E** = the signings with σ(X) = σ(Y) = σ(Z) ≠ 0; **S′** = the signings of II(B) outside F_0(B) whose three sums σ(X), σ(Y), σ(Z) are not all equal (T18's Rule (R4));
- for a class C: **A^C** = B without C, so A^X = Y ∪ Z (ten elements), A^Y = X ∪ Z (twelve), A^Z = X ∪ Y (fourteen); **n_C** = |N′(A^C)|; **T_C** = the signings of S′ under which σ(C) differs from both other sums;
- "B is one full group s at level i of 5": B lies in one class modulo 5^(i−1) and meets five classes c_1, …, c_5 modulo 5^i, of sizes s = (s_1, …, s_5); then **k_C** is the vector of the numbers of elements of C in c_1, …, c_5, so k_X + k_Y + k_Z = s and A^C has the vector s − k_C.
- For fourteen elements A: N_5(A), N_7c(A), N_7x(A), N_11(A) as T14's Lemma N14 defines them.

**Given** (by name and place; part 4 says what I read of each).
- From N1 (`nine/n1/result.final.md`): Lemma T; (8.4) (a bad signing of four elements has sum 0); Lemma N (ten elements: |N′| ≤ 2).
- From T12: the facts (G) and (H) of its part 2; Lemma N12 with sentences of its statement. **(Changed after the first referee's report, its change 2: the two kinds of clause are now told apart, with the note that T18's final text carries, and two uses are avoided.)** *From the part of N12's statement that is not marked there as added after a report:* N′ = N_5 ∪ N_7 with N_5 = {bad at 5^(i_1)} \ F_0 and N_7 = {bad at 7^l or at 7^l·5^(i_1)} \ F_0; at most 8 signings, and at most 6 unless the first live level of 5 has structure ((4,2,2,2,2); 0) (used in (B′) and in the bound of (3)); N_7 ≠ ∅ only if some class modulo 5^(i_1) has at least 6 elements. *From the paragraph "Exactness" of N12's proof* (added after T12's first referee's report and corrected in its cases (iii), (iv) at that referee's second look; by T18's final text the corrected wording was read by no referee; the sentences used here are not the two corrected ones): "N_5 = ∅ if 5 has no live level" and "no signing outside F_0 is bad at 7^l alone", used only for the step "A^Y has a live level of 5" in (B) (the same step stands in T16's Claim 2 and in T18's Claim; T18's Fact E with (F2) gives it too: proof of Lemma E864⁺ (3⁺)). As returned this item also listed "|N_5| is 8, 6, 4, 4 for its four structures and 0 for every other" and "|N′| is 0, 4, 6 or 8, and 8 only for the structure ((4,2,2,2,2); 0)", both from "Exactness": the first is no longer used ((B) now goes by (F1)), the second is replaced by the first sentence of Lemma N12 in the bound of (3).
- From T14 (`fifteen/t14/result.final.md`): Lemma N14 with its statement (N′ = N_5 ∪ N_7c ∪ N_7x ∪ N_11; the nine structures of N_5; N_7c ⊂ {the two signings with fourteen equal signs}; the sentence on N_7x; N_11 ≠ ∅ only with the structure ((10,1,1,1,1); 0) of the first live level of 5; |N′| ≤ 34) **and, from its PROOF,** what Statement N14⁺⁺ below writes out.
- From T16 (`seventeen/t16/result.final.md`): Statement N10⁺ (ten elements: N′ ≠ ∅ only if the first live level of 5 is one full group (2,2,2,2,2), two full groups (1,1,1,1,1), or has structure ((6,1,1,1,1); 0); in the first two cases the signing has ten equal signs); **Remark P86′** (a class of eight and a class of six: at most 208 pairs of bad signings, bad at one common divisor, not both of sum 0), *as it stands there: a remark added after T16's reports, whose proof was read by the referee whose argument it is; I read its proof and the proofs of Lemma S8 and Lemma P86 line by line (part 4) and tested its four case bounds (part 3).*
- From T18, **the final text** (`round19/t18/result.final.md`). **(Changed after the second referee's report, its change 3: as returned "From T18 as returned, held by its first referee at a first look". The clauses used are the same in the final text: Lemma C18 (5) and Lemma N18 (c), (d) line for line, Lemma N18 (b) with the same sentence and the same five numbers and one added parenthesis that defines T′: so the second referee found, and so I read. For what was added after the reports also: Fact E and Remark N18′ (ii) of that text, the latter with its standing quoted where it is used; (8.3) of N1; (F2) of Q3.)** Lemma C18 (5), its last sentence (|N_5(B) \ F_0| > 256 only if B is one full group at a level i of 5 with sizes (4,4,4,4,2), (6,4,4,2,2), (6,6,2,2,2), (8,4,2,2,2) or (10,2,2,2,2)); Lemma N18 (b) (then |N′(B)| ≤ 544, 512, 482, 480, 484), (c) (|N′(B)| ≤ 456 if |N_5(B) \ F_0| ≤ 168), (d) (|N′(B)| ≤ 288 if 168 < |N_5(B) \ F_0| ≤ 256). Nothing that a referee of T18 offers of its own is used in a statement (the reduction of the third referee is checked in Remark R8′; its Lemmas P106, P88 and the first referee's (i) to (iv) are not used).
- (F1) of Q3, in the form in which T18's Tool 1 uses it (a signing is bad at 5^i exactly if every group at level i of 5 has five equal sums).
What I take from PROOFS and not from statements is written out with its proof: Statement N14⁺⁺ (from T14's proof of Lemma N14), and in Lemma E864 the clauses (A), (B), (A′), (B′) (the Claims inside T16's proof of its Lemma E664 and inside T18's proof of its Lemma E666, here for sub-multisets of ten and twelve elements of eighteen).

**Statement N14⁺⁺ (what I take from the proof of T14's Lemma N14).** *Given: T14's Lemma N14 with its proof (its first paragraph, its cases q = 5, q = 11 and q = 7 (C), and, for the subclasses of three and of five in (ii), its paragraph "If N_5 ≠ ∅ then N_7x = ∅", or else the sentence on N_7x of the STATEMENT of Lemma N14, where the same stands without the hypothesis N_5 ≠ ∅).* (The last clause added after the first referee's report, its change 4. By its change 3: (i) is in substance T16's Statement N14⁺, whose wording presupposes i_1.) Let A have fourteen elements and let i_1 be its first live level of 5, if there is one.
- (i) If A has no live level of 5, then N_5(A) = N_7x(A) = N_11(A) = ∅, and every signing of N′(A) has fourteen equal signs.
- (ii) If N_7x(A) ≠ ∅, then A has a live level of 5 and some class of A modulo 5^(i_1) has at least six elements.
- (iii) So if A has no live level of 5, or if no class of A modulo 5^(i_1) has six or more elements, then N′(A) ⊂ N_5(A) ∪ {the two signings with fourteen equal signs}. And N_5(A) ≠ ∅ only for the nine structures of level i_1 that Lemma N14 lists; in each of them at least ten elements of A lie in full groups of level i_1, and the only two of them in which all fourteen elements lie in one group are "one full group (4,4,2,2,2)" and "one full group (6,2,2,2,2)".

**Lemma E864 (the row (8,6,4): the signings of II whose three sums are not equal; the trade with N′(B)).** *Given: Lemma T, (G), (H), (F1); Lemma N; Statement N10⁺; Lemma N12 with its sentences; Lemma N14 (the statement); Statement N14⁺⁺; for (4): T18's Lemma C18 (5) and Lemma N18 (b), (c), (d), in its final text (changed after the second referee's report, its change 3: as returned "as returned"); Lemma N12 as told apart in the "Given" above (the first referee's change 2).* Let B have 3-split (8,6,4). Then:
- **(1)** S′ = T_X ∪ T_Y ∪ T_Z, and |T_X| ≤ n_Y·n_Z/2, |T_Y| ≤ n_X·n_Z/2, |T_Z| ≤ n_X·n_Y/2. So |S′| ≤ (n_Y·n_Z + n_X·n_Z + n_X·n_Y)/2 ≤ (8·34 + 2·34 + 2·8)/2 = 178, and |S′| ≤ n_Y·n_Z/2 ≤ 136 if n_X = 0. (The 178 is T18's (R4) for this row; (1) has the numbers n_C of the multiset in the place of their largest values.)
- **(2)** Let B be one full group (4,4,4,4,2) at a level i of 5 (c_5 the class of two). Then
  - (A) n_X ≠ 0 only if k_X = (2,2,2,2,0);
  - (B) n_Y ≠ 0 only if k_Y is 0 at c_5 and at one of c_1, …, c_4 and 2 at the three others; and then n_Y = 8 and N′(A^Y) is the set of the signings of A^Y with five equal sums, all 2 or all −2, on the classes c_t;
  - (C) N′(A^Z) ⊂ {the signings of A^Z with five equal sums other than 0 on the classes c_t} ∪ {the two signings with fourteen equal signs}; and n_Z > 2 only if k_Z is 2 at two of c_1, …, c_4 and 0 at the three other classes;
  - **|S′| ≤ 34**; more exactly |S′| ≤ 20 if n_X = 0; |S′| ≤ 18 if n_X ≠ 0 and n_Y ≠ 0; |S′| ≤ 34 if n_X ≠ 0 and n_Y = 0. *(Added after the reports: the bound is 16, attained, with 16, 8, 4 in the three cases; the 20 and the 34 are not sharp: Lemma E864⁺ (2⁺), the first referee's.)*
- **(3)** Let B be one full group (6,4,4,2,2) at a level i of 5 (c_1 the class of six, c_4 and c_5 the classes of two). Then
  - (A′) n_X ≠ 0 only if k_X = (4,2,2,0,0) or k_X = (0,3,3,1,1);
  - (B′) n_Y = 8 only if k_Y is (2,2,2,0,0), (4,0,2,0,0) or (4,2,0,0,0);
  - (C′) if n_X ≠ 0 and n_Y = 8, then k_X = (4,2,2,0,0), k_Y = (2,2,2,0,0), k_Z = (0,0,0,2,2) and n_Z ≤ 2;
  - **|S′| ≤ 142**; more exactly |S′| ≤ 136 if n_X = 0; |S′| ≤ 18 if n_X ≠ 0 and n_Y = 8; |S′| ≤ 142 if n_X ≠ 0 and n_Y ≤ 6. *(Added after the reports: |S′| ≤ 136, and ≤ 34 if n_X ≠ 0: Lemma E864⁺ (3⁺).)*
- **(4)** So, with T18's Lemma N18: **|S′| + |N′(B)| ≤ 662 for every multiset B with 3-split (8,6,4)**. If |N_5(B) \ F_0| > 256, B is one full group of one of the five structures and the sum is at most 34 + 544 = 578 for (4,4,4,4,2), 142 + 512 = 654 for (6,4,4,2,2), 178 + 482 = 660 for (6,6,2,2,2), 178 + 480 = 658 for (8,4,2,2,2), 178 + 484 = 662 for (10,2,2,2,2); if 168 < |N_5(B) \ F_0| ≤ 256, at most 178 + 288 = 466; if |N_5(B) \ F_0| ≤ 168, at most 178 + 456 = 634. *(Added after the reports: 560 for 578, 648 for 654, and 606 for 634 given T18's Remark N18′; the 662 stands: Lemma E864⁺ (4⁺).)*

**Theorem R8 (the row (8,6,4) is closed).** *Given: Lemma T (with its last sentence: Bad(B) = F_0(B) ∪ N′(B) ∪ II(B) ∪ III(B), which T18 has as its Rule (R0)); (8.4); T16's Remark P86′; Lemma E864 (4).* **Every multiset B of eighteen elements on an odd modulus whose 3-split is (8,6,4) has at most 7056 + 1248 + 662 = 8966 bad signings outside F_0, that is at most 57586 bad signings of 262144.** More exactly Bad(B) \ F_0 ⊂ E ∪ S′ ∪ (III \ F_0) ∪ N′(B) with |E| = 7056, |III \ F_0| ≤ 6·208 = 1248 and |S′| + |N′(B)| ≤ 662. In particular the row is closed (8966 ≤ 8984), and no multiset with this first split has 57604 bad signings. *(After the reports the 8966 stands; the count from below is 8908: Remark R8″.)*

**Remark R8′ (the reduction of T18's third referee; what the row needs; what is known from below).** *Given: Lemma E864 with its proof; Theorem R8; the counts of part 3.*
- (a) *The reduction, checked.* With |E| = 7056 and |III \ F_0| ≤ 1248 (Remark P86′) the row is closed as soon as |S′| + |N′(B)| ≤ 8984 − 7056 − 1248 = **680**. By T18's (R4), |S′| ≤ 178, and by Lemma N18 (b), (c), (d) the sum is at most 178 + 482, 178 + 480, 178 + 484, 178 + 288, 178 + 456 outside the two structures (4,4,4,4,2) and (6,4,4,2,2), all at most 662; in these two it is at most |S′| + 544 and |S′| + 512. So it suffices that |S′| ≤ 136 under (4,4,4,4,2) and |S′| ≤ 168 under (6,4,4,2,2): the referee's sentence is right, and with exactly no room (136 + 544 = 168 + 512 = 680). Lemma E864 (2), (3) give 34 and 142, so the two tight cases have room 102 and 26, and the largest case is now (10,2,2,2,2) with 662.
- (b) *What the two inequalities of the reduction need, and no more:* 136 under (4,4,4,4,2) needs (1), (A), the first half of (B) and Statement N14⁺⁺ (i) (if n_X = 0: (1); if n_X ≠ 0 and n_Y = 0: 34; if both are not 0: k_Z is 2 at c_5, A^Z has no live level of 5, n_Z ≤ 2 and |S′| ≤ 18). Statement N14⁺⁺ (i) may be replaced by T16's Statement N14⁺, or by T14's Remark N14′ (n_Z ≤ 22 without N_5, giving 118). 168 under (6,4,4,2,2) needs (1), (A′), (B′), the fact (L) and the last sentence of the statement of T14's Lemma N14 (|N′| > 32 only if the first live level of 5 is one full group (4,4,2,2,2)); it needs neither (C′) nor Statement N14⁺⁺. If n_X = 0, (1) gives 136. If n_X ≠ 0 and n_Y ≤ 6, (1) gives 142. If n_X ≠ 0 and n_Y = 8: k_Y is 0 at c_4 (B′) and k_X is 0 or 1 there (A′), so k_Z ≥ 1 at c_4, and s − k_Z is not (4,4,2,2,2) in any order (that needs k_Z = 0 at both classes of two). Fourteen elements do not lie in one c_t, so by (L) A^Z is one group at its first live level only if that level is i. So A^Z is not one full group (4,4,2,2,2) at its first live level, n_Z ≤ 32, and (1) gives (8·32 + 2·32 + 2·8)/2 = 168. **(Changed after the first referee's report, its change 1, in its words: the second sentence and all that follows it replace "168 under (6,4,4,2,2) is (3) as it stands (142)", which overstated the need. I checked the replacement line by line before putting it in: proof of Remark R8′.)**
- (c) *Without Remark P86′* (with T16's Lemma P86, 224 pairs, III ≤ 1344) the row would need |S′| + |N′(B)| ≤ 584 and is NOT closed by what is here (662).
- (d) *From below.* **(Changed after the second referee's report, its change 1; the sentence in quotation marks is in its words. As returned: "The largest count known for this first split is 8876 outside F_0 (57496 bad signings: the multiset of T18's third referee …)" and "between 8876 and 8966".)** "The largest count known is 8908 outside F_0 (57528); the largest count of the row is between 8908 and 8966; the largest |S′| + |N′(B)| known is 604 = 120 + 484." The multiset is the second referee's: [1701, 1701, 3402, 3402, 2703, 2703, 3354, 3354, 1675, 1675, 955, 955, 235, 235, 3890, 3890, 1595, 1595] on Z_4725, built by it from the multiset of T18's third referee by a second level of 5: the class of ten (Y ∪ Z) is one full group (2,2,2,2,2) modulo 25, which adds T18's set T (32 signings) to N′; recounted here with two programs: E 7056, S′ 120, III 1248, N′ 484 (part 3, the block added after the reports). The multiset of T18's third referee, the best that the text as returned knew (8876 = 7056 + 120 + 1248 + 452, 57496 bad signings), is one full group (10,2,2,2,2) at level 1 of 5 with k_X = (0,2,2,2,2), k_Y = (6,0,0,0,0), k_Z = (4,0,0,0,0), where |T_X| = n_Y·n_Z/2 = 8·30/2 = 120 is attained. My own counts on structured families and my searches met no larger |S′| + |N′(B)| than 572 = 120 + 452 (part 3); by structure the largest met are 560 (as 16 + 544), 544 (32 + 512), 530 (48 + 482), 544 (64 + 480), 572 (120 + 452). I do not claim that 8966 or 662 is attained; 34 and 142 are not sharp (Lemma E864⁺, added after the reports); |E| = 7056 and 1248 are attained (part 3).

### Statements added after the two referees' reports

**Everything from here to the end of part 1 was ADDED AFTER THE TWO REFEREES' REPORTS. The statements are the referees' (their sections "what the text does not draw" and "offered, not required"), except where a clause is marked as mine; the arguments are written out and checked line by line by me, the tests are mine (part 3, the block added after the reports). The first referee says of its statements: "These arguments are mine, written in this sitting and read by nobody." Nothing from here on has been read by anybody but its author and me: a referee will read it as new. Lemma E864, Theorem R8 and Remark R8′ above keep their numbers as returned, with pointers to these.**

**Fact (S) (two classes with different sums). ADDED AFTER THE REPORTS: the first referee's (its section 3), "from the text's proof of (1)"; the step "if N′ of two classes is empty, their sums are equal for every signing of II" stands in T18's proof of its Lemma E666 (2).** *Given: Lemma T, (G).* Let B have 3-split (8,6,4), ε ∈ S′, and C, C′ two of the classes with σ(C) ≠ σ(C′). Then (ε|C, −ε|C′) ∈ N′(C ∪ C′). So if n_X = 0 every signing of S′ has σ(Y) = σ(Z); if n_Y = 0, σ(X) = σ(Z); if n_Z = 0, σ(X) = σ(Y); and a signing of S′ with three different sums needs n_X, n_Y, n_Z all not 0.

**Lemma E864⁺ (Lemma E864 (2), (3), (4) with sharper numbers). ADDED AFTER THE REPORTS: the first referee's (its section 3), with one clause of mine, marked; written out and checked by me; tested by me (part 3).** *Given: Lemma E864 with its proof ((1); (A), (B), (C) with the sentence of its proof that N_5(A^Z) ≠ ∅ makes A^Z one full group (4,4,2,2,2) at level i; (A′), (B′), (C′); the facts (L), (L′), (M)); Fact (S); Statement N10⁺ (i); (F1), (G), (H), (8.3); T12's Lemma N12, from the part of its statement not marked as added (N′ = N_5 ∪ N_7 with their definitions; at most 8; N_7 ≠ ∅ only if some class modulo 5^(i_1) has at least 6 elements) and, for the one step "a multiset of twelve elements with N′ ≠ ∅ has a live level of 5", its two sentences from "Exactness" named in the "Given" of part 1, or else T18's Fact E with (F2); for (4⁺): T18's Lemma C18 (5) and Lemma N18 (b), (c), (d) (final), and for the 606 T18's Remark N18′ (ii).*
- **(2⁺)** Let B be one full group (4,4,4,4,2) at a level of 5. Then **|S′| ≤ 16**. More exactly: if n_X = 0, |S′| ≤ 16 (the four signings that make the 20 of Lemma E864 (2) do not occur); if n_X ≠ 0 and n_Y = 0, |S′| ≤ 8; if n_X ≠ 0 and n_Y ≠ 0, then T_X = T_Y = ∅ and |S′| = |T_Z| ≤ 4. Each of 16, 8, 4 is attained (part 3).
- **(3⁺)** Let B be one full group (6,4,4,2,2) at a level of 5. Then **|S′| ≤ 136, and |S′| ≤ 34 if n_X ≠ 0**. More exactly: *(mine; the first referee states it "by my reading of cases (i) to (iv) of T12's proof" and calls that reading unrefereed; the proof here is from statements)* **if n_X ≠ 0, then n_Y is 0 or 8**; so if n_X ≠ 0, |S′| ≤ 34 (n_Y = 0) or |S′| ≤ 18 (n_Y = 8, Lemma E864 (3)); if n_X = 0, |S′| ≤ 136. (The first referee's own bound for the case "n_X ≠ 0 and n_Y = 4 or 6" is 14; by the clause in bold that case does not occur.)
- **(4⁺)** So the seven sums of Lemma E864 (4) read: **560** for (4,4,4,4,2) (as returned 578), **648** for (6,4,4,2,2) (as returned 654), 660, 658, 662 for the three other structures (unchanged), 466 in the middle range (unchanged), and, given T18's Remark N18′ (ii), **606** if |N_5(B) \ F_0| ≤ 140 and at most 466 if 140 < |N_5(B) \ F_0| ≤ 256 (as returned: 634 if |N_5(B) \ F_0| ≤ 168; the 606 is the second referee's offer). **The largest sum is still 662, so the bound of Theorem R8 does not change.** And a multiset with 3-split (8,6,4) that is one full group (4,4,4,4,2) at a level of 5 has at most 7056 + 1248 + 560 = **8864** bad signings outside F_0, which is attained (the third named multiset of part 3): for that structure the largest count is exactly 8864, that is 57484 bad signings.

**Remark E864″ (two things that the second referee offers). ADDED AFTER THE REPORTS: the second referee's (its section 5, "offered, not required"); written out and checked by me; tested by me (part 3).** *Given: for (a) the proof of Lemma E864 (1); for (b) T16's Remark P86′ with its proof (the values of its three cases by the 3-split of the class of eight) and the proof of Theorem R8.*
- (a) Lemma E864 (1) holds in the sharper form: |T_X| ≤ P_X, where P_X is the number of pairs (η, η′), η ∈ N′(A^Z), η′ ∈ N′(A^Y), that agree on X **and are bad at one common divisor e, 3 ∤ e**; likewise |T_Y| ≤ P_Y and |T_Z| ≤ P_Z. (So in the second referee's multiset T_Y = T_Z = ∅ although n_X·n_Z/2 = 30: among the divisors prime to 3 the two signings of N′(Y ∪ Z) are bad at 25 only, and the signings of N′(X ∪ Y) and of N′(X ∪ Z) at 5 only, so P_Y = P_Z = 0 by my count: part 3.)
- (b) |III \ F_0| > 1224 only if the class X of eight has 3-split (4,2,2) at its split level j_X, the class Y of six splits at a deeper level j_Y > j_X, and both have a bad signing outside their F_0. (So 1248 = 6·208 needs that shape; in every other case |III \ F_0| ≤ 6·204.)

**Remark R8″ (what the row's number is after the reports). ADDED AFTER THE REPORTS.** *Given: Theorem R8; Lemma E864⁺ (4⁺); the counts of part 3 (the block added after the reports).* The largest number of bad signings outside F_0 of a multiset with first split (8,6,4) lies between **8908** (57528 bad signings: the second referee's multiset on Z_4725, recounted here) and **8966** (Theorem R8). The referees' sharper statements lower three of the seven sums (578 to 560, 654 to 648, and, given T18's Remark N18′, 634 to 606) but not the largest three, so they do **not** lower the row's bound: no new theorem. The bound is carried by the sums 662, 660, 658 and 648 against the 680 that the row needs: each is one bound for |S′| (178, 178, 178, 136) plus ONE number of T18's Lemma N18 (b) (484, 482, 480, 512), so each of these four numbers carries the row (the second referee's change 4, with 648 in the place of its 654); the 484 rests on T18's "T and T′ do not both occur": with 516 in its place the sum would be 694 and the row open. From below the largest |S′| + |N′(B)| known is 604 = 120 + 484 (the second referee's multiset); for the structures (6,6,2,2,2) and (8,4,2,2,2) the largest met are 530 and 544 (part 3).

## 2. The proofs

**Proof of Statement N14⁺⁺.** By the statement of Lemma N14, N′(A) = N_5 ∪ N_7c ∪ N_7x ∪ N_11, and N_7c lies in the two signings with fourteen equal signs. T14's proof goes through the largest prime q of an e′ > 1, 3 ∤ e′, all of whose levels are live, at which the signing is bad.
*q = 5* (this is N_5): e′ = 5^k with k a live level of 5. *q = 11* (N_11): "B has structure ((10,1,1,1,1); 0) at level k" of 5 and "k = i_1" (also in the statement). *q = 7, case (C)* (N_7x): e′ = 7^l·5^k, the level l of 7 has one full group G with a single element b_0, and "k = i_1 ≥ 1 and the single elements of G, having the same x^b, are congruent modulo 5^(i_1); let c_0 be their class modulo 5^(i_1)". So each of N_5, N_11, N_7x needs a live level of 5: (i).
(ii) Let N_7x ≠ ∅, with G, c_0 as above. From the proof: the sizes of the subclasses of G are 1 or at least 3 (its first paragraph: a subclass of two beside a single element is impossible), and the number R = 14 − |G| of elements outside G is not 1 and not 3 (case (C)). From the statement: c_0 contains the single elements of G "and with them an odd number of elements of every subclass of three or of five of that group". (In the proof this stands in the paragraph "If N_5 ≠ ∅ then N_7x = ∅"; I checked that for subclasses T of three and of five its argument uses only that η_T = (ε|T, −v) is bad at 5^(i_1), which case (C) gives without N_5 ≠ ∅: for three, T ∪ {b_0} has four elements, no full group at level i_1, so its classes modulo 5^(i_1) have even size; for five, T ∪ {b_0} has six elements and η_T has sum 0, and a full group of it would be (1,1,1,1,1) with the sixth element alone in a group that is not full, or (2,1,1,1,1), of mixed parity.) Count the elements of c_0 by the number t of subclasses of G with at least three elements (G has seven subclasses, 7 − t of them single): t = 0: seven; t = 1: six; t = 2: five single elements, and the two sizes are (3,3) (R = 3, excluded), (4,3), (5,3) (R = 1, excluded), (6,3), (4,4) (R = 1, excluded), (5,4), so there is a subclass of three or of five: at least 5 + 1; t = 3: (3,3,3) (R = 1, excluded) or (4,3,3): 4 + 2; t ≥ 4 needs fifteen elements. So |c_0| ≥ 6.
(iii) Under the hypothesis N_7x = ∅ by (i), (ii); N_11 = ∅ (without a live level by (i); otherwise it needs a class of ten elements modulo 5^(i_1)). So N′(A) ⊂ N_5 ∪ N_7c. The nine structures of the statement of Lemma N14, with the elements in full groups of level i_1: one full group (4,4,2,2,2): 14; (6,2,2,2,2): 14; the two full groups (5,1,1,1,1) and (1,1,1,1,1): 14, in two groups; (3,1,1,1,1) twice: 14, two groups; (3,3,1,1,1) with (1,1,1,1,1): 14, two groups; (4,2,2,2,2) with two further elements in another group: 12; (3,1,1,1,1) with (1,1,1,1,1) and two further elements in a third group: 12; (2,2,2,2,2) with four further elements: 10 (the four are outside the full group, in other groups); (1,1,1,1,1) twice with four further elements: 10. ∎

**Proof of Lemma E864.**

*(1).* Let ε ∈ S′ be bad at 3^(j_0)·e, 3 ∤ e, and y a root of order e. By Lemma T the three slices of X, Y, Z at y are equal, so by (G), for every two classes C, C′, (ε|C, −ε|C′) is a signing of C ∪ C′ bad at e: it lies in N(C ∪ C′), its sum is σ(C) − σ(C′), and it lies in N′(C ∪ C′) if the two sums differ. The three sums are not all equal, so some class has a sum different from both others (the third class if exactly two sums are equal, every class if all three differ): S′ = T_X ∪ T_Y ∪ T_Z. For ε ∈ T_X: η = (ε|X, −ε|Y) ∈ N′(X ∪ Y) = N′(A^Z) and η′ = (ε|X, −ε|Z) ∈ N′(X ∪ Z) = N′(A^Y); the pair (η, η′) determines ε, and η′ agrees with η on X. N′(A^Y) is closed under negation (H), and of η′, −η′ at most one agrees with η on X; so for each of the n_Z signings η there are at most n_Y/2 signings η′: |T_X| ≤ n_Y·n_Z/2. Likewise for T_Y (with N′(Y ∪ X) = N′(A^Z) and N′(Y ∪ Z) = N′(A^X)) and T_Z (with N′(A^Y) and N′(A^X)). The numbers: n_X ≤ 2 (Lemma N), n_Y ≤ 8 (Lemma N12), n_Z ≤ 34 (Lemma N14). ∎

*Two facts for (2) and (3).* Let B be one full group s at level i of 5, and A a sub-multiset of B. A lies in one class modulo 5^(i−1), so no level of 5 below i is live for A; level i is live for A exactly if A meets all five classes c_t, and then A is ONE group at level i (with the classes A ∩ c_t); at a level i′ > i every group of A lies inside one class c_t, and a full one inside a c_t that holds at least five elements of A. So: **(L)** if the first live level i_A of A is above i, all full groups of A at level i_A lie in classes c_t with at least five elements of A, and A is not one group at level i_A unless A lies in one c_t; **(L′)** every class of A modulo 5^(i_A) lies inside one c_t.

*(2), s = (4,4,4,4,2).* No c_t has five elements, so by (L) a sub-multiset A of B has a live level of 5 only if it meets all five c_t, and then i_A = i, A is one group at level i, and its classes modulo 5^(i_A) have at most four elements.
(A) Let N′(A^X) ≠ ∅. By Statement N10⁺ the first live level of 5 of A^X is one full group (2,2,2,2,2), or two full groups, or has the structure ((6,1,1,1,1); 0). It is level i, where A^X is one group and has no class of six: so the classes of A^X are (2,2,2,2,2) = s − k_X, and k_X = (2,2,2,2,0).
(B) (T16's Claim 2 in the proof of its Lemma E664 and T18's Claim in the proof of its Lemma E666 (2), for A^Y; the proof is theirs.) Let N′(A^Y) ≠ ∅. By Lemma N12, N′ = N_5 ∪ N_7; without a live level of 5 both are empty (N_5 by its sentence; N_7 = {bad at 7^l} \ F_0, and no signing outside F_0 is bad at 7^l alone). So A^Y has the live level i; N_7 ≠ ∅ would need a class of A^Y modulo 5^i with at least six elements; so N_5 ≠ ∅: some signing outside F_0 is bad at 5^i, and by (F1) (A^Y is the only group of level i) it has five equal sums other than 0 on five classes of at most four elements, of one parity, with sum 12: that is (4,2,2,2,2) (five odd sizes add up to an odd number; five sizes 2 or 4 with sum 12 are four times 2 and once 4). **(Changed after the first referee's report, its change 2, the argument in its words: as returned "and level i has one of the four structures of Lemma N12; A^Y is one group at level i, and of the four only 'one group (4,2,2,2,2)' has all twelve elements in one group", which used a clause of N12's paragraph "Exactness". The step "A^Y has the live level i" just before still uses the two sentences of that paragraph named in the "Given"; T18's Fact E with (F2) gives it too.)** So s − k_Y is (4,2,2,2,2) in some order: at c_5, 2 − k_Y ∈ {4, 2} gives k_Y = 0 there; at each of c_1, …, c_4, 4 − k_Y ∈ {4, 2} gives k_Y ∈ {0, 2}; the sum is 6: three times 2 and once 0. Then |N′(A^Y)| = |N_5| = 8, and N_5 = {bad at 5^i} \ F_0 is "five equal sums on the classes, not 0" by (F1) (A^Y is the only group of level i), with the common sum ±2 because of the classes of two.
(C) No class of A^Z modulo 5^(i_1) has six or more elements (or A^Z has no live level), so by Statement N14⁺⁺ (iii) N′(A^Z) ⊂ N_5(A^Z) ∪ {fourteen equal signs}; and N_5(A^Z), if not empty, is {bad at 5^i} \ F_0 = "five equal sums on the classes, not 0" ((F1); A^Z is the only group of level i). If n_Z > 2 then N_5(A^Z) ≠ ∅, A^Z is one group at level i with one of the nine structures, all fourteen elements in one group: one full group (4,4,2,2,2) (not (6,2,2,2,2): no class of six). So s − k_Z is (4,4,2,2,2) in some order: k_Z = 0 at c_5, k_Z ∈ {0, 2} at c_1, …, c_4, with sum 4: twice 2.
*The bound.* By (1), |S′| ≤ |T_X| + |T_Y| + |T_Z|.
- n_X ≠ 0 and n_Y = 0: T_X = T_Z = ∅ and |S′| ≤ n_X·n_Z/2 ≤ 34.
- n_X ≠ 0 and n_Y ≠ 0: k_X and k_Y are 0 at c_5 by (A), (B), so k_Z = 2 there, and n_Z ≤ 2 by (C): |S′| ≤ (8·2 + 2·2 + 2·8)/2 = 18.
- n_X = 0: S′ = T_X and |T_X| ≤ n_Y·n_Z/2. If n_Y = 0: empty. If n_Z ≤ 2: at most 8. Let n_Y = 8 and n_Z > 2. By (B) k_Y is 0 at c_5 and at one class c_p (p ≤ 4) and 2 at the three other classes of four; by (C) k_Z is 2 at two classes of four c_a, c_b and 0 elsewhere; so k_X = 2 at c_5: both elements of c_5 lie in X. Let ε ∈ T_X with η = (ε|X, −ε|Y) ∈ N′(A^Z) and η′ = (ε|X, −ε|Z) ∈ N′(A^Y). By (B) η′ has five equal sums 2u′ (u′ = ±1) on the classes of A^Y, whose sizes are 4 at c_p and 2 elsewhere; a class of two with sum 2u′ has both signs u′; at c_5: ε = u′.
  *η with five equal sums on the classes of A^Z* (sizes 2 at c_a, c_b, c_5 and 4 at the two other classes): at c_5 the sum is 2u′, so all five sums are 2u, u = u′. *If p ∈ {a, b}*, say p = a, and c, c′ are the two other classes of four: k_X = 2 at c_a, c, c′, c_5 and 0 at c_b; k_Y = 2 at c_b, c, c′; k_Z = 2 at c_a, c_b. From η′: ε = u on X ∩ c, X ∩ c′, c_5; ε = −u on Z ∩ c_b; σ(X ∩ c_a) − σ(Z ∩ c_a) = 2u. From η: ε = u on X ∩ c_a (a class of two of A^Z); ε = −u on Y ∩ c_b; σ(X ∩ c) − σ(Y ∩ c) = 2u, so σ(Y ∩ c) = 0 (2 ways); likewise σ(Y ∩ c′) = 0 (2 ways); and then σ(Z ∩ c_a) = 0 (2 ways). With the two values of u: 16 signings. *If p ∉ {a, b}*, and c′ is the fourth class of four: k_X = 4 at c_p, 2 at c′ and c_5; k_Y = 2 at c_a, c_b, c′; k_Z = 2 at c_a, c_b. From η′: ε = −u on Z; ε = u on X ∩ c′ and c_5; σ(X ∩ c_p) = 2u (4 ways). From η: ε = −u on Y ∩ c_a and Y ∩ c_b; σ(X ∩ c_p) = 2u again; σ(X ∩ c′) − σ(Y ∩ c′) = 2u, so σ(Y ∩ c′) = 0 (2 ways). 16 signings.
  *η with fourteen equal signs w:* ε = w on X, −w on Y, and u′ = w. If p = a: σ(X ∩ c_a) = 2w, so σ(Z ∩ c_a) = 0 (2 ways), and ε = −w on Z ∩ c_b: 4 signings with the two values of w. If p ∉ {a, b}: X ∩ c_p = c_p has the sum 4w ≠ 2w: none.
  So |T_X| ≤ 20.
Hence |S′| ≤ 34. ∎

*(3), s = (6,4,4,2,2).* Only c_1 has five or more elements. So by (L): if the first live level i_A of a sub-multiset A is above i, A has exactly one full group at level i_A (two would need ten elements of c_1), it lies in c_1 and has at most six elements, and at least five of the at most six elements of A ∩ c_1 lie in five different classes modulo 5^(i_A); so then the classes of A modulo 5^(i_A) have at most two elements inside c_1 and at most four inside the other c_t (L′). **(M)**
(A′) (T16's Claim 1 in the proof of its Lemma E664, for eighteen.) Let N′(A^X) ≠ ∅ and i_A the first live level of 5 of A^X (Statement N10⁺). If i_A > i: by (M) there is one full group, of at most six elements; but each of the three structures of Statement N10⁺ has ten elements in full groups. So i_A = i, A^X is one group at level i: not "two full groups"; it is (2,2,2,2,2), and k_X = s − (2,2,2,2,2) = (4,2,2,0,0); or ((6,1,1,1,1); 0), whose class of six is c_1, and k_X = s − (6,1,1,1,1) = (0,3,3,1,1).
(B′) (T18's (α) in the proof of its Lemma E666.) By Lemma N12, n_Y = 8 needs the structure ((4,2,2,2,2); 0) at the first live level i_A of A^Y: all twelve elements in one group; for i_A > i they would lie in one c_t; so i_A = i and s − k_Y is (4,2,2,2,2) in some order: k_Y = 0 at c_4 and c_5 (2 − k_Y ∈ {4, 2}); at c_1, 6 − k_Y ∈ {4, 2}; at c_2, c_3, 4 − k_Y ∈ {4, 2}; with the 4 at c_1, c_2, c_3 in turn: k_Y = (2,2,2,0,0), (4,0,2,0,0), (4,2,0,0,0).
(C′) Let n_X ≠ 0 and n_Y = 8. k_X + k_Y ≤ s = (6,4,4,2,2) in every entry. (4,2,2,0,0) + (4,0,2,0,0) and (4,2,2,0,0) + (4,2,0,0,0) have 8 at c_1; (0,3,3,1,1) + (2,2,2,0,0) has 5 at c_2; (0,3,3,1,1) + (4,0,2,0,0) has 5 at c_3; (0,3,3,1,1) + (4,2,0,0,0) has 5 at c_2. There remains k_X = (4,2,2,0,0), k_Y = (2,2,2,0,0), k_Z = (0,0,0,2,2). Then A^Z = X ∪ Y has the vector (6,4,4,0,0): level i is not live for A^Z. If A^Z has no live level of 5: n_Z ≤ 2 (Statement N14⁺⁺ (i)). Otherwise its first live level is above i, and by (M) no class of A^Z modulo 5^(i_A) has more than four elements, and there is exactly one full group, of at most six elements; by Statement N14⁺⁺ (iii), N′(A^Z) ⊂ N_5(A^Z) ∪ {fourteen equal signs}, and N_5(A^Z) = ∅ because each of the nine structures has at least ten elements in full groups. So n_Z ≤ 2.
*The bound.* By (1): if n_X = 0, |S′| ≤ n_Y·n_Z/2 ≤ 136. If n_X ≠ 0 and n_Y = 8: n_Z ≤ 2 by (C′) and |S′| ≤ (8·2 + 2·2 + 2·8)/2 = 18. If n_X ≠ 0 and n_Y ≠ 8: "n_Y ≤ 6 unless A^Y has the structure ((4,2,2,2,2); 0) at its first live level (first sentence of Lemma N12), and then (B′)"; with that structure n_Y ≤ 8, and n_Y is even (N′(A^Y) is closed under negation, (H)), so n_Y ≠ 8 leaves n_Y ≤ 6 in every case, and |S′| ≤ (6·34 + 2·34 + 2·6)/2 = 142. **(Changed after the first referee's report, its change 2, the clause in quotation marks in its words: as returned "n_Y ≤ 6 (Lemma N12: the values are 0, 4, 6, 8)", a clause of the paragraph "Exactness".)** ∎

*(4).* If |N_5(B) \ F_0| > 256: by Lemma C18 (5), B is one full group of one of the five structures at a level i of 5, and by Lemma N18 (b) |N′(B)| is at most 544, 512, 482, 480, 484 for them; with (2), (3) and (1): 34 + 544, 142 + 512, 178 + 482, 178 + 480, 178 + 484. If 168 < |N_5(B) \ F_0| ≤ 256: |N′(B)| ≤ 288 (Lemma N18 (d)) and |S′| ≤ 178. If |N_5(B) \ F_0| ≤ 168: |N′(B)| ≤ 456 (Lemma N18 (c)) and |S′| ≤ 178. The largest of the seven sums is 662. ∎

**Proof of Theorem R8.** By Lemma T, Bad(B) \ F_0 ⊂ N′(B) ∪ (II \ F_0) ∪ (III \ F_0). A signing of II \ F_0 with three equal sums has a common sum other than 0 (the sum of all signs is three times it): it lies in E; the others are S′. |E| = Σ_(s ≠ 0) C(8, (8+s)/2)·C(6, (6+s)/2)·C(4, (4+s)/2) = 2·(56·15·4 + 28·6·1) = 7056. Let ε ∈ III \ F_0, bad at d with 3^(j_0+1) | d. By Lemma T the three parts ε|X, ε|Y, ε|Z are bad signings of X, Y, Z, all bad at d. ε|Z has sum 0 (8.4): at most 6 signings. So σ(X) + σ(Y) ≠ 0, the pair (ε|X, ε|Y) is a pair of bad signings of a class of eight and a class of six, bad at the common divisor d, not both of sum 0: at most 208 pairs (Remark P86′). So |III \ F_0| ≤ 6·208 = 1248. With Lemma E864 (4): |Bad(B) \ F_0| ≤ 7056 + 1248 + 662 = 8966, and 48620 + 8966 = 57586. ∎

**Proof of Remark R8′.** (a) The arithmetic: 8984 − 7056 − 1248 = 680; 178 + 484 = 662 is the largest of the five sums; 136 + 544 = 168 + 512 = 680. (b) Under (4,4,4,4,2): if n_X = 0, (1) gives 136; if n_X ≠ 0 and n_Y = 0, (1) gives 34; if both are not 0, k_X = (2,2,2,2,0) by (A) and k_Y = 0 at c_5 by (B), so k_Z = 2 at c_5 and A^Z does not meet c_5: no live level of 5 (the two facts), n_Z ≤ 2 by Statement N14⁺⁺ (i), and (1) gives 18. **(Added after the first referee's report, its change 1:)** With T16's Statement N14⁺ in the place of Statement N14⁺⁺ (i): a signing of N′(A^Z) without fourteen equal signs would be bad at a divisor that contains 5^(i_1) for the first live level i_1 of 5 of A^Z, and A^Z has none. With T14's Remark N14′: N_5(A^Z) = ∅, so n_Z ≤ 22 and (1) gives (8·22 + 2·22 + 2·8)/2 = 118 ≤ 136. *Under (6,4,4,2,2)*, the first referee's argument for the 168, checked line by line: if n_X = 0, (1) gives 8·34/2 = 136; if n_X ≠ 0 and n_Y ≤ 6, (1) gives (6·34 + 2·34 + 2·6)/2 = 142; let n_X ≠ 0 and n_Y = 8. By (B′) k_Y is (2,2,2,0,0), (4,0,2,0,0) or (4,2,0,0,0): 0 at c_4. By (A′) k_X is (4,2,2,0,0) or (0,3,3,1,1): 0 or 1 at c_4. The class c_4 has two elements, so k_Z ≥ 1 there. One full group (4,4,2,2,2) of A^Z at level i would have the class sizes s − k_Z = (4,4,2,2,2) in some order, so 2 − k_Z ∈ {4, 2} at c_4 and at c_5, that is k_Z = 0 at both: not so. At a level above i, A^Z is one group only if it lies in one c_t ((L)), and fourteen elements do not (c_1 has six). So the first live level of 5 of A^Z is not one full group (4,4,2,2,2), and by the last sentence of the statement of T14's Lemma N14, n_Z ≤ 32; (1) gives (8·32 + 2·32 + 2·8)/2 = 168. Neither (C′) nor Statement N14⁺⁺ is used. (c) 8984 − 7056 − 6·224 = 584 < 662. (d) The counts of part 3. ∎

### Proofs of what was added after the two referees' reports (read by nobody)

**Proof of Fact (S).** This is the first step of the proof of Lemma E864 (1): ε ∈ S′ is bad at 3^(j_0)·e, 3 ∤ e; the three slices at a root y of order e are equal (Lemma T); by (G), (ε|C, −ε|C′) is a signing of C ∪ C′ bad at e, so it lies in N(C ∪ C′); its sum is σ(C) − σ(C′) ≠ 0, so it lies in N′(C ∪ C′). If n_X = |N′(Y ∪ Z)| = 0 this cannot happen for C = Y, C′ = Z: σ(Y) = σ(Z). Likewise for n_Y and n_Z. Three different sums need all three sets non-empty. ∎

**Proof of Lemma E864⁺.** (The first referee's argument for (2⁺), checked line by line; where its report is short I filled in the vectors.)

*(2⁺), s = (4,4,4,4,2).*
- *n_X = 0.* S′ = T_X, and in the proof of Lemma E864 (2) the signings of T_X are the 16 with η of five equal sums and, if p ∈ {a, b}, 4 with η of fourteen equal signs w. These four have ε = w on X, −w on Y, −w on Z ∩ c_b and σ(Z ∩ c_a) = 0: so σ(Y) = −6w and σ(Z) = −2w. By Fact (S), σ(Y) ≠ σ(Z) needs N′(Y ∪ Z) ≠ ∅, that is n_X ≠ 0. So they do not occur, and |S′| ≤ 16.
- *n_X ≠ 0, n_Y = 0.* By (1), T_X = T_Z = ∅: S′ = T_Y; and σ(X) = σ(Z) by Fact (S). Let ε ∈ T_Y. (ε|Y, −ε|Z) ∈ N′(A^X) has ten equal signs (Statement N10⁺ (i): by (A) the structure of A^X is (2,2,2,2,2)): ε = w on Y, −w on Z, so σ(Z) = −4w = σ(X). Then η = (ε|Y, −ε|X) ∈ N′(A^Z) has not fourteen equal signs (that would be σ(X) = −8w). By (C) it has five equal sums other than 0 on the classes of A^Z; so N_5(A^Z) ≠ ∅, and by the proof of (C) k_Z is 2 at two classes of four c_a, c_b and 0 elsewhere. With k_X = (2,2,2,2,0) (A): k_Y is 0 at c_a, c_b and 2 at the two other classes of four c, c′ and at c_5. The classes of A^Z: at c_5 the two elements of Y, with ε = w: the common sum is 2w; at c_a and at c_b the two elements of X, where −ε has sum 2w: ε = −w there; at c (and at c′) two elements of Y with sum 2w and two of X: 2w − σ(X ∩ c) = 2w, so σ(X ∩ c) = 0 (2 ways each). With the two values of w: at most 2·2·2 = 8.
- *n_X ≠ 0, n_Y ≠ 0.* k_X = (2,2,2,2,0) by (A); k_Y is 0 at c_5 and at one class of four c_p and 2 at the three others by (B); so k_Z is 2 at c_p and at c_5 and 0 elsewhere. A^Z does not meet c_5, so N_5(A^Z) = ∅ and by (C) N′(A^Z) lies in the two signings with fourteen equal signs. By (B) the signings of N′(A^Y) have five equal sums ±2 on the classes of A^Y, which are: at c_5 the two elements of Z; at c_p two elements of X and two of Z; at each other class of four two elements of X. By Statement N10⁺ (i) the signings of N′(A^X) have ten equal signs.
  *T_X = ∅.* Let ε ∈ T_X: (ε|X, −ε|Y) ∈ N′(A^Z) gives ε = w on X, −w on Y; (ε|X, −ε|Z) ∈ N′(A^Y) has the common sum 2w (the classes that hold two elements of X only), so ε = −w on Z ∩ c_5 and σ(Z ∩ c_p) = 0. Then σ(Y) = −6w ≠ σ(Z) = −2w, and by Fact (S) (ε|Y, −ε|Z) ∈ N′(A^X) would have ten equal signs: but it is −w on Y and +w on Z ∩ c_5. Impossible.
  *T_Y = ∅.* Let ε ∈ T_Y: (ε|Y, −ε|Z) ∈ N′(A^X) gives ε = w on Y, −w on Z; (ε|Y, −ε|X) ∈ N′(A^Z) gives ε = −w on X. Then σ(X) = −8w ≠ σ(Z) = −4w, and by Fact (S) (ε|X, −ε|Z) ∈ N′(A^Y) would have five equal sums: but its sum is +2w at c_5 and −2w at a class with two elements of X only. Impossible.
  *T_Z.* Let ε ∈ T_Z: (ε|Z, −ε|Y) ∈ N′(A^X) gives ε = u on Z, −u on Y; (−ε|X, ε|Z) ∈ N′(A^Y) has five equal sums, 2u at c_5; so −ε = u on X outside c_p, and at c_p: −σ(X ∩ c_p) + 2u = 2u, σ(X ∩ c_p) = 0 (2 ways). With the two values of u: at most 4.
So |S′| ≤ 16 in every case.

*(3⁺), s = (6,4,4,2,2).* **If n_X ≠ 0, then n_Y is 0 or 8** (mine). Let n_X ≠ 0 and N′(A^Y) ≠ ∅. A^Y has a live level of 5 (Lemma N12: N′ = N_5 ∪ N_7; without a live level N_5 = ∅ and no signing outside F_0 is bad at 7^l alone: the two sentences from "Exactness"; or: by (F2) a signing of N′(A^Y) is bad at some e′ > 1, 3 ∤ e′, all of whose levels are live for A^Y; without a live level of 5, e′ is prime to 15 and the signing has sum 0 by T18's Fact E). *The first live level i_A of A^Y is i.* If i_A > i: by (M) A^Y has exactly one full group at level i_A, inside c_1, with five or six elements, and no class of A^Y modulo 5^(i_A) has six elements: N_7(A^Y) = ∅; and a signing outside F_0 bad at 5^(i_A) would have five equal sums other than 0 in that full group ((F1)), so its sizes would be of one parity, (1,1,1,1,1), and the seven other elements of A^Y would lie in groups that are not full, in subclasses of sum 0, hence of even size: seven is odd. So N′(A^Y) = ∅: excluded. So A^Y meets all five classes c_t and is one group at level i with the class sizes s − k_Y = k_X + k_Z. *If N_5(A^Y) ≠ ∅:* five equal sums other than 0 on five classes of one parity with twelve elements: five even sizes, (4,2,2,2,2) in some order (five sizes of at least 2 with a 6 among them add up to at least 14); then no class has six elements, N_7(A^Y) = ∅, and n_Y = |N_5(A^Y)| = 2·4 = 8. *If N_5(A^Y) = ∅:* N_7(A^Y) ≠ ∅, so some class of A^Y modulo 5^i has at least six elements: it is c_1, and k_Y = 0 at c_1. By (A′) k_X is (4,2,2,0,0) or (0,3,3,1,1); the second leaves at c_1 only elements of Y and Z, and then Y ∪ Z ⊃ c_1 with k_Y = 0 there gives k_Z = 6 at c_1: impossible (Z has four elements). So k_X = (4,2,2,0,0), k_Z = 2 at c_1; A^Y meets c_4 and c_5, where X has no element: k_Z ≥ 1 at each; so k_Z = (2,0,0,1,1) and A^Y has the class sizes (6,2,2,1,1). A signing η of N_7(A^Y) is bad at 7^l or at 7^l·5^i, and it is outside F_0. Bad at 7^l alone is excluded (the sentence from "Exactness", or Fact E). If η is bad at 7^l·5^i, then by (F1) (p = 5, level i, x a root of order 7^l) the one group of A^Y at level i is flat at x: its five slices are equal. For the class D of two elements at c_2 and the class {b} of one element at c_4, (G) makes (η|D, −η(b)) a signing of three elements bad at 7^l, 3 ∤ 7^l: but N of three elements is empty (8.3). So N_7(A^Y) = ∅ and N′(A^Y) = ∅: excluded. Hence n_Y = 8. ∎ (The first referee's route to its 14 for this case, which I checked too: by the claim in T18's proof of Lemma E666 (3), k_Y is 0 at c_1 and at most 1 at c_4 and c_5; with (A′) k_X = (4,2,2,0,0), k_Y = (0,2,2,1,1), k_Z = (2,0,0,1,1); A^Z has the classes (4,4,4,1,1), of mixed parity, so N_5(A^Z) = ∅, and no class of six, so n_Z ≤ 2 by Statement N14⁺⁺ (iii); (1) gives (6·2 + 2·2 + 2·6)/2 = 14. Every step holds; the vector k_Y is the same as mine.)
*The bounds.* If n_X ≠ 0: n_Y = 0 gives S′ = T_Y and |S′| ≤ n_X·n_Z/2 ≤ 34; n_Y = 8 gives |S′| ≤ 18 (Lemma E864 (3), by (C′)). If n_X = 0: |S′| ≤ n_Y·n_Z/2 ≤ 136. So |S′| ≤ 136.

*(4⁺).* As the proof of Lemma E864 (4), with 16 for 34 and 136 for 142: 16 + 544 = 560, 136 + 512 = 648; 178 + 482 = 660, 178 + 480 = 658, 178 + 484 = 662; 178 + 288 = 466. *The lowest range with Remark N18′ (ii)* ("Lemma N18 (d) holds for 140 < |N_5(B) \ F_0(B)| ≤ 256 …; so |N′(B)| ≤ 140 + 288 = 428 if |N_5(B) \ F_0(B)| ≤ 140"): if |N_5(B) \ F_0| ≤ 140, 178 + 428 = 606; if 140 < |N_5(B) \ F_0| ≤ 256, |N′(B)| ≤ 256 + 32 and the sum is at most 466. (The standing of Remark N18′ in T18's final text, in its words: "ADDED AFTER THE REPORTS: the first referee's (its (i), (ii), (iii), "not required: what follows and is not drawn"); written out and checked by me; tested by me (part 3); read since by the first referee, whose statements they are, at its second look …, which is not an independent reading". Without it the last sum is 634, as returned; nothing else here uses it.) The largest of the sums is 662 in both readings. *One full group (4,4,4,4,2):* by Theorem R8's cover, 7056 + 1248 + 560 = 8864; the third named multiset of part 3 has 8864 = 7056 + 16 + 1248 + 544. ∎

**Proof of Remark E864″.** (a) In the proof of (1) the signings η = (ε|X, −ε|Y) and η′ = (ε|X, −ε|Z) are both bad at the one e for which ε is bad at 3^(j_0)·e; so ε ↦ (η, η′) maps T_X one-to-one into the pairs counted by P_X. Likewise for T_Y, T_Z. (b) By the proof of Theorem R8, |III \ F_0| ≤ 6·(the number of pairs of Remark P86′). By the proof of that remark the pairs number at most 160 if O_8 or O_6 is empty, at most 128 if both are non-empty and j_6 = j_8, at most 204 if j_6 < j_8, and for j_6 > j_8 at most 168, 188, 160, 120, 208, 136 for the 3-splits (6,2), (5,3), (6,1,1), (4,3,1), (4,2,2), (3,3,2) of the class of eight. So more than 204 pairs, that is |III \ F_0| > 1224, needs j_6 > j_8, both sets non-empty and the 3-split (4,2,2). ∎

**Proof of Remark R8″.** The count of the second referee's multiset (part 3); Lemma E864⁺ (4⁺); 178 + 516 = 694 > 680. ∎

## 3. The tests

All counts are exact, from the definition, over all signings (the half with first sign +, doubled). 'Bad at d' is computed by `lib18.py`, T18's counter, copied unchanged into my folder (the tensor basis of Z[ζ_d], one random integer functional as a screen, then the whole integer vector; I read it). `r8lib.py` (mine) builds from it the pieces E, S′, III \ F_0, N′, Bad \ F_0 of a multiset and |N′(A)| of a sub-multiset. **Second counter:** `named864.py` counts each named multiset also with `rcount.py`, the counter of T18's third referee (copied unchanged), and ASSERTS that the two totals are equal and equal to 48620 + Bad \ F_0 of the pieces:

```
Z_2835 [453, 453, 672, 672, 961, 961, 1350, 1350, 1509, 1509, 1951, 1951, 2171, 2171, 2306, 2306, 2401, 2401]: 57496 bad signings by both counters (EQUAL); first split (8, 6, 4) at level 1; outside F_0: 8876; pieces E 7056, S' 120, III 1248, N' 452 (their sum 8876); s = (10, 2, 2, 2, 2), k_X = (0, 2, 2, 2, 2), k_Y = (6, 0, 0, 0, 0), k_Z = (4, 0, 0, 0, 0); n_X, n_Y, n_Z = (0, 8, 30); classes modulo 7: (4, 4, 2, 2, 2, 2, 2)  [the best of T18's third referee's search (its section 4)]
Z_2835 [117, 206, 300, 406, 819, 942, 1090, 1234, 1413, 1515, 1637, 1637, 1745, 1954, 1968, 2026, 2601, 2719]: 57468 bad signings by both counters (EQUAL); first split (8, 6, 4) at level 1; outside F_0: 8848; pieces E 7056, S' 0, III 1248, N' 544 (their sum 8848); s = (4, 4, 4, 4, 2), k_X = (2, 1, 2, 1, 2), k_Y = (1, 2, 0, 3, 0), k_Z = (1, 1, 2, 0, 0); n_X, n_Y, n_Z = (0, 0, 0); classes modulo 7: (4, 4, 2, 2, 2, 2, 2)  [T18's best for (8,6,4) (its test_rows output)]
Z_2835 [0, 3, 81, 245, 249, 405, 407, 407, 650, 813, 1396, 1468, 1701, 1702, 1801, 2107, 2679, 2683]: 57484 bad signings by both counters (EQUAL); first split (8, 6, 4) at level 1; outside F_0: 8864; pieces E 7056, S' 16, III 1248, N' 544 (their sum 8864); s = (4, 4, 4, 4, 2), k_X = (2, 2, 0, 2, 2), k_Y = (0, 2, 2, 2, 0), k_Z = (2, 0, 2, 0, 0); n_X, n_Y, n_Z = (0, 8, 32); classes modulo 7: (4, 4, 2, 2, 2, 2, 2)  [the largest of my own built multisets (mode tree of test864.py)]
```

(The first line confirms what Remark R8′ (d) says of the third referee's multiset; the third is the largest that my own built multisets reached, in the first run of the mode `tree` below.)

**What `test864.py` ASSERTS for every multiset B with 3-split (8,6,4)** (function `check18`; X, Y, Z found from the multiset; n_X, n_Y, n_Z counted from the definition as |N′| of the ten, twelve, fourteen elements; T_X, T_Y, T_Z as sets of signings):
- G1: |E| = 7056 exactly (the signings with three equal sums other than 0, and those of them in II: the same number); a signing bad at a d with 0 < v_3(d) < j_0 lies in N.
- G2: n_X ≤ 2, n_Y ∈ {0, 4, 6, 8}, n_Z ≤ 34.
- G3: **Lemma E864 (1)**: S′ = T_X ∪ T_Y ∪ T_Z and |T_X| ≤ n_Y·n_Z/2, |T_Y| ≤ n_X·n_Z/2, |T_Z| ≤ n_X·n_Y/2.
- G4: |S′| ≤ 178; |N′| ≤ 544; **|S′| + |N′| ≤ 662 (Lemma E864 (4))**; |III \ F_0| ≤ 1248; **Bad \ F_0 ≤ 8966 (Theorem R8)**.
- G5: Lemma N18 as used: with P5 = the number of signings outside F_0 bad at a power of 5: P5 ≤ 168 ⇒ |N′| ≤ 456; 168 < P5 ≤ 256 ⇒ |N′| ≤ 288; P5 > 256 ⇒ B is one full group of one of the five structures at a level of 5 and |N′| ≤ 544, 512, 482, 480, 484.
- If B is one full group (4,4,4,4,2) at level 1 or 2 of 5: H1: (A); H2: (B) (n_Y ∈ {0, 8}; the vector; and N′(X ∪ Z) = "bad at 5^i outside F_0" as sets); H3: (C) (the vector if n_Z > 2; and N′(X ∪ Y) ⊂ "bad at 5^i" ∪ {fourteen equal signs} as sets); H4: |S′| ≤ 34, and |S′| ≤ 20 if n_X = 0.
- If B is one full group (6,4,4,2,2): K1: (A′); K2: (B′); K3: (C′), n_Z ≤ 2; K4: |S′| ≤ 142.
- For every multiset A of fourteen elements met (the X ∪ Y of each B on Z_(3m); those of the mode `n14`; and, with the same two assertions in `exh14.py`, every multiset of fourteen elements on Z_35 that meets all seven classes modulo 7) (function `check14`): M1: without a live level of 5 every signing of N′(A) has fourteen equal signs (Statement N14⁺⁺ (i)); M2: if no class of A modulo 5^(i_1) has six or more elements, every signing of N′(A) is bad at 5^(i_1) or has fourteen equal signs (Statement N14⁺⁺ (iii)).
- Mode `pairs` (a class of eight and a class of six on one modulus, the pairs counted over all 256·64 pairs of signings): at most 160 pairs if O_8 or O_6 is empty; at most 128, 208, 204 if both are not empty and j_6 = j_8, j_6 > j_8, j_6 < j_8 (T16's Remark P86′ with its cases); |O_8| ≤ 8, |O_6| ≤ 2.

**NOT asserted by any program of mine:** Statement N14⁺⁺ (ii) as such (no program computes N_7x by its definition; asserted is its consequence (iii), M2); the three sub-bounds 18, 34 of (2) and 18 of (3) as such (they follow from G3 with the asserted values of the n_C); "n_Y ≤ 6 or 8" is asserted as G2; anything for split levels above 2, and for split level 2 only the multisets of the kind h5 (those of h1 to h4 moved one level of 3 down; no 3-trees inside the classes there); the nine structures of Lemma N14; Lemma C18 (5) beyond "more than 256 only for the five structures".

**Met or only bounded** (every number of this paragraph is put in by `met864.py` from the outputs below: largest values are the largest over the 12 outputs of `test864.py` and `hand864.py` for eighteen elements named below, numbers of multisets are sums over them). Multisets of eighteen elements put through `check18`: **44721** (1810 of them, of the kind h5, with split level 2; all others with split level 1); of fourteen elements put through `check14`: 29879 as their X ∪ Y and 247354 built in the mode `n14`.
- |E| = 7056: met (asserted as an equality for every multiset). 1248 for III \ F_0: **met** (2086 multisets).
- (1): each of the three inequalities is **met with equality** by multisets with T_C not empty: |T_X| = n_Y·n_Z/2 in 20 multisets, |T_Y| = n_X·n_Z/2 in 38, |T_Z| = n_X·n_Y/2 in 2129; the largest |T_X|, |T_Y|, |T_Z| met are 120, 32, 8; the largest n_X, n_Y, n_Z met are 2, 8, 34. The 178: only bounded (largest |S′| met: 120).
- (2), (4,4,4,4,2): 6218 multisets; of them 225 with n_X ≠ 0, 3230 with n_Y = 8, 3588 with n_Z > 2 (so (A), (B), (C) are asserted on cases that occur). 34 and 20: **only bounded**: the largest |S′| met is 16 with n_X = 0 and 8 with n_X ≠ 0. (After the reports: the bound is 16, attained: Lemma E864⁺ (2⁺).)
- (3), (6,4,4,2,2): 13280 multisets; n_X ≠ 0 with k_X = (4,2,2,0,0) in 2364 and with k_X = (0,3,3,1,1) in 2369; n_Y = 8 in 3000; n_Y = 4 or 6 in 1587; the case (C′) (n_X ≠ 0 and n_Y = 8; asserted n_Z ≤ 2) in 2128. 142: **only bounded**: the largest |S′| met is 32 with n_X = 0 and 16 with n_X ≠ 0. (After the reports: the first referee's runs met 18 with n_X ≠ 0; its multiset is counted in the block added after the reports; the bounds are 136 and 34: Lemma E864⁺ (3⁺).)
- (4): 662 **only bounded**: the largest |S′| + |N′| met is 560 in these runs and 572 in the family counts and climbs (and in the third referee's multiset). By structure (multisets; largest |N′|, largest |S′|, largest |S′| + |N′| met in these runs): (4,4,4,4,2): 6218; 544, 16, 560; (6,4,4,2,2): 13280; 512, 32, 544; (6,6,2,2,2): 3600; 482, 48, 530; (8,4,2,2,2): 4593; 480, 64, 540; (10,2,2,2,2): 3143; 452, 120, 540; the range 169 to 256: 2170; 288, 60, 288; the range up to 168: 11717; 252, 36, 252. So of Lemma N18's numbers as used, 544, 512, 482, 480 and 288 are met by these multisets, and 456 is not; 484 is not met by THESE multisets, but it is met: by the second referee's multiset (counted in the block added after the reports), and T18's own test output has N′ = 484 for (10,2,2,2,2), as the second referee points out. (Changed after the second referee's report, its change 1: as returned 'and 484 and 456 are not'.)
- Theorem R8: 8966 **only bounded**: the largest Bad \ F_0 of a multiset built by these runs is 8864; of the named multisets: 8876, 8848, 8864. (After the reports: 8908, the second referee's multiset.)
- Statement N14⁺⁺, in the mode `n14`: M1 asserted on 88187 multisets of fourteen elements without a live level of 5 (largest |N′| met: 2); M2 on 97185 with a live level and classes of at most five (largest |N′| met: 34; in 11812 of them the two signings with fourteen equal signs are in N′ and are not bad at the power of 5); 61982 have a class of six or more (M2 says nothing), and 259 of those have a signing of N′ that is neither bad at 5^(i_1) nor of fourteen equal signs: the builder does make signings of the kinds N_7x and N_11, and they occur only beside a class of six or more.
- Statement N14⁺⁺ **exhaustively on Z_35** (`exh14.py`): 15 structures of 7 with seven occupied classes (all partitions of fourteen into seven parts), 15 of them gone through completely; 2203076 multisets of fourteen elements (one from each orbit of the affine maps of Z_5 and of the permutations of the classes of 7 of equal size); M1 asserted on 801465 of them (no live level of 5), M2 on 1034562 (five classes of at most five; largest |N′| among them: 34); 367049 have a class of six or more, and 22 of those have a signing of N′ that is neither bad at 5 nor of fourteen equal signs; the least size of the largest class modulo 5 among those is 6. So on Z_35 a signing of N′ outside N_5 and outside the two signings with fourteen equal signs occurs only beside a class of six or more: this is (ii) and (iii) for one level of 5 and of 7, on every such multiset.
- Remark P86′: 214893 pairs of classes; the four case bounds 160, 128, 208, 204 are each **met**: {'both not empty, j_6 < j_8': 204, 'one of O_8, O_6 empty': 160, 'both not empty, j_6 > j_8': 208, 'both not empty, j_6 = j_8': 128}; 208 pairs in 5041 of them.

**The runs.** (A few lines of each output, chosen by program: the title, the numbers of multisets by kind, the last lines; the largest values are in the paragraph above; the whole outputs are the files named.)

1. `test864.py exh15 1 600`, output `t-exh15.out`: **every** triple of vectors (k_X, k_Y, k_Z) of the five heavy structures on Z_15 (nothing but one level of 5), one from each orbit of the permutations of the classes of equal size (on Z_15 the counts do not change under such a permutation: badness at 5 and at 15 depends only on the five sums of each class and their differences):

```
mode exh15, seed 1: every triple (k_X, k_Y, k_Z) of the five heavy structures
   count  complete rounds over all triples of the five structures: 1
   count  vector triples of (10, 2, 2, 2, 2) up to permutations of classes of equal size (all of them: 104 of 1138): 104
   count  vector triples of (4, 4, 4, 4, 2) up to permutations of classes of equal size (all of them: 301 of 5443): 301
   count  vector triples of (6, 4, 4, 2, 2) up to permutations of classes of equal size (all of them: 1172 of 3873): 1172
   count  vector triples of (6, 6, 2, 2, 2) up to permutations of classes of equal size (all of them: 353 of 2761): 353
   count  vector triples of (8, 4, 2, 2, 2) up to permutations of classes of equal size (all of them: 563 of 2256): 563
   no assertion failed; 118 seconds
```

2. `test864.py exh105 1 480`, output `t-exh105-1.out`: the same triples on Z_105, each with residues modulo 7 drawn anew (structures of 7 placed at random or pair by pair; X ∪ Y in seven pairs; few classes; random), in rounds over all triples until the clock (two rounds complete, the third cut):

```
mode exh105, seed 1: every triple (k_X, k_Y, k_Z) of the five heavy structures
   count  STOPPED BY THE CLOCK in round: 3
   count  fourteen as X u Y of a built eighteen: 6008
   no assertion failed; 480 seconds
```

3. `test864.py rand 1 480`, output `t-rand-1.out`: multisets on Z_(3m), m ∈ {5, 7, 25, 35, 55, 65, 175, 245, 275, 385}: the residues modulo 5 or 25 by the five heavy structures or by seventeen other arrangements or random, at level 1 (with random, grouped or constant second digits) or at level 2; modulo 7 or 49 by structures, X ∪ Y in seven pairs, few classes or random; modulo 11, 13 with a full group of single elements or few classes (a second run, `test864.py rand 2 420`, output `t-rand-2.out`, passed too; its two lines follow the first run's):

```
mode rand, seed 1
   count  eighteen on Z_(3m), m in [35, 25, 175, 55, 65, 385, 5, 7, 245, 275]: 5195
   count  eighteen, at most 168 at the powers of 5: 2783
   count  eighteen, between 169 and 256 at the powers of 5: 4
   count  eighteen, heavy (10, 2, 2, 2, 2): 486
   count  eighteen, heavy (4, 4, 4, 4, 2): 428
   count  eighteen, heavy (6, 4, 4, 2, 2): 515
   count  eighteen, heavy (6, 6, 2, 2, 2): 415
   count  eighteen, heavy (8, 4, 2, 2, 2): 564
   no assertion failed; 480 seconds
```
```
mode rand, seed 2
   count  eighteen on Z_(3m), m in [35, 25, 175, 55, 65, 385, 5, 7, 245, 275]: 7244
   no assertion failed; 420 seconds
```

4. `hand864.py KIND 1 SECONDS` for the kinds h1 to h6, outputs `t-h1-1.out` to `t-h6-1.out`: the rare cases, built by hand and put through the same `check18`: h1: (6,4,4,2,2) with k_X = (0,3,3,1,1) and n_X ≠ 0 (the ten elements Y ∪ Z are ((6,1,1,1,1); 0) at 5 and (4,1^6) at 7); h2: (4,4,4,4,2) with n_Y = 8 and n_Z > 2 (the case of the count 16 + 4), X ∪ Y in seven pairs modulo 7 in half of them; h3: the case (C′) on Z_75 and Z_525 with the class of six split at level 2 of 5; h4: the middle range, the structures of T18's Lemma N18 (d) at level 2 of 5; h5: one of h1 to h4 at random with every element b replaced by 3b + 1 on the modulus 3n (split level 2; on Z_315, Z_225, Z_1575); h6: (6,4,4,2,2) with k_Y = (0,1,3,1,1) and n_Y = 6 (the twelve elements X ∪ Z have a class of six at 5 and (6,1^6) at 7: the signings of N′(X ∪ Z) with largest prime 7; the other builders never made n_Y = 4 or 6 under (6,4,4,2,2)):

```
hand864.py, kind h1, seed 1
   count  (6,4,4,2,2) with n_X != 0, k_X = (0, 3, 3, 1, 1): 1939
   count  eighteen built by hand864.py, kind h1: 1939
   no assertion failed; 100 seconds
```
```
hand864.py, kind h2, seed 1
   count  (4,4,4,4,2) with n_Y = 8: 1887
   count  (4,4,4,4,2) with n_Z > 2: 1887
   count  eighteen built by hand864.py, kind h2: 1887
   no assertion failed; 100 seconds
```
```
hand864.py, kind h3, seed 1
   count  (6,4,4,2,2) with n_X != 0 and n_Y = 8: 1652
   count  (6,4,4,2,2) with n_X != 0, k_X = (4, 2, 2, 0, 0): 1652
   count  (6,4,4,2,2) with n_Y = 8: 1652
   count  eighteen built by hand864.py, kind h3: 1652
   count  eighteen with n_X, n_Y, n_Z all not 0: 346
   no assertion failed; 100 seconds
```
```
hand864.py, kind h4, seed 1
   count  eighteen built by hand864.py, kind h4: 1874
   count  eighteen, at most 168 at the powers of 5: 132
   count  eighteen, between 169 and 256 at the powers of 5: 1742
   no assertion failed; 110 seconds
```
```
hand864.py, kind h5, seed 1
   count  (4,4,4,4,2) with n_Y = 8: 469
   count  (4,4,4,4,2) with n_Z > 2: 469
   count  (6,4,4,2,2) with n_X != 0 and n_Y = 8: 459
   count  (6,4,4,2,2) with n_X != 0, k_X = (0, 3, 3, 1, 1): 430
   count  (6,4,4,2,2) with n_X != 0, k_X = (4, 2, 2, 0, 0): 459
   count  (6,4,4,2,2) with n_Y = 8: 459
   count  eighteen built by hand864.py, kind h5: 1810
   count  eighteen with n_X, n_Y, n_Z all not 0: 82
   count  eighteen with split level 2: 1810
   count  eighteen, at most 168 at the powers of 5: 35
   count  eighteen, between 169 and 256 at the powers of 5: 417
   no assertion failed; 150 seconds
```
```
hand864.py, kind h6, seed 1
   count  (6,4,4,2,2) with n_Y = 6: 1587
   count  eighteen built by hand864.py, kind h6: 1587
   no assertion failed; 100 seconds
```

5. `test864.py tree 1 420`, output `t-tree-1.out`: the whole row on moduli with 9, 27, 81, 243 (Z_27, Z_81, Z_135, Z_405, Z_315, Z_945, Z_1215, Z_2835): random 3-trees inside the three classes, in half of the multisets the tree that has III = 1248 (X = [0,0,0,0,1,1,2,2] and Y = three pairs one level deeper) with one of its classes redrawn at times; residues at 5 and 7 by the heavy structures, placed pair by pair or at random (a second run, `test864.py tree 2 420`, output `t-tree-2.out`, passed too; its lines follow the first run's):

```
mode tree, seed 1
   count  eighteen with a 3-tree, moduli [27, 81, 135, 405, 945, 2835, 315, 1215]: 6157
   count  eighteen, at most 168 at the powers of 5: 2307
   count  eighteen, heavy (10, 2, 2, 2, 2): 775
   count  eighteen, heavy (4, 4, 4, 4, 2): 746
   count  eighteen, heavy (6, 4, 4, 2, 2): 806
   count  eighteen, heavy (6, 6, 2, 2, 2): 749
   count  eighteen, heavy (8, 4, 2, 2, 2): 774
   largest met  BAD: 8864
   largest met  III: 1248
   equality met  III outside F_0 = 1248: 989 multisets
   no assertion failed; 420 seconds
   the largest Bad outside F_0 met: 8864 (E 7056, S' 16, III 1248, N' 544) on Z_2835 [0, 3, 81, 245, 249, 405, 407, 407, 650, 813, 1396, 1468, 1701, 1702, 1801, 2107, 2679, 2683]
```
```
mode tree, seed 2
   count  eighteen with a 3-tree, moduli [27, 81, 135, 405, 945, 2835, 315, 1215]: 6875
   largest met  BAD: 8864
   largest met  III: 1248
   equality met  III outside F_0 = 1248: 1097 multisets
   no assertion failed; 420 seconds
   the largest Bad outside F_0 met: 8864 (E 7056, S' 16, III 1248, N' 544) on Z_2835 [162, 243, 245, 901, 972, 1059, 1380, 1464, 1541, 1711, 1785, 1882, 1946, 2188, 2268, 2270, 2593, 2692]
```

6. `test864.py n14 1 300`, output `t-n14-1.out`: Statement N14⁺⁺ on multisets of fourteen elements on Z_5, Z_7, Z_25, Z_35, Z_55, Z_175, Z_245, Z_385: modulo 7 the structures of case (C) of T14's proof ((8,1^6), (6,1^6), (5,4,1^5), (6,3,1^5), (4,3,3,1^4), (4,3,1^5), (4,1^6), (3,1^6), (1^7) with elements outside), (2^7), two (1^7); modulo 5 or 25 random, or the single elements of the group of 7 in one class, or arrangements with classes of at most five, or with a class of six to ten. (The line "neither bad at 5^(i_1) nor of fourteen equal signs" counts multisets WITH a class of six or more that have such a signing: the builder does make signings of the kinds N_7x and N_11, and only there.)

```
mode n14, seed 1
   count     of them with a signing of N' that is neither bad at 5^(i_1) nor of fourteen equal signs: 259
   count     of them with the two signings of fourteen equal signs in N' (not bad at the power of 5): 11812
   count  fourteen built in mode n14: 247354
   count  fourteen with a class of six or more modulo 5^(i_1) (M2 says nothing): 61982
   count  fourteen with a live level of 5 and classes of at most five: 97185
   count  fourteen without a live level of 5: 88187
   largest met  N' of fourteen without a live level of 5: 2
   largest met  N' of fourteen, classes of at most five: 34
   no assertion failed; 300 seconds
```

6b. `exh14.py 840 …`, four runs, outputs `t-exh14-A.out` to `t-exh14-D.out`: **Statement N14⁺⁺ exhaustively on Z_35**: for each of the fifteen partitions of fourteen into seven parts as the sizes of the classes modulo 7 (so that the fourteen are one full group at level 1 of 7), every way to give the elements residues modulo 5, one from each orbit of the affine maps of Z_5 and of the permutations of the classes of 7 of equal size; M1 and M2 asserted for each. (These orbits are all multisets with that structure of 7: an affine map of Z_5 comes from one of Z_35; and badness at 5, at 7 and at 35 does not change when the seven classes modulo 7 are permuted, since a signing is bad at 35 exactly if the seven slices of the classes at a fifth root of unity are equal.) The first lines of the fifteen structures:

```
structure of 7 (8, 1, 1, 1, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (2, 2, 2, 2, 2, 2, 2) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (7, 2, 1, 1, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (4, 3, 2, 2, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
```
```
structure of 7 (3, 3, 2, 2, 2, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (5, 3, 2, 1, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
```
```
structure of 7 (4, 3, 3, 1, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (6, 3, 1, 1, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (4, 2, 2, 2, 2, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (3, 3, 3, 2, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
```
```
structure of 7 (5, 4, 1, 1, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (6, 2, 2, 1, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (5, 2, 2, 2, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (4, 4, 2, 1, 1, 1, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
structure of 7 (3, 2, 2, 2, 2, 2, 1) on Z_35: ALL assignments of residues modulo 5 gone through; no assertion failed
```

7. `test864.py pairs 2 240`, output `t-pairs-2.out` (and a first run with seed 1 of 20 seconds, which passed with the same four largest values; its output is not kept): T16's Remark P86′ on classes of eight and six on Z_9, Z_27, Z_81, Z_243, Z_729, Z_45, Z_135, Z_405, Z_63, Z_189, Z_315 (random 3-trees, the trees (4,2,2) and (2,2,2), pushed down by up to two levels; other residues constant, random or two-valued):

```
mode pairs, seed 2: T16's Remark P86' (at most 208; by cases 160, 128, 208, 204)
   count     both not empty, j_6 < j_8: 9171
   count     both not empty, j_6 = j_8: 12968
   count     both not empty, j_6 > j_8: 9049
   count     one of O_8, O_6 empty: 183705
   count  pairs of classes: 214893
   equality met  208 pairs: 5041 multisets
   no assertion failed; 240 seconds
   largest numbers of pairs met, by case: {'both not empty, j_6 < j_8': 204, 'one of O_8, O_6 empty': 160, 'both not empty, j_6 > j_8': 208, 'both not empty, j_6 = j_8': 128}
   largest met: 208 pairs on Z_135: [0, 0, 1, 1, 81, 81, 110, 110] with [0, 0, 30, 30, 60, 60]
```

**The exact counting asked for first, and the searches.** On Z_(3m) with X ≡ 0, Y ≡ 1, Z ≡ 2 modulo 3 the set III is empty and Bad \ F_0 = E ∪ S′ ∪ N′ with |E| = 7056 (asserted in every count), so the count of a multiset there is 7056 + |S′ ∪ N′|; and "E depends only on the classes; |III \ F_0| ≤ 1248 whatever the residues (Remark P86′); S′ and N′ depend only on the classes and the residues prime to 3." **(Changed after the second referee's report, its change 2, in its words: as returned "and E and III depend only on the residues modulo the power of 3, S′ and N′ only on the residues modulo the rest", which is false for III: the referee's planted pair on Z_189, two multisets with the same residues modulo 27 and |III \ F_0| = 0 and 240, is counted in the block added after the reports. The conclusion drawn here stands.)** So a multiset with more than 57604 bad signings and this first split would need |S′ ∪ N′| > 8984 − 7056 − 1248 = 680 for its residues prime to 3. `fam864.py heavy` counts multisets whose residues modulo 5 are one of the five heavy structures dealt to the classes at random, pair by pair, or targeted (s − k_Y a permutation of (4,2,2,2,2), s − k_Z of (4,4,2,2,2) or (6,2,2,2,2)), with a structure of 7 or none; `fam864.py climb` climbs on |S′ ∪ N′| from random and structured starts, moving one residue component of one or two elements. **Nothing above 572 was met** (as |S′| = 120, |N′| = 452, the pieces of the third referee's multiset; the climb on Z_105 came to it from a start of its own). No count came near 680, so I recounted nothing with two programs except the named multisets above. **(After the second referee's report, its change 1: "nothing above 572" is a record of my runs as returned, not of what is known: the second referee built a multiset with |S′| + |N′| = 604 = 120 + 484, by a second level of 5 that my family counts and climbs did not make; it is counted in the block added after the reports.)**

`fam-heavy35-2.out` (Z_105, 300 seconds; a first run of 20 seconds with seed 1 gave the same five best values, its output is not kept; triples are (|S′ ∪ N′|, |S′|, |N′|)) and `fam-heavy175-3.out` (Z_525, 150 seconds: the same with random second digits modulo 25 for half of the elements):

```
mode heavy, seed 2, m = 35, 300 seconds: multisets by structure of 5, with the largest |S' u N'| met (as |S' u N'|, |S'|, |N'|):
  (4, 4, 4, 4, 2): 1085 multisets; best (560, 16, 544) on Z_105 [0, 0, 1, 1, 28, 28, 30, 30, 32, 32, 36, 36, 38, 38, 69, 69, 82, 82]; k = ((4, 2, 0, 0, 2), (0, 2, 2, 2, 0), (0, 0, 2, 2, 0)), 7: (4, 4, 2, 2, 2, 2, 2)
  (6, 4, 4, 2, 2): 1085 multisets; best (544, 32, 512) on Z_105 [17, 18, 21, 50, 55, 65, 66, 70, 77, 78, 81, 82, 84, 85, 96, 97, 99, 100]; k = ((0, 4, 0, 2, 2), (4, 0, 2, 0, 0), (2, 0, 2, 0, 0)), 7: (4, 4, 2, 2,  …
  (6, 6, 2, 2, 2): 1085 multisets; best (530, 48, 482) on Z_105 [1, 1, 9, 9, 11, 11, 15, 15, 40, 40, 42, 42, 55, 55, 63, 63, 101, 101]; k = ((2, 0, 2, 2, 2), (4, 2, 0, 0, 0), (0, 4, 0, 0, 0)), 7: (4, 4, 2, 2, 2,  …
  (8, 4, 2, 2, 2): 1085 multisets; best (544, 64, 480) on Z_105 [1, 1, 3, 3, 27, 27, 40, 40, 50, 50, 65, 65, 70, 70, 81, 81, 84, 84]; k = ((0, 2, 2, 2, 2), (4, 2, 0, 0, 0), (4, 0, 0, 0, 0)), 7: (4, 4, 2, 2, 2, 2, 2)
  (10, 2, 2, 2, 2): 1085 multisets; best (572, 120, 452) on Z_105 [3, 3, 35, 35, 55, 55, 57, 57, 84, 84, 85, 85, 95, 95, 96, 96, 100, 100]; k = ((0, 2, 2, 2, 2), (6, 0, 0, 0, 0), (4, 0, 0, 0, 0)), 7: (4, 4, 2, 2, …
largest |S' u N'| met: 572 (Lemma E864 claims |S'| + |N'| <= 680)
```
```
mode heavy, seed 3, m = 175, 150 seconds: multisets by structure of 5, with the largest |S' u N'| met (as |S' u N'|, |S'|, |N'|):
  (4, 4, 4, 4, 2): 516 multisets; best (560, 16, 544) on Z_525 [6, 46, 78, 126, 143, 175, 204, 275, 316, 325, 327, 352, 384, 427, 453, 455, 473, 477]; k = ((0, 2, 2, 2, 2), (2, 2, 2, 0, 0), (2, 0, 0, 2, 0)), 7: ( …
  (6, 4, 4, 2, 2): 516 multisets; best (544, 32, 512) on Z_525 [40, 50, 76, 78, 92, 126, 129, 231, 250, 252, 256, 350, 354, 402, 415, 422, 475, 498]; k = ((0, 2, 2, 2, 2), (4, 2, 0, 0, 0), (2, 0, 2, 0, 0)), 7: (4 …
  (6, 6, 2, 2, 2): 515 multisets; best (530, 48, 482) on Z_525 [50, 70, 78, 85, 102, 166, 211, 251, 266, 300, 301, 305, 327, 346, 408, 429, 465, 504]; k = ((2, 0, 2, 2, 2), (2, 4, 0, 0, 0), (2, 2, 0, 0, 0)), 7: ( …
  (8, 4, 2, 2, 2): 515 multisets; best (544, 64, 480) on Z_525 [25, 70, 78, 125, 130, 201, 201, 204, 275, 275, 280, 297, 301, 301, 402, 440, 498, 519]; k = ((0, 2, 2, 2, 2), (4, 2, 0, 0, 0), (4, 0, 0, 0, 0)), 7:  …
  (10, 2, 2, 2, 2): 515 multisets; best (572, 120, 452) on Z_525 [50, 100, 102, 155, 162, 175, 215, 249, 250, 275, 288, 325, 325, 336, 385, 426, 468, 504]; k = ((0, 2, 2, 2, 2), (6, 0, 0, 0, 0), (4, 0, 0, 0, 0)), …
largest |S' u N'| met: 572 (Lemma E864 claims |S'| + |N'| <= 680)
```

`fam-climb35-3.out` (Z_105, 600 seconds), `fam-climb175-5.out` (Z_525, 300 seconds), `fam-climb385-6.out` (Z_1155, 300 seconds), their last lines:

```
mode climb, seed 3, Z_105, 600 seconds, 22 starts: largest |S' u N'| met 572 (|S'| 120, |N'| 452): [3, 10, 10, 12, 18, 20, 21, 54, 65, 69, 70, 80, 81, 85, 85, 95, 100, 102]
```
```
mode climb, seed 5, Z_525, 300 seconds, 11 starts: largest |S' u N'| met 544 (|S'| 0, |N'| 544): [51, 56, 93, 101, 127, 135, 208, 210, 210, 243, 244, 244, 262, 291, 303, 329, 340, 449]
```
```
mode climb, seed 6, Z_1155, 300 seconds, 9 starts: largest |S' u N'| met 528 (|S'| 16, |N'| 512): [82, 92, 150, 189, 242, 291, 328, 353, 406, 450, 504, 553, 667, 668, 711, 720, 915, 1021]
```

(The climbs on Z_525 and Z_1155 are short, with the numbers of starts that their lines show, and reached less than the family counts. The last line of the outputs of `fam864.py heavy` names 680, the number that the row needs: the program was written before Lemma E864 (4) had its 662.)

### Tests added after the two referees' reports

(Everything in this block was added after the reports. The outputs printed above are those of the text as returned and are left as they were.)

**The referees' multisets, counted here.** `named864.py named864b.txt` (both counters, asserted equal; output `named864b.out`):

```
Z_4725 [235, 235, 955, 955, 1595, 1595, 1675, 1675, 1701, 1701, 2703, 2703, 3354, 3354, 3402, 3402, 3890, 3890]: 57528 bad signings by both counters (EQUAL); first split (8, 6, 4) at level 1; outside F_0: 8908; pieces E 7056, S' 120, III 1248, N' 484 (their sum 8908); s = (10, 2, 2, 2, 2), k_X = (0, 2, 2, 2, 2), k_Y = (6, 0, 0, 0, 0), k_Z = (4, 0, 0, 0, 0); n_X, n_Y, n_Z = (2, 8, 30); classes modulo 7: (4, 4, 2, 2, 2, 2, 2)  [the second referee's multiset (its change 1): the third referee's of T18 with the class of ten in five pairs at level 2 of 5]
Z_105 [2, 9, 13, 28, 30, 30, 30, 43, 44, 51, 65, 72, 72, 72, 73, 86, 88, 103]: 56174 bad signings by both counters (EQUAL); first split (8, 6, 4) at level 1; outside F_0: 7554; pieces E 7056, S' 18, III 0, N' 480 (their sum 7554); s = (6, 4, 4, 2, 2), k_X = (0, 3, 3, 1, 1), k_Y = (6, 0, 0, 0, 0), k_Z = (0, 1, 1, 1, 1); n_X, n_Y, n_Z = (2, 0, 18); classes modulo 7: (12, 1, 1, 1, 1, 1, 1)  [the first referee's multiset with |S'| = 18 and n_X != 0 under (6,4,4,2,2) (its section 4)]
```

So the second referee's multiset on Z_4725 has 57528 bad signings and 8908 = 7056 + 120 + 1248 + 484 outside F_0, as its report says; and the first referee's multiset on Z_105 has |S′| = 18 with n_X ≠ 0 under (6,4,4,2,2) (the text as returned says, of its own runs, "16 with n_X ≠ 0": true of those runs, and no bound is touched: 18 = n_X·n_Z/2 ≤ 34). `pairsref.py named864b.txt` (output `pairsref.out`) gives for the same two multisets the pair counts of Remark E864″ (a):

```
Z_4725 [235, 235, 955, 955, 1595, 1595, 1675, 1675, 1701, 1701, 2703, 2703, 3354, 3354, 3402, 3402, 3890, 3890]: n_X, n_Y, n_Z = [2, 8, 30]; n_Y n_Z/2, n_X n_Z/2, n_X n_Y/2 = [120, 30, 8]; P_X, P_Y, P_Z = [120, 0, 0]; |T_X|, |T_Y|, |T_Z| = [120, 0, 0]; |S'| = 120; divisors prime to 3 at which a signing of N'(Y u Z) is bad: [25]; of N'(X u Z): [5]; of N'(X u Y): [5]  [the second referee's multiset (its change 1): the third referee's of T18 with the class of ten in five pairs at level 2 of 5]
Z_105 [2, 9, 13, 28, 30, 30, 30, 43, 44, 51, 65, 72, 72, 72, 73, 86, 88, 103]: n_X, n_Y, n_Z = [2, 0, 18]; n_Y n_Z/2, n_X n_Z/2, n_X n_Y/2 = [0, 18, 0]; P_X, P_Y, P_Z = [0, 18, 0]; |T_X|, |T_Y|, |T_Z| = [0, 18, 0]; |S'| = 18; divisors prime to 3 at which a signing of N'(Y u Z) is bad: [35]; of N'(X u Z): []; of N'(X u Y): [35]  [the first referee's multiset with |S'| = 18 and n_X != 0 under (6,4,4,2,2) (its section 4)]
```

`planted.py` (output `planted.out`): the second referee's planted pair on Z_189, two multisets with the same residues modulo 27 and different |III \ F_0| (its change 2):

```
first multiset on Z_189 [0, 0, 0, 0, 0, 0, 84, 168, 28, 28, 28, 28, 28, 28, 56, 56, 56, 56]: first split (8, 6, 4); residues modulo 27: [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 6]; modulo 7: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]; |III outside F_0| = 0 (E 7056, S' 0, N' 0, Bad outside F_0 7056)
second multiset on Z_189 [0, 162, 135, 108, 81, 54, 111, 6, 28, 28, 28, 28, 28, 28, 56, 56, 56, 56]: first split (8, 6, 4); residues modulo 27: [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 6]; modulo 7: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 6]; |III outside F_0| = 240 (E 7056, S' 0, N' 0, Bad outside F_0 7296)
```

**The added assertions.** `after864.py` runs `test864.py` and `hand864.py` unchanged (it executes their text) with the function `check18` wrapped: after every assertion of `test864.py` it ASSERTS for the same multiset:
- S1: **Fact (S), signing by signing**: for every signing of S′ and every two classes with different sums, the pair (ε|C, −ε|C′) lies in N′(C ∪ C′), counted from the definition.
- S2: **Remark E864″ (a), signing by signing**: for every signing of S′ there is one divisor e > 1 prime to 3 at which all three pairs are bad; and |T_X| ≤ P_X, |T_Y| ≤ P_Y, |T_Z| ≤ P_Z with the pair counts computed from the definition.
- R1: **Lemma E864⁺ (2⁺)**: under (4,4,4,4,2): |S′| ≤ 16; ≤ 8 if n_X ≠ 0 and n_Y = 0; ≤ 4 with T_X = T_Y = ∅ if both are not 0; |S′| + |N′| ≤ 560.
- R2: **Lemma E864⁺ (3⁺)**: under (6,4,4,2,2): |S′| ≤ 136; if n_X ≠ 0: |S′| ≤ 34 and n_Y ∈ {0, 8}; |S′| + |N′| ≤ 648.
- R3: T18's Remark N18′ (i), (ii) as used: P5 is not one of 141, …, 159, 163, …, 168; P5 ≤ 140 ⇒ |N′| ≤ 428; 140 < P5 ≤ 256 ⇒ |N′| ≤ P5 + 32.
- R4: **Remark E864″ (b)**: |III \ F_0| > 1224 ⇒ X has 3-split (4,2,2) and Y splits at a deeper level. (NOT asserted: that Y then has a bad signing outside its F_0.)

NOT asserted by these runs: the 606 as a sum (only |N′| ≤ 428, with |S′| ≤ 178 from before); "the first live level of A^Y is i" and the other steps of the proof of (3⁺) one by one (asserted is its conclusion, n_Y ∈ {0, 8}); the 8864 as a count (asserted are its three pieces 7056, 1248, 560).

**What the added runs met** (every number of this paragraph is put in by `met864b.py` from the outputs `a-*.out` of `after864.py` and `c-*.out`, `c2-*.out`, `c3-*.out` of `climb864.py` and `climb864b.py`; largest values are the largest over the 10 outputs, numbers of multisets are sums). Multisets of eighteen elements through the added assertions S1, S2, R1 to R4 (after every assertion of `test864.py`): **15416**; no assertion failed in any run.
- Fact (S) (S1) and the common divisor (S2) were asserted for every signing of S′ of every multiset. Signings of S′ with three different sums (half count over all multisets): 0. The pair counts: P_X below n_Y·n_Z/2 in 1341 multisets, P_Y below n_X·n_Z/2 in 257, P_Z below n_X·n_Y/2 in 29; |T_X| = P_X with T_X not empty in 1060 multisets, |T_Y| = P_Y in 77, |T_Z| = P_Z in 757 (so the sharper form of (1) is met with equality).
- (2⁺), (4,4,4,4,2): n_X = 0 in 2289 multisets, largest |S′| met **16** (asserted at most 16); n_X ≠ 0 and n_Y = 0 in 67, largest |S′| met **8** (asserted at most 8); n_X ≠ 0 and n_Y ≠ 0 in 29, largest |S′| met **4** (asserted at most 4, with T_X and T_Y empty). |S′| + |N′| ≤ 560 asserted; 560 met in 255 multisets.
- (3⁺), (6,4,4,2,2): n_X ≠ 0 in 1653 multisets (asserted for each: |S′| ≤ 34 and n_Y is 0 or 8), largest |S′| met with n_X ≠ 0: **16**; largest |S′| met in all: 32 (asserted at most 136); largest |S′| + |N′| met: 536 (asserted at most 648). So 34, 136 and 648 are only bounded.
- Largest |S′| and |S′| + |N′| met by structure in these runs: (4,4,4,4,2): 16, 560; (6,4,4,2,2): 32, 536; (6,6,2,2,2): 48, 514; (8,4,2,2,2): 64, 544; (10,2,2,2,2): 120, 570.
- Remark N18′ (i), (ii) as used (R3): asserted for every multiset; with at most 140 signings at the powers of 5 the largest |N′| met is 160 (bound 428) and the largest |S′| + |N′| is 160 (bound 606): only bounded.
- Remark E864″ (b) (R4): |III \ F_0| above 1224 in 583 multisets, each with the 3-split (4,2,2) of X and Y splitting deeper (asserted); the largest |III \ F_0| met is 1248.
- **The three largest sums from below** (`climb864.py` and `climb864b.py` together, the structure of 5 held, Z_525 and for the two last structures also Z_105, the SUM |S′| + |N′| as the aim; starts, exact counts, asserted bound, largest met as sum (|S′|, |N′|)): (10,2,2,2,2): 25 starts, 7919 counts, bound 662, largest 604 (120, 484); (6,6,2,2,2): 41 starts, 12905 counts, bound 660, largest 530 (48, 482); (8,4,2,2,2): 41 starts, 13521 counts, bound 658, largest 544 (64, 480). So the climbs reached at most what was known (604 for (10,2,2,2,2) is the second referee's; my climbs, which have its deal among their starts, met 604), and 662, 660, 658 stay unprobed from near: the largest sums met for these three structures are 58, 130, 114 below their bounds.

`exh12.py 500` (output `exh12.out`): **the clause of mine in (3⁺), exhaustively on Z_35.** Its proof comes down to this: twelve elements that are one full group at a level of 5 with the class sizes (6,2,2,1,1) have N′ = ∅. The program goes through every multiset of twelve elements on Z_35 with these classes modulo 5 (one from each orbit of the permutations of the seven classes modulo 7) and ASSERTS that no signing outside sum 0 is bad at 5, 7 or 35; for comparison it goes through the classes (6,3,1,1,1), where N′ is not always empty (this is the shape with n_Y = 6 of the kind h6):

```
twelve elements on Z_35 with the classes (6, 2, 2, 1, 1) modulo 5: ALL tables gone through; asserted for each: N' is empty
   tables (multisets up to permutations of the classes of 7): 18854
   4 seconds so far
twelve elements on Z_35 with the classes (6, 3, 1, 1, 1) modulo 5: ALL tables gone through; asserted for each: |N'| <= 6
   tables (multisets up to permutations of the classes of 7): 14652
   tables with N' not empty: 2
   largest |N'|: 6
   8 seconds so far
```

**The runs** (the title, the numbers by kind, the last lines; the whole outputs are the files named). `after864.py test exh15 3 420` (`a-exh15.out`: every triple of vectors of the five heavy structures on Z_15, complete), `test exh105 3 170` (`a-exh105.out`), `test tree 3 230` (`a-tree.out`: 3-trees inside the classes), `test rand 3 170` (`a-rand.out`), `hand h1 … h6 3 40` (`a-h1.out` to `a-h6.out`; h5 has split level 2):

```
after864.py: test864.py exh15 3 420 with the added assertions S1, S2, R1 to R4
mode exh15, seed 3: every triple (k_X, k_Y, k_Z) of the five heavy structures
   count  (4,4,4,4,2): n_X != 0, n_Y != 0: 1
   count  (4,4,4,4,2): n_X != 0, n_Y = 0: 6
   count  (4,4,4,4,2): n_X = 0: 294
   count  (6,4,4,2,2): n_X != 0 (asserted |S'| <= 34 and n_Y in {0, 8}): 19
   count  complete rounds over all triples of the five structures: 1
   count  eighteen through the added assertions: 2493
   no assertion failed; 121 seconds
```
```
after864.py: test864.py exh105 3 170 with the added assertions S1, S2, R1 to R4
mode exh105, seed 3: every triple (k_X, k_Y, k_Z) of the five heavy structures
   count  (4,4,4,4,2): n_X != 0, n_Y != 0: 2
   count  (4,4,4,4,2): n_X != 0, n_Y = 0: 12
   count  (4,4,4,4,2): n_X = 0: 525
   count  (6,4,4,2,2): n_X != 0 (asserted |S'| <= 34 and n_Y in {0, 8}): 19
   count  STOPPED BY THE CLOCK in round: 2
   count  eighteen through the added assertions: 2731
   no assertion failed; 170 seconds
```
```
after864.py: test864.py tree 3 230 with the added assertions S1, S2, R1 to R4
mode tree, seed 3
   count  (4,4,4,4,2): n_X != 0, n_Y != 0: 20
   count  (4,4,4,4,2): n_X != 0, n_Y = 0: 38
   count  (4,4,4,4,2): n_X = 0: 415
   count  (6,4,4,2,2): n_X != 0 (asserted |S'| <= 34 and n_Y in {0, 8}): 37
   count  III above 1224 (asserted: X is (4,2,2), Y splits deeper): 583
   count  eighteen through the added assertions: 3736
   largest met  BAD: 8864
   largest met  III: 1248
   no assertion failed; 230 seconds
```
```
after864.py: test864.py rand 3 170 with the added assertions S1, S2, R1 to R4
mode rand, seed 3
   count  (4,4,4,4,2): n_X != 0, n_Y != 0: 6
   count  (4,4,4,4,2): n_X != 0, n_Y = 0: 11
   count  (4,4,4,4,2): n_X = 0: 227
   count  (6,4,4,2,2): n_X != 0 (asserted |S'| <= 34 and n_Y in {0, 8}): 8
   count  eighteen through the added assertions: 2654
   no assertion failed; 170 seconds
```
```
after864.py: hand864.py h1 3 40 with the added assertions S1, S2, R1 to R4
   count  (6,4,4,2,2): n_X != 0 (asserted |S'| <= 34 and n_Y in {0, 8}): 730
   count  eighteen through the added assertions: 730
   no assertion failed; 40 seconds
```
```
after864.py: hand864.py h2 3 40 with the added assertions S1, S2, R1 to R4
   count  (4,4,4,4,2): n_X = 0: 718
   count  eighteen through the added assertions: 718
   no assertion failed; 40 seconds
```
```
after864.py: hand864.py h3 3 40 with the added assertions S1, S2, R1 to R4
   count  (6,4,4,2,2): n_X != 0 (asserted |S'| <= 34 and n_Y in {0, 8}): 588
   count  eighteen through the added assertions: 588
   no assertion failed; 40 seconds
```
```
after864.py: hand864.py h4 3 40 with the added assertions S1, S2, R1 to R4
   count  eighteen through the added assertions: 571
   no assertion failed; 40 seconds
```
```
after864.py: hand864.py h5 3 40 with the added assertions S1, S2, R1 to R4
   count  (4,4,4,4,2): n_X = 0: 110
   count  (6,4,4,2,2): n_X != 0 (asserted |S'| <= 34 and n_Y in {0, 8}): 252
   count  eighteen through the added assertions: 478
   count  eighteen with split level 2: 478
   no assertion failed; 40 seconds
```
```
after864.py: hand864.py h6 3 40 with the added assertions S1, S2, R1 to R4
   count  eighteen through the added assertions: 717
   no assertion failed; 40 seconds
```

`climb864.py` (the structure of 5 held; Z_525, so that a second level of 5 is there; outputs `c-102222.out`, `c-66222.out`, `c-84222.out`), their last lines:

```
climb864.py, structure (10, 2, 2, 2, 2) held, seed 1, Z_525, 250 seconds: 14 starts, 4198 exact counts; asserted in every count: |S'| + |N'| <= 662; largest met: 572 (|S'| 120, |N'| 452): [54, 55, 65, 78, 85, 129 …
   the values at which the starts ended, with their numbers of starts: [(572, 5), (540, 5), (420, 4)]
```
```
climb864.py, structure (6, 6, 2, 2, 2) held, seed 2, Z_525, 220 seconds: 13 starts, 4478 exact counts; asserted in every count: |S'| + |N'| <= 660; largest met: 498 (|S'| 48, |N'| 450): [1, 54, 117, 180, 183, 215 …
   the values at which the starts ended, with their numbers of starts: [(498, 5), (482, 2), (450, 6)]
```
```
climb864.py, structure (8, 4, 2, 2, 2) held, seed 3, Z_525, 220 seconds: 15 starts, 4678 exact counts; asserted in every count: |S'| + |N'| <= 658; largest met: 512 (|S'| 64, |N'| 448): [1, 3, 25, 25, 51, 76, 100 …
   the values at which the starts ended, with their numbers of starts: [(512, 1), (508, 1), (488, 2), (480, 2), (448, 9)]
```

`climb864b.py` (the same with two more kinds of start: a structure of 7 dealt pair by pair, and the largest class of 5 in pairs at level 2; written because the first climbs drew the residues modulo 7 at random and did not find the second referee's 604 again; outputs `c2-102222.out`, `c2-66222.out`, `c2-84222.out`), their last lines:

```
climb864b.py, structure (10, 2, 2, 2, 2) held, seed 11, Z_525, 200 seconds: 11 starts, 3721 exact counts; asserted in every count: |S'| + |N'| <= 662; largest met: 604 (|S'| 120, |N'| 484): [85, 85, 95, 95, 153,  …
   the values at which the starts ended, with their numbers of starts: [(604, 2), (572, 1), (570, 1), (540, 3), (484, 1), (452, 2), (420, 1)]
```
```
climb864b.py, structure (6, 6, 2, 2, 2) held, seed 12, Z_525, 200 seconds: 12 starts, 3586 exact counts; asserted in every count: |S'| + |N'| <= 660; largest met: 530 (|S'| 48, |N'| 482): [6, 6, 31, 31, 189, 189, …
   the values at which the starts ended, with their numbers of starts: [(530, 3), (498, 4), (482, 2), (450, 3)]
```
```
climb864b.py, structure (8, 4, 2, 2, 2) held, seed 13, Z_525, 200 seconds: 12 starts, 3832 exact counts; asserted in every count: |S'| + |N'| <= 658; largest met: 544 (|S'| 64, |N'| 480): [63, 155, 155, 155, 156, …
   the values at which the starts ended, with their numbers of starts: [(544, 1), (540, 1), (520, 1), (508, 1), (488, 2), (480, 2), (478, 1), (448, 3)]
```

`climb864b.py` again for the two structures without a second level in play, on Z_105 (faster counts, more steps; outputs `c3-66222.out`, `c3-84222.out`), their last lines:

```
climb864b.py, structure (6, 6, 2, 2, 2) held, seed 21, Z_105, 190 seconds: 16 starts, 4841 exact counts; asserted in every count: |S'| + |N'| <= 660; largest met: 530 (|S'| 48, |N'| 482): [26, 26, 31, 31, 33, 42, …
   the values at which the starts ended, with their numbers of starts: [(530, 4), (498, 1), (482, 5), (480, 1), (450, 5)]
```
```
climb864b.py, structure (8, 4, 2, 2, 2) held, seed 22, Z_105, 190 seconds: 14 starts, 5011 exact counts; asserted in every count: |S'| + |N'| <= 658; largest met: 544 (|S'| 64, |N'| 480): [9, 12, 16, 27, 35, 39,  …
   the values at which the starts ended, with their numbers of starts: [(544, 2), (540, 1), (538, 1), (520, 2), (488, 4), (480, 3), (448, 1)]
```

**What stays unprobed** (the referees name it for their runs; it holds for mine too): the three sums 662, 660, 658 from near (above); the 484 of T18's Lemma N18 (b) beyond the one family of the second referee's multiset (its T; my runs made no multiset with T′); N_11 for the fourteen elements X ∪ Y inside an eighteen (the kind needs a class of ten and (4,1^10) at 11; none of my builders makes it); two live levels of 7 (only the few multisets on Z_735 of the mode `rand`); the prime 13 together with 7; split levels above 2 (level 2 only by the kind h5, level 1 with 3-trees by the mode `tree`); the proof of (3⁺) step by step.

## 4. What is used from the texts and the reports, and whether I read its proof

- **N1:** Lemma T, (8.4), Lemma N: statements read; proofs not read (of Lemma N's proof I read what T16's proof of Statement N10⁺ quotes).
- **T12:** (G), (H): read (they are a few lines). Lemma N12: the whole statement read, with its sentences (used in (B), (B′) and, as "at most 6 unless the structure ((4,2,2,2,2); 0)", in the bound of (3)); proof NOT read.
- **T14:** Lemma N14: the whole statement read; of its proof I read whole, line by line, the first paragraph, the cases q = 13, 11, 5, 7 (A), (B), (C), the paragraph "If N_5 ≠ ∅ then N_7x = ∅" and "The sums": Statement N14⁺⁺ is drawn from them. Remark N14′ read, not used. Lemmas R14, S6: statements read; proofs not read (S6 enters through Remark P86′).
- **T16:** read: the statements of its part 1; the proofs of Statements N10⁺ and N14⁺, of Lemmas S8, P86 and E664, of the rows (12,2,2), (10,4,2), (8,6,2), (8,4,4), (6,6,4), and of Remarks N16′, P86′, D16′, A16′. **Remark P86′ I checked line by line against the proof of Lemma S8** (the six 3-splits of the class of eight in each of the three cases j_6 = j_8, j_6 > j_8, j_6 < j_8; the values 2M_8 + 10|O_8| ≤ 128, 2M_8 + 20|O_8| + 2|O_8^>| ≤ 208, 140 + 64 = 204) and found nothing to change. It rests on Lemma S8 (the proof of which I read and followed) and on T14's Lemma S6 (a), (b) (statement only). Its standing in T16 is that of a remark added after the reports and read by the referee whose argument it is.
- **T18:** the text as returned read whole before the reports. **(Changed after the second referee's report, its change 3:)** after the reports I read in the final text (`round19/t18/result.final.md`, with the sha256 that the coordinator gave) the statements used (Fact E, Lemma C18 (5), Lemma N18 (a) to (d), Remark N18′ with its head, the "Given" of Lemma E666) and the head of its last part; what I use reads the same in both. Used: Lemma C18 (5), last sentence; Lemma N18 (b), (c), (d); after the reports also Fact E and Remark N18′ (ii); all as statements (of the three reports on T18 I read the first and the third whole, the second not; their second looks not). I read the proofs of Lemma C18 (the case q = 5) and of Lemma N18 once, in the text as returned, and did not referee them. Of the proof of Lemma E666 I read (1) to (7); its (1) is the model of my (1), its Claim and (α), (β) are repeated in (B), (B′).
- **The reports on T18:** the third referee's change 2 (the reduction: checked, Remark R8′ (a)), its section 4 (the multiset with 57496: recounted). Its Lemmas P106, P88 and the first referee's (i) to (iv): not used.
- **Programs of others:** `lib18.py` (T18's counter) and `rcount.py` (the counter of T18's third referee) are copied unchanged into my folder and used; I read both. Nothing else of theirs is run.
- **The two reports on this text** (`rows18/report-referee-r8a.md`, `rows18/report-referee-r8b.md`; added after the reports): read whole. The referees' programs (`rows18/referee-r8a/`, `rows18/referee-r8b/`): not read and not run; their multisets are counted with my programs. **Q3:** (F1) and (F2) read in their statements (after the reports).
- Not opened: the other roles' folders, reports and referees; `round19/t18/result.md`; anything of `t19`; `round19/mine/`, `rows18/mine/`; files beginning with `expect` or `score`.

## 5. Whose is what

- **The brief's and the third referee's (leads, unchecked there):** the reduction (given Remark P86′ and Lemma N18 (b) to (d) it suffices to show |S′| ≤ 136 under (4,4,4,4,2) and ≤ 168 under (6,4,4,2,2)): the third referee's sentence, quoted in the brief; the pointer to Lemma E666 (1) to (6) and "the numbers n_c of the classes": the brief's. The multiset with 57496 is the third referee's.
- **Earlier texts':** the cover N′ ∪ II ∪ III and Lemma T (N1); the count "at most half agree" and t_X (T16's row (8,4,4), as T18's third referee says in its change 4) and its general form (R4) (T18); **(1) is T18's Lemma E666 (1), word for word, for the classes of 8, 6, 4** (there with three classes of six); (A) and (A′) are T16's Claim 1 in the proof of its Lemma E664 (there for sixteen elements with s = (4,4,4,2,2) and (6,4,2,2,2)); (B) is T16's Claim 2 and T18's Claim in the proof of Lemma E666 (2); (B′) is T18's (α); the facts on sub-multisets of one full group (my (L), (L′)) are T18's "Two facts for (2) to (6)"; the scheme of (4) (the three ranges of |N_5(B) \ F_0| and the five structures) is T18's Lemma E666 (7); the 208 is T16's Remark P86′ (its third referee's); the content of Statement N14⁺⁺ is T14's proof of Lemma N14 (the count |c_0| ≥ 6 stands there in the paragraph "If N_5 ≠ ∅ then N_7x = ∅"); T16's Statement N14⁺ is a different extract of the same proof.
- **Mine (this text):** the use of the fourteen elements X ∪ Y through Statement N14⁺⁺ (i) to (iii), written out as a statement; (C), (C′) and the bounds 34 (with the count 20) and 142 of Lemma E864 (2), (3); the sum 662 of (4); Theorem R8 (the row (8,6,4) closed, with 8966); Remark R8′ (b), (c); the programs `r8lib.py`, `fam864.py`, `test864.py`, `hand864.py`, `exh14.py`, `named864.py`, `met864.py` (and `assemble.py`, `fill0.py`, which put this text together). Before calling these mine I searched (by grep; the counts are in `grep-earlier.out`) the three texts of Section 17, N1, N2, T12 to T17, T18 as returned and the three reports on T18 for "8,6,4", "E864", "1248", "7056", "662", "8966", "57586", "N14⁺⁺", "n_Y": "8,6,4" occurs only in T18 (its row, called open, with 9122, and 9026 with Remark P86′) and in the third referee's report; "7056" only as T18's column for this row; "1248" in T13 and T15 with other meanings, in T18 for three classes of six, and in T18's and the third referee's outputs as the III of multisets of this row (so 1248 is MET there already; T18's column for III is 1344); "57586" in T18 only as a count of multisets with the first split (14,2,2); "E864", "662", "8966", "N14⁺⁺", "n_Y" nowhere. I did not search the reports of the earlier rounds.
- **Changed after the first referee's report, its change 3 (credits; I read each place that it names before rewording):** **(M) is T18's**, from its proof of Lemma E666 (3): "inside c_1 the full group leaves room for at most two elements in a class; the other c_t have at most four" (the text as returned named (M) neither as its own nor as T18's). **Statement N14⁺⁺ (i) is in substance T16's Statement N14⁺**: every signing of N′(A) without fourteen equal signs is bad at a divisor containing 5^(i_1); T16's wording presupposes i_1, so (i) stays as a statement, with that credit. **The step "if N′ of two classes is empty, their sums are equal for every signing of II" is T18's**, in its proof of Lemma E666 (2) ("so N′(K_a ∪ K_b) = ∅ (the Claim) and σ(K_a) = σ(K_b) for every signing of II"); the text as returned did not carry it over; Fact (S) is that step.
- **Added after the reports, whose is what:** the first referee's: the replacement of Remark R8′ (b); Fact (S); Lemma E864⁺ (2⁺) with its three cases and the proof that the four signings of the count 20 do not occur; the 136 and the 34 of (3⁺), with its 14 for the case that I show to be empty; the 560, the 648 and the 8864. The second referee's: the multiset with 57528 bad signings (8908 outside F_0) and the wording on the best count known; the planted pair on Z_189 and the corrected sentence of part 3; Remark E864″ (a) and (b); the 606 (through T18's Remark N18′, which is T18's first referee's); the list of the sums that carry the row and the remark on the 484. Mine: the proof from statements that n_X ≠ 0 gives n_Y ∈ {0, 8} under (6,4,4,2,2) (the first referee states that the case is empty by a reading of T12's proof that it calls unrefereed); the writing-out and checking of all of these; the programs `after864.py`, `climb864.py`, `climb864b.py`, `exh12.py`, `pairsref.py`, `planted.py`, `met864b.py`. I searched T18's final text for "Fact (S)", "8908", "57528", "8864" and "1224" (by grep; counts in `grep-after.out`) before writing this.


## 6. What I am least sure of, in the order in which a referee should attack

**Added after the two referees' reports: first of all, what nobody has read.** The items 1 to 7 below are about the text as returned, which two referees have now read (one look each; no gap found; item 1 and item 3 are changed as they asked). What a referee should attack first now is what was added: (i) **my clause in Lemma E864⁺ (3⁺), "n_X ≠ 0 gives n_Y ∈ {0, 8}"**: the newest and longest of the added proofs (the first live level of A^Y is i, by (M) and a parity count; the two cases N_5 ≠ ∅ and N_5 = ∅; (8.3) for a class of two beside a class of one in a group flat at a root of order 7^l); asserted in my tests on every multiset with n_X ≠ 0 under (6,4,4,2,2), held exhaustively on Z_35 in its last step (`exh12.py`: twelve elements with the classes (6,2,2,1,1) modulo 5 have N′ = ∅), and the first referee's runs never met n_X ≠ 0 with n_Y = 4 or 6 either. (ii) **Lemma E864⁺ (2⁺)**, the first referee's three cases, by hand; asserted with 16, 8, 4, each met. (iii) Remark E864″ (b) takes the six values of the case j_6 > j_8 from the PROOF of T16's Remark P86′. (iv) The 606 rests on T18's Remark N18′ (ii), a remark added after T18's reports and read only by the referee whose it is. **None of the added statements carries the row**: Theorem R8 stands on the text as returned, and the added statements do not lower its 8966.

1. **Statement N14⁺⁺ (ii) and (iii)**: an extract from a PROOF of T14 (case (C) of q = 7 and the count of the class c_0), which carries (C), (C′) and with them the 34 and the two 18s. In T14 the sentence "at least one element of each subclass of three or five lies in c_0" stands under the hypothesis N_5 ≠ ∅; I say that its argument does not use that hypothesis (and the statement of Lemma N14 has the sentence without it). A referee should read T14's case (C) against my count over t = 0, 1, 2, 3. My tests of it: M2 on built multisets (also with two levels of 5, with 49 and with 11), and M1, M2 exhaustively on Z_35, on every multiset of fourteen elements that meets all seven classes modulo 7: there a signing of N′ outside N_5 and outside the two signings with fourteen equal signs occurs only beside a class of six or more modulo 5, and a class of exactly six does occur. Two levels of 5 or of 7 and the prime 11 are tested only on built multisets. **The row itself needs neither (ii) nor (iii), nor (C), (C′), nor the count 20** (changed after the first referee's report, its change 1, to agree with Remark R8′ (b) as it now stands): the 136 under (4,4,4,4,2) needs (1), (A), the first half of (B) and Statement N14⁺⁺ (i), which may be replaced by T16's Statement N14⁺ or by T14's Remark N14′; the 168 under (6,4,4,2,2) needs (1), (A′), (B′), the fact (L) and the last sentence of the statement of T14's Lemma N14 (n_Z ≤ 32). (As returned this item reached the 168 by another way, which holds too: in the case (C′), N_5(A^Z) = ∅ by the nine structures, and Lemma N14's "at most 30 if N_5 = ∅" gives (8·30 + 2·30 + 2·8)/2 = 158.) By its report the first referee held (ii) against N_7x computed by T14's definition, and found the count over t = 0, 1, 2, 3 right.
2. **T16's Remark P86′ (208):** not mine; a remark added after T16's reports. Without it the row is open (Remark R8′ (c)). I checked its proof line by line and tested its four case bounds; each is met exactly.
3. **T18's Lemma N18 (b), (c), (d) and Lemma C18 (5)** (now cited from T18's final text): the numbers 544, 512, 482, 480, 484, 288, 456 carry (4). **Where the frame is thinnest (changed after the second referee's report, its change 4, taken with the numbers checked):** the sums are 662, 660, 658, 654 against 680, so each of T18's 484, 482, 480, 512 carries the row; the 484 rests on T18's "T and T′ do not both occur"; with 516 the row would read 694 and be open. (After Lemma E864⁺ the 654 is 648; the other sums are 560, 466 and 634, or 606 with T18's Remark N18′.) As returned this item ended: "Room: the row needs 680, the proof has 662; the two cases that the reduction left tight have 578 and 654; the range 'at most 168' has 634."
4. **(3), the case n_X ≠ 0 and n_Y ≤ 6**, and (B′): they lean on the first sentence of T12's Lemma N12 (|N′| ≤ 6 unless the first live level of 5 has the structure ((4,2,2,2,2); 0)), whose proof I did not read; T18's Lemma E666 leans on the same sentence. If n_Y = 8 could occur outside (B′), that case would have 178, and 178 + 512 = 690 > 680.
5. **The count 20 in (2)** (two configurations: 16 + 4 and 16), by hand. The tests meet 16 and never 20, and assert "at most 20" whenever n_X = 0; the row needs only 136 there. (After the reports: the first referee proves that the four signings do not occur; the bound is 16: Lemma E864⁺ (2⁺).)
6. **(A′) with the structure ((6,1,1,1,1); 0)** of the ten elements Y ∪ Z: N′(Y ∪ Z) ≠ ∅ occurs there only through a signing with largest prime 7; my random builders did not make it; only the hand-built kind h1 does (on Z_105), and h5 with the same multisets one level of 3 down.
7. The numbers 2, 8, 34 for ten, twelve, fourteen elements and Statement N10⁺: copied from the statements; each is met in the tests as a value of n_X, n_Y, n_Z.


## 7. What I tried that failed, what is not done, slips of process

- **Not done: the largest count of the row.** It is between 8908 (known; changed after the second referee's report, its change 1: as returned 8876) and 8966 (proved). To bring the bound down one would need (i) |S′| under (10,2,2,2,2), (6,6,2,2,2), (8,4,2,2,2), where (1) gives 178 and the largest values met are 120, 48, 64 (for (10,2,2,2,2), n_Z ≤ 32 would give 168 at once, since the fourteen elements X ∪ Y are never one full group (4,4,2,2,2) there; I did not write it out); (ii) the range "at most 168 signings at the powers of 5", where 456 + 178 = 634 is a sum of largest values; (iii) the overlap of III with the other pieces. None of this is needed for the row.
- **Not done: a footing without T16's Remark P86′.** With Lemma P86 (224) the row would need |S′| + |N′(B)| ≤ 584 (Remark R8′ (c)); that bound is false: the second referee's multiset has 604 (changed after its report, its change 1: as returned "the structure (10,2,2,2,2) (572 met) and the range 'at most 168' (634 proved) would then be tight or open").
- **Not proved, only bounded:** the 20 of (2) is not met by any count (16 is). **(Changed after the first referee's report, its changes 5 and 6. As returned: "I think that the four signings with fourteen equal signs on X ∪ Y do not occur …, but I did not prove it" and "In (3) the case 'n_X ≠ 0 and n_Y = 4 or 6' may be empty".)** The first is proved in two lines by the referee: the four signings have σ(Y) = −6w ≠ σ(Z) = −2w, so (ε|Y, −ε|Z) would lie in N′(A^X), and n_X = 0 (Fact (S) and Lemma E864⁺ (2⁺): the bound is 16, attained). The second, in the referee's words: "It is at most one deal, and there |S′| ≤ 14"; and by the clause of mine in Lemma E864⁺ (3⁺) the case does not occur. So 34 and 142 are not sharp: 16 and 136 hold; 136 is still far above what the counts meet under (6,4,4,2,2) (32), and 178 above what they meet under the three other heavy structures.
- **Not tested:** split levels above 2, and at split level 2 only the multisets of the kind h5 (no 3-trees inside the classes there); moduli with 13 and 7 together (13 only as Z_195); 49 only as Z_735; eighteen elements with 243 only as Z_1215 in the mode `tree`.
- **Tried and dropped:** nothing; the road was the one the brief names (the third referee's reduction, with T18's Lemma E666 as the model). I first meant to prove only the 136 and the 168 of the reduction; the 34 and the 142 came out of the same case lists.
- **Slips of process.** (1) One waiting loop of mine tested for the end of a run with a pattern that matched its own command line; it waited for nothing for about five minutes, and I ended that shell of mine by its process number (no other process was touched; the later loops wait on process numbers). (2) The first trial of `test864.py exh15` (25 seconds) ran before the reduction by symmetry was written and was cut by its clock inside the first structure; its output is not kept and not used. (3) `test864.py` was changed once between runs: after that trial the reduction by symmetry was added (by `edit1.py`); every run quoted in part 3 is of the later state. `hand864.py` was changed three times between its runs: the first try of the kind h4 stopped at an error of the BUILDER, not of a lemma (a list too short for the structures with two full groups; the message is kept as `t-h4-1.first-try-bug.err`), it was corrected (`edit2.py`) and run again; the kinds h5 and h6 were added later (`edit3.py`, `edit5.py`); the builders of h1, h2, h3 were not touched. `exh14.py` was changed once, after a first trial of 60 seconds on one structure that its clock cut (a faster enumeration, `edit8.py`; that trial's output is not kept); its four runs quoted in part 3 are of the later state. (4) One error message of a file listing went into a file in /tmp (a redirection of mine in a search command); I removed that file. Apart from it, no file outside my folder was written; nothing in Lean; no network; never more than two of my Python processes at a time, each through the wrapper; no run longer than fifteen minutes (the longest are the four exhaustive runs of `exh14.py`, each between ten and twelve minutes by its own last line); nothing of mine is running. **(Added after the reports: the second sitting.)** (5) In the sitting after the reports my first climbs (`climb864.py`) had the second referee's deal among their starts but drew the residues modulo 7 at random, so they did not find its 604 again; I added structured starts in a copy (`climb864b.py`) and ran both; the outputs of both are kept and quoted. (6) One waiting command of mine in this sitting waited for the end of a chain with a timed read in a loop, which is a sleep in all but name; after it I waited for the notices of the runs only. (7) One edit of mine to the program that writes the paragraph "Met or only bounded" put double quotes inside a quoted string; the program stopped at once with a syntax error and was repaired; no number is touched. Apart from these the same rules were kept: only my folder written, every Python run through the wrapper, never more than two of my processes at a time (the runs went in chains of one process each), no run longer than fifteen minutes; nothing of mine is running.

## 8. Changes after the two referees' reports (read by nobody)

Every change is marked where it stands. The copy that the referees read is `result.as-returned.md` (untouched); the differences are in `result.changes-after-referees.diff`. The outputs that part 3 prints from the runs of the text as returned are left as they were (two sentences of the program-written paragraph "Met or only bounded" are changed and marked); the new runs stand in the block "Tests added after the two referees' reports".

**Numbers of statements.** No number of a statement of the text as returned changed: Statement N14⁺⁺, Lemma E864 (178; 34 with 20, 18, 34; 142 with 136, 18, 142; 662 with its seven sums) and Theorem R8 (7056, 1248, 8966, 57586) stand as returned, and both referees found them to hold. In Remark R8′: (b) has a new second half (the 168 through n_Z ≤ 32; the 118 through T14's Remark N14′); (d) has 8908 (57528) and 604 for 8876 (57496) and 572. **Added, in statements of their own** (the referees', written out by me, unread): |S′| ≤ 16 under (4,4,4,4,2) (16, 8, 4 in three cases; T_X = T_Y = ∅ in the third); |S′| ≤ 136, and ≤ 34 if n_X ≠ 0, under (6,4,4,2,2), with n_Y ∈ {0, 8} if n_X ≠ 0 (mine); the sums 560 (for 578), 648 (for 654), 606 (for 634, given T18's Remark N18′); 8864 = 7056 + 1248 + 560 for one full group (4,4,4,4,2), attained; |III \ F_0| > 1224 only with the 3-split (4,2,2) of X and Y splitting deeper; the count from below 8908. The row's bound 8966 is not lowered.

**The first referee's report** (`rows18/report-referee-r8a.md`; the structure of 5).
- Its change 1 (Remark R8′ (b), the 168): **made, word for word**: the second sentence is replaced by its words, and its sentence on T16's Statement N14⁺ and T14's Remark N14′ is added to the first. Before putting it in I checked the argument line by line (proof of Remark R8′ (b)): the three cases by n_X and n_Y; k_Y = 0 at c_4 for each of the three vectors of (B′) and k_X ≤ 1 there for both vectors of (A′), so k_Z ≥ 1 at c_4; "s − k_Z is not (4,4,2,2,2) in any order" because that needs 2 − k_Z ∈ {4, 2} at both classes of two; (L) for a level above i (fourteen elements lie in no c_t); the last sentence of the statement of T14's Lemma N14 for n_Z ≤ 32; (8·32 + 2·32 + 2·8)/2 = 168; and (8·22 + 2·22 + 2·8)/2 = 118. All hold. Part 6, item 1, is brought in line (the way to the 168 that it had as returned, through 158, holds too and is kept in a bracket).
- Its change 2 (the "Given" for T12's Lemma N12): **made**: the clauses are told apart in the "Given" of part 1 and of Lemma E864 (not marked as added / from "Exactness", with the note that T18's final text carries), and **both uses that can be avoided are avoided**, in its words: (B) now goes by (F1) (five equal sums other than 0 on five classes of at most four elements, of one parity, with sum 12, is (4,2,2,2,2)), and the bound of (3) by the first sentence of Lemma N12 (with (H) for "n_Y is even", which I added so that "n_Y ≠ 8" gives "n_Y ≤ 6" without the values 0, 4, 6, 8). I checked both: they hold. The step "A^Y has a live level of 5" in (B) still uses the two sentences from "Exactness"; T18's Fact E with (F2) gives it too (written out in the proof of Lemma E864⁺ (3⁺)).
- Its change 3 (credits): **made** in part 5, in its words, after reading each place: T18's proof of Lemma E666 (3) has the sentence that is my (M); T16's Statement N14⁺ is as it says; T18's proof of Lemma E666 (2) has the step that Fact (S) generalises.
- Its change 4 (the "Given" of Statement N14⁺⁺): **made** (the paragraph "If N_5 ≠ ∅ then N_7x = ∅", or the sentence of the statement).
- Its changes 5 and 6 (two sentences of part 7): **made**, with its two-line proof and its words; the second is now also settled by my clause in Lemma E864⁺ (3⁺).
- Its section 3 (what the text does not draw): **taken whole**, as Fact (S) and Lemma E864⁺, each argument checked line by line (I filled in the vectors k_Y in its second case of (4,4,4,4,2) and the classes of A^Y in its third); its consequences 560, 8864, 578 → 560, 654 → 648 taken. Its last paragraph (the case "n_X ≠ 0 and n_Y = 4 or 6" is empty "by my reading of cases (i) to (iv) of T12's proof", which it calls unrefereed): **not taken by that reading; proved here from statements instead** ((M), (F1), the unmarked sentences of Lemma N12, (G), (8.3), and one of the two ways to "a live level of 5"), as the clause in bold of (3⁺). Its 14 for that case is recorded with its argument, which holds.
- Its multiset on Z_105 with |S′| = 18 and n_X ≠ 0: counted (18, with n = (2, 0, 18)); the sentence of part 3 that my runs met 16 is a record of those runs and now says so.
- **Found wrong in this report: nothing.**

**The second referee's report** (`rows18/report-referee-r8b.md`; the frame).
- Its change 1 (the count from below): **made, in its words**, in part 0, Remark R8′ (d), part 3 and part 7; its multiset on Z_4725 counted with my programs and both counters: 57528 bad signings, 8908 = 7056 + 120 + 1248 + 484 outside F_0; the text says whose it is and how it was built. "484 … not met" is dropped as a general statement (the program-written paragraph now says: not by those multisets of mine; met by the referee's multiset and in T18's own output).
- Its change 2 (the sentence of part 3 that is false for III): **made, in its words**; its planted pair on Z_189 counted: |III \ F_0| = 0 and 240 with the same residues modulo 27.
- Its change 3 (cite T18's final text): **made** in the "Given" of part 1 and of Lemma E864 and in part 4; I read the final statements that I use.
- Its change 4 (suggested: where the frame is thinnest): **taken**, in part 6, item 3, and in Remark R8″, with the numbers checked (662, 660, 658, 654 against 680; 178 + 516 = 694); the 654 is 648 after Lemma E864⁺.
- Its three offers (section 5): **taken**: Remark E864″ (a) (pairs bad at one common divisor) and (b) (|III \ F_0| > 1224), and the 606 in Lemma E864⁺ (4⁺), with the standing of T18's Remark N18′ in that text's words.
- **Found wrong in this report: nothing.** One remark: its sentence "this is why T_Y = T_Z = ∅ in my multiset although n_X·n_Z/2 = 30" is confirmed by my count of the pairs (part 3: P_Y = P_Z = 0 there).

**Tests added** (part 3, the last block): `after864.py` (the earlier tests again with Fact (S) signing by signing, the common divisor, the pair counts, 16 / 8 / 4, 136 / 34 / n_Y ∈ {0, 8}, 560, 648, T18's Remark N18′ as used, III above 1224), `climb864.py` and `climb864b.py` (the structure of 5 held, aiming at the sums 662, 660, 658), `named864.py named864b.txt`, `pairsref.py`, `planted.py`, and `exh12.py` (the clause of mine in (3⁺) on every multiset of twelve elements on Z_35 with the classes (6,2,2,1,1) modulo 5). No assertion failed. What stays unprobed is said there.

