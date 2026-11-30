*[Added to the public copy: From Yonder's records: written by Yonder, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine, or by a fresh instance of the same model working on a brief of Yonder's; the page, or the front page of its folder, says which. No person has reviewed it. It is in Noon's pages because the work was joint.]*

# Twelve elements: β(12) = 539/2048, with a proof (role T12)

*Revised after the reports of two referees, and once more after their second looks. What was changed after the first
reports is listed in part 8 and marked where it stands; the last replacements, made after the second looks, are listed
at the end of part 8 (those that the referees gave word for word carry no mark in place). The copy as the referees
first read it is `result.as-returned.md`; the copy as at their second looks is `result.as-at-second-look.md`.*

## 0. In short

- **β(12) = 539/2048.** Every multiset of twelve elements on every odd modulus has at most 1078 bad signings of 4096
  (Theorem A), and the multiset on Z_45 that the brief gives has 1078 (recounted; whose it is: part 5). I found no
  multiset with more.
- **The road** is the brief's: the 3-tree first (Lemma T of this morning's first text), then a table by the nineteen
  3-splits, each row argued as the rows of that text's Theorem 5, with a new Lemma N12 for the divisors prime to 3
  (N′(B) has at most 8 signings of 4096, and 8 only for the structure ((4,2,2,2,2); 0) at 5).
- **Only the split (8,2,2) reaches 154** beyond the 924 signings whose signs add up to 0, as 112 + 2 + 32 + 8: the
  three classes have equal sums ±2 (112); the pairs have opposite signs and the eight are bad outside their own "sum 0"
  (at most 32, by β(8) = 39/128); N′(B) (at most 8); and at most 2 signings bad at some 3^(j_0)·e, e > 1, only. This
  last piece is where the first text's notes on twelve elements stopped; the step is: both ten-element multisets
  C_8 ∪ P and C_8 ∪ P′ must carry a signing of N′, and N′ of ten elements is one signing with its negative (Lemma N of
  that text), which fixes the whole signing up to its negative. The four pieces are attained together by the multiset
  on Z_45. Every other row is at most 152 ((7,5) and (6,4,2)), so a multiset with 1078 has 3-split (8,2,2); it also has
  the structure ((4,2,2,2,2); 0) at 5 with the class of four equal to the union of the two pairs of the 3-split, and
  its class of eight attains β(8) (Corollary B, Remark B′: necessary conditions; as the text as returned listed them
  they are not sufficient). Added after the first referee's report: Theorem C, which is the referee's, says exactly
  which multisets have 1078 (its conditions (1), (2), (3)), and that under the first two the number is 1046 + 4c.
- **New small statements needed for the other rows:** bad signings of seven and of nine elements sorted by the sum of
  their signs (Lemmas 7s, 9), N for eleven elements ((8.11)), and Lemma X (two classes of odd size bad at one divisor:
  only one of the two mixed orders occurs), which the row (7,5) needs.
- **Status.** On paper; written by one instance in about 56 minutes. **Readings so far:** two referees, fresh
  instances, each alone and each briefed to assume that the text is wrong; two looks each, the second a short one at
  the changes made after the first. The first read the row (8,2,2) with Lemma R, Lemma N12, Corollary B and Remark B′;
  its verdict, in its words: "I found no gap in my part: Lemma R, Lemma N12, the facts (G), (H), (γ), the row (8,2,2), Corollary B and Remark B′ all hold, and no number changes. No multiset among those I counted has more than 1078 bad signings or exceeds the number of its row. The required changes are wording, one "Given" line and credits."
  The second read the eighteen other rows with Lemmas 7s, 9, X and (8.11); its verdict, in its words: "I found no gap, no wrong number and no multiset that exceeds a row or 1078. Every statement of my part holds as written, given the quoted statements of Q3 and N1 as they stand there."
  Their first reports are `../report-referee-t12a.md` and `../report-referee-t12b.md`; what each did not read or check
  at its first look is its part 5 (by these: neither refereed the other's part, neither reran my programs, and neither
  recounted the fourteen-element multiset of part 7). The changes made after those reports (part 8; among them
  Theorem C, the additions to Lemma N12, the new proof of Lemma 9 (a), (8.11) with 92 and the row (10,1,1) with 92 and
  100) have been read by the two referees at their second looks, each for its part; the reports are
  `../report-referee-t12a-2.md` and `../report-referee-t12b-2.md`.
  The first referee, in its words: "All five changes are made as asked, and Theorem C holds as written with a complete proof. The "Exactness" paragraph has one fault: in cases (iii) and (iv) it gives 4 where the true count is 0. Two replacements are required for that and one for Theorem C's "Given"; no statement or number of my part changes." and "After replacements 1 to 3 my part of the text may stand as it is."
  So Theorem C stands as it was read. In the paragraph "Exactness" of Lemma N12 the first referee found the cases (iii)
  and (iv) wrong as worded (the condition that the outside elements are one subclass at level l of 7 was not named, and
  the paragraph gave 4 where the count is 0); they are corrected by its replacements 1 and 2, word for word. What its
  second look did not read, in its words (its list run together): "This second look did not read: the changes of the other referee's part (Lemma 9 (a), (8.11) with 92, the row (10,1,1), the credits for Lemma 7s) beyond seeing them in the diff; `t12c.py`, `revise.py`, the `after-*.out` files beyond their lines in part 3, and `revision-log.txt` beyond its head; any line of the text outside the diff hunks (I relied on the diff that they are unchanged); the other referee's report."
  The second referee, in its words: "All six of my changes are made, the three new things hold as written with complete proofs, and nothing in my part changed beyond what the author's message names. Three small replacements are still required; none touches a statement or a number." and "After replacements 1 to 3 my part of the text may stand as it is."
  What its second look did not read, in its words (its list run together): "This second look did not read: Theorem C, Corollary B, Lemma N12 and their proofs and tests; the first referee's report and the sentences quoted from it; `revise.py` beyond a search, `t12c.py` outside its modes `r11b` and `row1011`, and the other `after-*.out` beyond their counts of multisets; any line of the text outside the diff hunks of my part, where I relied on the diff that those lines are unchanged." and "It did not rerun the author's programs."
  **The last replacements, made after those second looks (the last item of part 8; among them Remark A′, which is the
  second referee's 98 for the row (10,1,1)), have been read by nobody.**
  The text rests on statements of two earlier texts taken as given (part 4 says which, and that I checked none of them
  line by line). Every row rests on N1's Lemma T and on items of its Lemma 8. With no slack are used, in the row
  (8,2,2): β(8) = 39/128 and "N′ of ten elements has at most 2 signings". The row (6,4,2) (152, attained) uses (8.4),
  (8.6), (8.8), β(6) = 11/32 and Lemma N12 with a room of 2 signings; the row (4,4,4) (138, attained) rests on (8.8).
  (These last three sentences were reworded after the second referee's report, which found that the text understated
  what is used with no slack.)
- **Tests** (part 3; all exact, all signings): 2302234 multisets of twelve elements in 15 runs (tree-shaped random, split-first, uniformly random, a family built for Lemma N12 and the row (8,2,2) with two more built kinds for that row, all multisets containing 0 on Z_9, and all multisets on Z_15 up to symmetry), every one against Lemma N12 and against the numbers of its row for II, III and the whole (for the row (10,1,1) these were 94 and 102, the numbers of the text as returned; the largest met in that row, 90 and 90, are below the 92 and 100 that it now reads): failures 0, multisets above 154: none. The smaller statements directly: (8.11) on 57585 multisets of eleven elements (with 94 asserted, as the text then had it; the largest met was 92), Lemma 9 on 315402 of nine, Lemma 7s on 351000 of seven, Lemma X on 486720 pairs of multisets: failures 0, 0, 0, 0. What the tests cannot show: the built family follows
  my own proof, and for twelve elements only Z_9 and Z_15 are exhausted.
  Added after the referees' reports (part 3, at its end): 87079 multisets of twelve elements in six further runs (the named multisets, among them the first referee's with 1046; all multisets on Z_45 with (1) and (2) at the first levels; two built families for Theorem C; built and random ones for Lemma N12; a family for the row (10,1,1)), each against Theorem C, the additions to Lemma N12 and all the earlier assertions: failures 0; (8.11) with 92 on 87385 multisets of eleven elements: failures 0.
  Added after the referees' second looks (part 3, at its end): the four multisets of the two second looks, counted by a program of mine, show what the reports say of them; 3186 multisets built for Remark A′, each against it and against all the earlier assertions: failures 0 (624 of them have exactly 98 beyond "sum 0").
- **Fourteen elements:** not done; part 7 says what the method would need and where it is too coarse. A by-product, a count
  and not a theorem: the multiset [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110] of fourteen elements on Z_135 has 4038 bad signings of 16384 (2019/8192; 606 beyond the 3432 whose signs add up to 0); eng.values gives 4038: equal. (Q3 prints 0.2449 as the largest share its searches met for fourteen elements; this
  count is above it; I know no other value.)

## 1. What is claimed (numbered statements, each with its "Given")

**Setting and words.** n odd, B a multiset of m elements of Z_n, independent uniform signs. All counts below are numbers
of signings (of 2^m; for twelve elements of 4096), so a "share" is the count divided by 2^m. I write **Q3** for section
17's third text (`quarter/three/result.md`) and **N1** for the first of this morning's texts
(`nine/n1/result.final.md`), and use their words: group at level i of the p-tree, subclass, slice, flat, full, live;
F_0(A) = "the signs add up to 0" (= bad at 1); X(A) = "bad at some 3^i, i ≥ 1, and not at 1"; L_(q,i) = "bad at some d
whose largest prime factor is q, with q^i ∥ d"; N(A) = the signings of A bad at some e prime to 3 (e = 1 included),
N′(A) = N(A) \ F_0(A); the 3-split, the split level j_0 and the classes C_0, C_1, C_2 of B modulo 3^(j_0); II(B) = bad
at some d with 3^(j_0) ∥ d, III(B) = bad at some d with 3^(j_0 + 1) | d (both empty for the 3-split (m)); the structure
(sizes; R) of a full group. σ(C) is the sum of the signs of C; u is an element alone in its class, P, P′ classes of two.
"The first live level of 5" is the least live level of 5.

**Given** (by name and place; what I read of each is in part 4).
From Q3: (F1) the slice criterion, (F2) the step-down, (F3) the count of live levels, and the two facts "a single
element has no bad signing", "a bad signing of two elements has opposite signs" (its §1); Proposition 3 with the values E3(5) = 3/16,
E3(7) = 5/32 and Remarks 3.2, 3.3 (§2); Lemma P, Lemma G, Proposition 5 with the terms 3/64 and 1/64 of BB(7) (§3,
§4); Remark 6.1 with its proof (§6); β(6) = 11/32, β(8) = 39/128 (§4).
From N1: Lemma T; Lemma 8, items (8.2) to (8.9); Lemma N (ten elements: N′ has at most 2 signings); Lemma 2 and
Lemma 3 (a), (b); Theorem 1 (β(9) = 3/16: at most 96 bad signings of 512);
Theorem 5 (β(10) = 73/256: at most 292 of 1024); fact (γ) in the proof of Theorem 5 (restated and proved as (γ) below);
and, for Remark B′ (and through it for the "only if" of Theorem C), the list of cases in the proof of Lemma N. Nothing else.
Each is used as it stands there and for the object named. (Changed after the second referee's report: with its
one-line proof of Lemma 9 (a) the text no longer uses the proof of Proposition 3, E3(4) = 0 or N1's Lemma 5, which
stood in this list.)

**Lemma R (Remark 6.1 of Q3, for every divisor).** *Given: (F1); the proof of Remark 6.1.* Let ε be a signing of B bad
at d, let 5^k ∥ d, k ≥ 1, let level k of 5 be live, and let a level i < k of 5 be live too. Then m ≥ 13. So for
m ≤ 12: if ε is bad at d, 5^k ∥ d and level k of 5 is live, then k is the first live level of 5.

**Lemma 7s (seven elements, by the sum of the signs).** *Given: Lemma P, (F1), (F3), Lemma G, Remark 3.3, Proposition 3
(E3(7)), Proposition 5 (the terms of BB(7)), (8.3), (8.4), (8.2).* Let A have seven elements. Every bad signing of A has
sum ±3, and then lies in X(A); or sum ±1 or ±5, and then lies in L_(5,i) for the one live level i of 5; or seven equal
signs. There are at most 20, at most 6, at most 2 of the three kinds (of 128). Moreover every signing of L_(5,i)
(i live) has sum ±1 or ±5, and a signing bad at some d with 7^l ∥ d, l a live level of 7, has seven equal signs.

**Lemma 9 (nine elements, by the sum of the signs).** *Given: for (a), (F1) alone; for (b), N1's Lemma 2,
Lemma 3 (a), Theorem 1. (Changed after the second referee's report, whose proof of (a) is taken: the text as returned
had here Proposition 3 with its proof, E3(4) = 0, Remarks 3.2, 3.3 and N1's Lemma 5.)* Let A have nine elements. (a) Every signing of X(A)
has sum ±3 or nine equal signs. (b) At most 30 bad signings (of 512) have a sum other than ±3, and the number of bad
signings plus the number of bad signings with a sum other than ±3 is at most 126.

**(8.11) (eleven elements; divisors prime to 3).** *Given: (F2), (F3), (F1), Lemma G, Remark 6.1, (8.6), N1's
Lemma 3 (b).* For eleven elements N(A) has at most 92 signings of 2048. (Changed after the second referee's report: the
text as returned had 94, with "Given: (F2), (F3), (F1), Remark 6.1, N1's Lemma 3 (b)". The 92 and its proof are the
referee's (its change 4, offered); 92 is attained (part 3).)

**Lemma N12 (twelve elements; divisors prime to 3).** *Given: (F1), (F2), (F3), Lemma G, Lemma R, (8.2), (8.3), (8.4),
(8.5).* For twelve elements N′(B) has at most 8 signings of 4096, and at most 6 unless the first live level of 5
has structure ((4,2,2,2,2); 0) (all of B in one group, classes of 4, 2, 2, 2, 2). More exactly N′(B) = N_5 ∪ N_7, where
N_5 = {bad at 5^(i_1)} \ F_0 (i_1 the first live level of 5) and N_7 = {bad at 7^l or at 7^l·5^(i_1)} \ F_0 (l the live
level of 7); N_5 ≠ ∅ only if every class of B modulo 5^(i_1) has at most 4 elements, N_7 ≠ ∅ only if some class
modulo 5^(i_1) has at least 6; so one of the two is empty.
(Added after the first referee's report, this sentence in its words:) N_5 = ∅ if 5 has no live level, N_7 = ∅ if 7 has
none; without a live level of 5 read 7^l for 7^l·5^(i_1). (Two things that the proof gives and the statement as
returned did not say, by the referee's remark; proved under "Exactness" at the end of the proof:) no signing outside
F_0 is bad at 7^l alone, so N_7 = {bad at 7^l·5^(i_1)} \ F_0; and the numbers are exact: |N_5| is 8, 6, 4, 4 for the
four structures of level i_1 "one group (4,2,2,2,2)", "the groups (3,1,1,1,1) and (1,1,1,1,1)", "a group (2,2,2,2,2)
and two further elements that are one subclass of another group", "two groups (1,1,1,1,1) and two further elements
that are one subclass of a third group", and 0 for every other structure; |N_7| is 0, 4 or 6; so |N′(B)| is 0, 4, 6
or 8. (The "Given" line had (8.7), which the proof does not use; taken out after the first referee's report.)

**Lemma X (two classes bad at one divisor).** *Given: (F2), (F3), (F1), Lemma G, Lemma P, Remarks 3.2, 3.3, Lemma 7s.* Let C (of
five or of seven elements) and C′ (of five elements) be multisets on one odd modulus. A bad signing of five elements has
sum ±3 ("type X") or five equal signs ("type L"). Let M_1 be the set of pairs (η, η′), η a signing of C with sum ±3, η′
a signing of C′ with five equal signs, such that η and η′ are bad at one common d; let M_2 be the set of pairs with η of
sum ±5 (five elements) or of sum ±1 or ±5 (seven elements), η′ of sum ±3, bad at one common d. Then M_1 and M_2 are not
both nonempty.

**Theorem A.** *Given: Lemma T; (8.2) to (8.9); Lemma N; (8.11); Lemma N12; Lemmas 7s, 9, X; Lemma G; (γ);
β(6) = 11/32, β(8) = 39/128, β(10) = 73/256; for five elements Lemma P, (F3), Remark 3.2, E3(5).* For every multiset B
of twelve elements on an odd modulus the number of bad signings outside F_0(B) is at most the following, by the 3-split
(signings of 4096; the second and third columns are the numbers the proof gives for II \ F_0 and III \ F_0; the rest is
|N′(B)| ≤ 8):

| 3-split | II \ F_0 | III \ F_0 | Bad \ F_0 at most |
|---|---|---|---|
| (12) | 0 | 0 | 8 |
| (11,1) | 0 | 0 | 8 |
| (10,2) | 4 | 80 | 92 |
| (9,3) | 0 | 126 | 134 |
| (8,4) | 0 | 48 | 56 |
| (7,5) | 16 | 128 | 152 |
| (6,6) | 0 | 84 | 92 |
| (10,1,1) | 92 | 0 | 100 |
| (9,2,1) | 0 | 0 | 8 |
| (8,3,1) | 78 | 0 | 86 |
| (8,2,2) | 114 | 32 | **154** |
| (7,4,1) | 70 | 0 | 78 |
| (7,3,2) | 26 | 72 | 106 |
| (6,5,1) | 80 | 0 | 88 |
| (6,4,2) | 120 | 24 | 152 |
| (6,3,3) | 78 | 48 | 134 |
| (5,5,2) | 32 | 64 | 104 |
| (5,4,3) | 80 | 60 | 148 |
| (4,4,4) | 130 | 0 | 138 |

So every multiset of twelve elements on every odd modulus has at most 924 + 154 = 1078 bad signings of 4096, and with
the multiset that the brief gives (two elements at each of 5, 22, 26, 27, 29, 38 on Z_45: 1078, recounted in part 3;
whose it is: part 5):
**β(12) = 539/2048.** (I do not claim that the numbers of the other rows are attained; part 3 says which were met.)
(Changed after the second referee's report: the row (10,1,1) read 94 and 102 in the text as returned; with the 92 of
(8.11) it reads 92 and 100. No other row is changed. The 92 of II is met by a multiset built for it: part 3, at its end.)

**Remark A′ (the row (10,1,1) is in truth at most 98). ADDED AFTER THE SECOND REFEREE'S SECOND LOOK; the statement and
the argument are the referee's (offered under "Anything else" of its second report), written out by me; read by
nobody. It rests on the statement of Lemma N12, which is the first referee's part, not the second's.** *Given: the
proof of the row (10,1,1) of Theorem A; the proof of (8.11); Lemma N12.* A multiset of twelve elements with 3-split
(10,1,1) has at most 98 bad signings outside F_0, and 98 is attained: the referee's
[165, 195, 255, 345, 483, 490, 672, 810, 819, 875, 960, 966] on Z_1155 has 92 signings in II \ F_0 and 6 in N′
(recounted by me: part 3, at its end). The row (10,1,1) of the table above and the number 100 of Theorem A stay as
they are.

**Corollary B (what a multiset with 1078 must look like; necessary conditions. As the text as returned listed them
they were not sufficient; changed after the first referee's report; what is sufficient is in Theorem C).** *Given:
Theorem A with its proof, Lemma N12.* If a multiset of twelve elements has 1078 bad signings, then its 3-split is
(8,2,2); its first live level of 5 has structure ((4,2,2,2,2); 0) and N′(B) has exactly 8 signings; III \ F_0 has
exactly 32 signings, so the class of eight has exactly 8 bad signings outside its own F_0 (it attains β(8)); exactly 2
signings are bad at some 3^(j_0)·e, e > 1 prime to 3, without being bad at 3^(j_0) or having sum 0; and the four sets
(112 with three equal sums ±2, these 2, the 32 of III, the 8 of N′) are pairwise disjoint. Every multiset of twelve
elements without 1078 bad signings has at most 1076, and 1076 is attained: by the multiset on Z_315 that the brief gives and,
by the first referee's report, by [5, 5, 9, 9, 11, 11, 13, 13, 17, 17, 20, 20] on Z_45, where the class of four lies
inside the eight (both recounted in part 3). (The text as returned had "III \ F_0 has 32 signings" only inside the
clause on the four sets, and read "Every other multiset of twelve elements has at most 1076".)

**Remark B′ (one more necessary condition; it uses the PROOF of N1's Lemma N, not only its statement).** *Given:
Corollary B; from the proof of N1's Lemma N its list of the cases in which N′ of a ten-element multiset A is not empty:
(a) the first live level of 5 of A is one full group with sizes (2,2,2,2,2) that holds all of A; (b) at the first live
level of 5 of A there are two full groups (1,1,1,1,1); (c) some level of 5 of A has structure ((6,1,1,1,1); 0).* In a
multiset with 1078 bad signings the class of four modulo 5^(i_1) is P ∪ P′, the union of the two classes of two of the
3-split (as in the multiset on Z_45).

**Theorem C (which multisets have 1078). ADDED AFTER THE FIRST REFEREE'S REPORT; the statement and the argument are
the referee's (its change 1), the argument written out and checked line by line by me; read by the
first referee at its second look, which found that it "holds as written with a complete proof" (part 0); the "Given"
was made narrower after that look, by its replacement 3.** *Given:
for (a) and the "if" of (b): the row (8,2,2) of Theorem A with its proof (so N1's Lemma N and (8.4); no other row is used); Lemma N12; Lemma T; (F1), in both directions; (F2); (8.2), (8.8);
β(8) = 39/128; and, for the "only if" of (b) alone, Corollary B and Remark B′ (so all nineteen rows of Theorem A and the list of cases in the proof of
N1's Lemma N).* Let B be a multiset of twelve elements on an odd modulus n. Three conditions:
(1) the 3-split of B is (8,2,2), with classes C_8, P, P′ modulo 3^(j_0);
(2) for some i all of B lies in one class modulo 5^(i−1), and its classes modulo 5^i are P ∪ P′ and four classes of two;
(3) C_8 has 8 bad signings outside F_0(C_8), each bad at some divisor d of n modulo which the two elements of P are
congruent and the two elements of P′ are congruent.
(a) Under (1) and (2) the number of bad signings of B is exactly 1046 + 4c, where c is the number of bad signings of
C_8 outside F_0(C_8) that are bad at some divisor d of n modulo which the two elements of P are congruent and the two
elements of P′ are congruent (c is even and at most 8).
(b) B has 1078 bad signings if and only if (1), (2) and (3) hold.
The referee's example that the conditions of Corollary B and Remark B′ without "III \ F_0 has 32 signings" are not
sufficient: [5, 5, 22, 26, 26, 27, 27, 29, 29, 37, 38, 38] on Z_45 has (1), (2), c = 0 and 1046 bad signings (one
element of the pair {22, 22} of the multiset on Z_45 is moved to 37: the same class modulo 3 and modulo 5, another
class modulo 9, so III is empty). Recounted in part 3.

## 2. The proofs

**Three facts used throughout.**
(G) Lemma G of Q3, for a root y of odd order e: if two disjoint sub-multisets T, T′ have equal slices at y, then
(ε|T, −ε|T′) is a signing of the multiset T ∪ T′ that is bad at e; if T = {b}, T′ = {b′}, then moreover ε_b = ε_b′ and
y^b = y^(b′); if the slice of T is 0, ε|T is a bad signing of T (bad at e), which is impossible for one element. When
3 ∤ e, "bad at e" puts the signing into N(T ∪ T′) or N(T).
(H) Sets of bad signings, and N(A), are closed under negating all signs. So if E is such a set of signings of r + 1
elements, the number of signings of the first r elements that lie in E together with a given last sign is |E|/2.
(γ) (N1, proof of Theorem 5.) Let E, E′ be sets of signings of two different classes, each closed under negating all
signs of its class, with sum ±3 on each (or ±5 on each), and D a set of signings of the remaining elements on which the
signs add up to 0. Then exactly half of E × E′ × D lies in F_0(B). *Proof:* negating all signs of the first class maps
E × E′ × D onto itself and exchanges "the two sums are opposite" (sum 0 for B) with "the two sums are equal". ∎

**Proof of Lemma R.** (Q3's proof of Remark 6.1, which uses of ε ∈ L_(q,i′) only that every group at level i′ is flat.)
By (F1) with p = 5 at level k, every group at level k is flat at a root x of order d/5^k. Let G be a full group at
level i, with subclasses C_1, …, C_5 (classes modulo 5^i), all occupied. A group at level k is a class modulo 5^(k−1),
and k − 1 ≥ i, so it lies inside one class modulo 5^i. If some C_t had exactly one element b, the group of b at level k
would hold b alone: one subclass with slice ±x^b ≠ 0 beside empty ones, not flat. So every C_t has at least two
elements. Level k is live: a full group G′ at level k has at least five elements and lies in one class modulo 5^i. If
that class is some C_t: m ≥ 5 + 4·2 = 13. If not, G′ lies outside G: m ≥ 10 + 5. ∎

**Proof of Lemma 7s.** By (F3) seven elements have at most one live level of 5, at most one of 7, none of a larger
prime. By Lemma P a bad signing ε is bad at some 3^i (i ≥ 1, seven signs do not add up to 0): then ε ∈ X(A) and its sum
is ±3 (Remark 3.3); or ε ∈ L_(7,l), l live; or ε ∈ L_(5,i), i live.
*A live level l of 7, ε bad at d, 7^l ∥ d.* The full group at level l holds seven elements in seven subclasses: all of
A, each alone. By (F1) (p = 7, x of order d/7^l) it is flat, and by (G) the seven signs are equal. This proves the last
sentence and "sum ±7 on L_(7,l)".
*ε ∈ L_(5,i), i live:* ε is bad at 5^i·3^j, x of order 3^j, every group at level i is flat at x (F1). The full group G
has sizes (3,1,1,1,1), (2,2,1,1,1), (2,1,1,1,1) or (1,1,1,1,1), with R = 0, 0, 1, 2 elements outside. Its single
elements have one sign v, and for a single element b_0 and a larger subclass T, (ε|T, −v) is a bad signing of T ∪ {b_0}
(G). (3,1,1,1,1): a bad signing of four elements has sum 0 (8.4), so σ(T) = v and the sum is 5v. (2,2,1,1,1): a bad
signing of three elements has equal signs (8.3), so ε = −v on both pairs and the sum is 3v − 4v = −v. (2,1,1,1,1) with
one element outside: that element is alone in a group with empty subclasses, not flat: no signing. (1,1,1,1,1) with two
outside: the two lie in a group that is not full, so its slices are 0; neither is alone (G), so they are one subclass
with a bad signing: opposite signs (8.2); the sum is 5v. So the sum is ±1 or ±5.
The three sets of sums {±3}, {±1, ±5}, {±7} are disjoint, so the sum tells the kind. Counts: |X(A)| ≤ E3(7)·128 = 20
(Proposition 3); |L_(5,i)| ≤ (3/64)·128 = 6 and |L_(7,l)| ≤ (1/64)·128 = 2 (Proposition 5; these are the terms of BB(7) in
Q3's Theorem 6). ∎

**Proof of Lemma 9.** (a) (The second referee's proof, its change 3, checked by me. It replaces my list of the twelve
partitions of 9 by the cases of Proposition 3, which stands in `result.as-returned.md` and which the referee checked
case by case, by its report.) By (F1) with x = 1, a signing bad at 3^i, i ≥ 1, has in every class modulo 3^(i−1) three
equal subclass sums. So every such class, and the whole, has a sum divisible by 3. For nine signs a sum that is odd
and divisible by 3 is ±3 or ±9, and ±9 is nine equal signs.
(b) Bad(A) = X(A) ∪ L_5 ∪ L_7 (N1's Lemma 2) with |L_5| ≤ 22, |L_7| ≤ 6 of 512 (N1's Lemma 3 (a)). By (a) a signing of
X(A) with a sum other than ±3 has nine equal signs: 2 signings. So at most 2 + 22 + 6 = 30 bad signings have another
sum, and |Bad(A)| ≤ 96 (N1's Theorem 1). ∎

**Proof of (8.11)** (with 92: the part on the prime 7 is the second referee's, its change 4, written out; the rest
as returned). Eleven signs do not add up to 0, so by (F2) a signing of N(A) is bad at some e′ > 1, 3 ∤ e′, all
of whose levels are live; its primes are 5, 7, 11 (F3). If the largest is 11 the signing is in L_11(A): at most 2
signings of 2048 (N1's Lemma 3 (b): 1/1024). If it is 5: e′ = 5^i with i the first live level (Remark 6.1), and the
signing is bad at 5^i. If that level has structure ((7,1,1,1,1); 0), by (F1) with x = 1 this is "the four single
elements have one sign v, the seven add up to v": 2·35 = 70 signings. Otherwise it lies in L_5(A), at most 66
(33/1024, N1's Lemma 3 (b)). If the largest prime is 7: e′ = 7^l·5^k, l the live level of 7, k ≥ 0, and the signing
lies in L_7(A). If level l does not have structure ((5,1^6); 0), L_7(A) has at most 18 signings (9/1024, N1's
Lemma 3 (b)). If it has, let x have order 5^k: by (F1) with p = 7 the one group, A, is flat at x; by (G) the six single
elements have one sign v, and for one of them, b_0, and the subclass T of five, (ε|T, −v) is a signing of the six
elements T ∪ {b_0} that is bad at 5^k; so it lies in N(T ∪ {b_0}) ⊂ F_0 (8.6), that is σ(T) = v: at most 2·10 = 20
signings. Together at most 70 + 20 + 2 = 92. (The text as returned took 22 for the prime 7, from N1's Lemma 3 (b)
alone, and had 94.) ∎

**Proof of Lemma N12.** Let ε ∈ N′(B). By (F2) ε is bad at some e′ > 1, 3 ∤ e′, all of whose levels are live. By (F3)
its primes are 5, 7, 11, and 7 and 11 have at most one live level each. If 5 | e′, 5^k ∥ e′, then k is the first live
level i_1 of 5 (Lemma R).
*Largest prime 11:* e′ = 11^l·e″, x of order e″ (prime to 3); all groups at level l are flat at x (F1). A full group
has eleven occupied subclasses: sizes (1,…,1) with one element outside, alone in its group, not flat; or (2,1,…,1):
then for the pair T and a single element b_0 of sign v, (ε|T, −v) is a bad signing of three elements at x (G), which is
impossible by (8.3). So this case is empty.
*Largest prime 5:* e′ = 5^(i_1), so ε ∈ N_5. By (F1) with x = 1 every group at level i_1 has five equal sums of signs.
A group that is not full has an empty subclass, so all its sums are 0 and all its subclasses have even size. A full
group has sizes of one parity. (1a) *A full group G with even sizes:* (2,2,2,2,2) with two elements outside, or
(4,2,2,2,2) with none. If the common sum is 0 the signs of B add up to 0 (the outside elements lie in groups that are
not full). Otherwise it is ±2. For (4,2,2,2,2): the eight elements of the pairs have one sign v and the four add up to
2v: 2·4 = 8 signings. For (2,2,2,2,2): ten equal signs, and the two outside (one subclass, opposite signs): 2·2 = 4.
(1b) *All full groups have odd sizes:* a full group then has an odd number of elements, the groups that are not full
hold an even number, so the number of full groups is even: two (three need 15 elements), with 5 + 5 elements (and a
pair with opposite signs outside) or 5 + 7: sizes (1,1,1,1,1) and (1,1,1,1,1), or (1,1,1,1,1) and (3,1,1,1,1). The
signs are equal in a group (1,1,1,1,1); in (3,1,1,1,1) the single elements have sign v and the three add up to v; the
sum of B is 5v + 5w for the two common sums v, w, so outside F_0, w = v: 2·2 = 4 signings, or 2·3 = 6.
So |N_5| ≤ 8, |N_5| ≤ 6 unless the structure is ((4,2,2,2,2); 0), and if N_5 ≠ ∅ every class modulo 5^(i_1) has at most
4 elements (the classes are the subclasses of the groups listed).
*Largest prime 7:* e′ = 7^l or 7^l·5^(i_1), so ε ∈ N_7; x of order 5^k (k = 0 or i_1); all groups at level l of 7 are flat
at x. There is one full group G (two need 14 elements). G has a single element (seven sizes ≥ 2 need 14); let b_0 be
one, v its sign; all single elements of G have sign v and the same x^b (G). A subclass T of G with two elements would
give a bad signing (ε|T, −v) of three elements at x: impossible (8.3). So the sizes of G are 1 or ≥ 3, with sum ≤ 12:
(1^7), (3,1^6), (4,1^6), (5,1^6), (6,1^6), (3,3,1^5), (4,3,1^5), with R = 5, 3, 2, 1, 0, 1, 0 elements outside. The
elements outside G lie in groups that are not full: all slices 0, so every occupied subclass U outside G has
ε|U ∈ N(U): not one element, not three (8.3). So R = 1 and R = 3 are impossible, for R = 2 the two are one subclass
with opposite signs (8.2), and for R = 5 the five are one subclass with five equal signs (8.5) (the other partitions of 5
have a part 1 or 3). Four structures remain.
 (i) ((6,1^6); 0), T the subclass of six. η = (ε|T, −v) is a signing of the seven elements A = T ∪ {b_0} that is bad at
 5^k (G). Seven signs do not add up to 0, so k ≥ 1, and by (F1) for A (p = 5, level k, x = 1) every group of A at level
 k has five equal η-sums; if none were full all sums would be 0; so a group of A is full, with sizes of one parity,
 hence odd (even sizes need ten elements): (3,1,1,1,1), or (1,1,1,1,1) with the other two elements in one subclass of
 another group with opposite η. In the first case η has 6 possibilities (the single elements of A have sign w, the
 three add up to w), in the second 4; by (H) half of them have η(b_0) = −v. So at most 6 signings ε.
 (ii) ((4,3,1^5); 0), T_4 and T_3. (ε|T_4, −v) ∈ N(T_4 ∪ {b_0}): five equal signs (8.5), ε = −v on T_4.
 (ε|T_3, −v) ∈ N(T_3 ∪ {b_0}): sum 0 (8.4), σ(T_3) = v. At most 2·3 = 6 signings.
 (iii) ((4,1^6); 2): ε = −v on the four as in (ii), the two outside have opposite signs: at most 2·2 = 4.
 (iv) ((1^7); 5): seven equal signs v, five equal signs w outside: at most 4.
 So |N_7| ≤ 6. *In each of (i) to (iv), k ≥ 1, level k of 5 is live in B, and some class of B modulo 5^k has at least six
 elements.* (i): k ≥ 1 was shown; a full group of A at level k is a class of A modulo 5^(k−1) with five occupied
 subclasses, so the group of B that contains it is full; the six single elements of G are congruent modulo 5^k (equal
 x^b). (ii), (iii): the five elements T_4 ∪ {b_0} have five equal signs and are bad at 5^k, so k ≥ 1 and, as in (i),
 they have a full group at level k: all five, one in each subclass; so level k is live in B. In (iii) the six single
 elements are congruent modulo 5^k. In (ii) the five single elements are; and the four elements T_3 ∪ {b_0}, bad at
 5^k under (ε|T_3, −v), have no full group, so every class of them modulo 5^k has sum 0 ((F1), x = 1): the class of
 b_0 holds an element of T_3 too: six congruent elements. (iv): the five outside elements have equal signs and are bad
 at 5^k: k ≥ 1 and they are a full group at level k, live in B; the seven single elements are congruent modulo 5^k.
 By Lemma R, k = i_1. So N_7 ≠ ∅ only if some class modulo 5^(i_1) has at least six elements.
Hence N′(B) ⊂ N_5 ∪ N_7 (and N_5, N_7 ⊂ N′(B) by their definitions), one of the two is empty, and the counts follow.
*Exactness (added after the first referee's report, which noted that the proof gives it).* (F1) holds in both
directions. *N_5:* a signing is bad at 5^(i_1) exactly if every group at level i_1 has five equal sums of signs, and
(1a), (1b) list every way in which this happens outside F_0. So |N_5| is exactly 8 for one group (4,2,2,2,2); 4 for a
group (2,2,2,2,2) with two further elements that are one subclass of another group; 4 for two groups (1,1,1,1,1) with
two further elements that are one subclass of a third group; 6 for the groups (3,1,1,1,1) and (1,1,1,1,1); and 0 for
every other structure of level i_1 (also when the two further elements are not one subclass: an element alone in a
subclass of a group that is not full has sum ±1, not 0). *N_7:* in each of (i) to (iv) k ≥ 1 was shown; so no signing
outside F_0 is bad at 7^l alone, and N_7 = {bad at 7^l·5^(i_1)} \ F_0. Let x have order 5^(i_1); a signing is bad at
7^l·5^(i_1) exactly if every group at level l of 7 is flat at x. In (i) this says: the six single elements are
congruent modulo 5^(i_1) and have one sign v, and η = (ε|T, −v) is bad at 5^(i_1) for A, that is, every group of A
at level i_1 has five equal η-sums ((F1) for A, x = 1). If the six are not congruent, N_7 = ∅. If they are, every such
η gives one ε (v = −η(b_0)), so |N_7| is the number of such η: 6 if A is one group (3,1,1,1,1), 4 if A is a group
(1,1,1,1,1) with its other two elements in one subclass of another group, 0 otherwise. In (ii) in the same way: 0
unless the five single elements are congruent modulo 5^(i_1) and T_4 ∪ {b_0} is a full group (1,1,1,1,1) at level i_1;
then ε = −v on T_4, and every class of T_3 ∪ {b_0} modulo 5^(i_1) must have sum 0 under (ε|T_3, −v): 2·3 = 6 signings
if the four are congruent, 2·2 = 4 if one element of T_3 is congruent to b_0 and the other two to each other, 0
otherwise. In (iii): 4 if the six single elements are congruent modulo 5^(i_1), T_4 ∪ {b_0} is a full group at level
i_1, and the two outside elements are one subclass at level l of 7 (congruent modulo 7^l) and congruent modulo 5^(i_1); 0 otherwise. In (iv): 4 if the seven are congruent
modulo 5^(i_1), and the five outside are one subclass at level l of 7 (congruent modulo 7^l) and a full group at level i_1 of 5; 0 otherwise (in (iii) and (iv) also when the outside elements are not one subclass at level l of 7, by the first part of the proof). (In each case the conditions named
are also sufficient for the groups to be flat: for a full group (1,1,1,1,1) at level i_1 with elements c_1, …, c_5 the
sum of the x^(c_t) is 0, so the slice of T_4 with the signs −v is v·x^(b_0), and the slice of five outside elements
with equal signs is 0. And the signings are outside F_0: their sums are 7v + 5w in (i) and (iv), w the sign of the
common η-sum or of the five outside, and 2v in (ii) and (iii).) So |N_7| is 0, 4 or 6, and |N′(B)| is 0, 4, 6 or 8. ∎

**Proof of Lemma X.** Let i (i′) be the live level of 5 of C (C′) if there is one; (F3) allows one at most for five and
for seven elements. For five elements no prime ≥ 7 has a live level, for seven none ≥ 11. A bad signing of five
elements is bad at a power of 3 other than 1 (sum ±3, Remark 3.2) or lies in L_(5,i′), where the full group holds the
five elements one in each subclass and the signs are equal (G); this is Lemma P and the first sentence claimed.
Let η′ be a signing of C′ bad at d, k = v_5(d), j = v_3(d). By (F2) η′ is bad at 3^j·5^k (the larger primes are not
live), and then, lowering the power of 5 while its level is not live, at 3^j·5^(i′) if i′ exists and i′ ≤ k, at 3^j
otherwise. So: (A) if η′ has five equal signs, then i′ exists and i′ ≤ k (bad at 3^j gives sum 0 or ±3, not ±5).
(B) If η′ has sum ±3 and i′ exists, then i′ > k (bad at 3^j·5^(i′) with i′ live gives five equal signs, by (F1) and (G)).
For C of five elements (A) and (B) hold with i. For C of seven elements and η bad at d: first the primes ≥ 11 go (F2);
then the power of 7 is lowered while its level is not live; if this stops at a live level of 7, η has seven equal signs
(Lemma 7s). So if the sum of η is ±1, ±3 or ±5, η is bad at 3^j·5^k, and then at 3^j·5^i if i exists and i ≤ k, at 3^j
otherwise. Bad at 3^j gives sum ±3 (Remark 3.3); bad at 3^j·5^i with i live gives sum ±1 or ±5 (Lemma 7s). So: (C) if η
has sum ±3 and i exists, then i > k; (D) if η has sum ±1 or ±5, then i exists and i ≤ k.
If M_1 ≠ ∅, for its d: i′ exists, i′ ≤ k, and i does not exist or i > k: so i′ exists, and i does not exist or i > i′.
If M_2 ≠ ∅: i exists, and i′ does not exist or i′ > i. The two exclude each other. ∎

**Proof of Theorem A.** By Lemma T, Bad(B) \ F_0 ⊂ N′(B) ∪ (II \ F_0) ∪ (III \ F_0); |N′(B)| ≤ 8 (Lemma N12); every
signing of III has ε|C_t ∈ Bad(C_t) for every class, all bad at one common d; for ε ∈ II the three slices of the classes
at a root y of order e, 3 ∤ e, are equal (0 for an empty class), so (G) applies to every two classes. Numbers of bad
signings used: a class of three: 2 (equal signs); of four: 6 (sum 0); of six: 20 with sum 0 and at most 2 others
(β(6) = 11/32); of eight: at most 8 outside its F_0 (β(8) = 39/128); of ten: at most 40 outside its F_0 (β(10) = 73/256);
of five: at most 6 with sum ±3 and at most 2 with five equal signs (Lemma X's first sentence; E3(5)·32 = 6); of seven:
at most 20, 6, 2 with sums ±3, ±1 or ±5, ±7 (Lemma 7s). Numbers of signings with a given sum: S_8 = 2: 56; S_7 = 1: 35;
S_6 = 2: 15; S_5 = 1: 10, S_5 = 3: 5; S_4 = 2: 4; S_3 = 1: 3.
- (12): II = III = ∅.
- (11,1): II: the third class is empty, so all slices are 0, but the slice of u is not: ∅. III: Bad(u) = ∅.
- (10,2): II: slices 0: ε|C_10 ∈ N(C_10), ε|P opposite; outside F_0(B), ε|C_10 ∈ N′(C_10): 2·2 = 4 (Lemma N). III: ε|P
  opposite and ε|C_10 ∈ Bad(C_10) \ F_0(C_10): 2·40 = 80.
- (9,3): II: ε|C_3 ∈ N(C_3) = ∅ (8.3). III: ε|C_3 has equal signs s and ε|C_9 is bad with σ(C_9) ≠ −3s. If b bad
  signings of C_9 have sum ±3 (half of them each sign, (H)) and o have another sum, this is 2o + b = (b + o) + o ≤ 126
  (Lemma 9 (b)).
- (8,4): II: slices 0: ε|C_8 ∈ N(C_8) ⊂ F_0(C_8) (8.8), σ(C_4) = 0 (8.4): inside F_0(B). III: σ(C_4) = 0 and
  ε|C_8 ∈ Bad(C_8) \ F_0(C_8): 6·8 = 48.
- (7,5): II: slices 0: ε|C_7 ∈ N(C_7), at most 8 (8.7), and ε|C_5 ∈ N(C_5), five equal signs (8.5): 8·2 = 16.
  III: (ε|C_7, ε|C_5) are bad at one d. Both of sum ±3: at most 20·6, half of it in F_0(B) by (γ): 60. Sum ±3 on C_7 and
  five equal signs on C_5 (M_1 of Lemma X): at most 20·2 = 40; sum ±1 or ±5 on C_7 and ±3 on C_5 (M_2): at most 6·6 = 36;
  only one of the two occurs for a given B: 40. Seven equal signs on C_7 and sum ±3 on C_5: 2·6 = 12. Sum ±1, ±5 or ±7
  on C_7 and five equal signs on C_5: 8·2 = 16. Together 128.
- (6,6): II: slices 0, both classes in N ⊂ F_0 (8.6): inside F_0(B). III: both bad, not both of sum 0: 2·20·2 + 2·2 = 84.
- (10,1,1): III = ∅. II: ε(u_1) = ε(u_2) = w (G) and (ε|C_10, −w) ∈ N(C_10 ∪ {u_1}), eleven elements: by (8.11) and (H)
  at most 46 for each w: 92. (47 and 94 in the text as returned; changed with (8.11) after the second referee's report.)
- (9,2,1): III = ∅. II: (ε|P, −ε(u)) ∈ N(three elements) = ∅.
- (8,3,1): III = ∅. II, w = ε(u): σ(C_3) = w by (8.4) (3 ways); (ε|C_8, −w) ∈ N(nine elements): at most 13 by (8.9) and
  (H). 2·3·13 = 78.
- (8,2,2): III: both pairs opposite and ε|C_8 ∈ Bad(C_8) \ F_0(C_8) (as B is outside F_0): 2·2·8 = 32.
  II: (ε|P, −ε|P′) is a bad signing of four elements, so σ(P) = σ(P′) =: τ (8.4). η = (ε|C_8, −ε|P) ∈ N(C_8 ∪ P) and
  η′ = (ε|C_8, −ε|P′) ∈ N(C_8 ∪ P′), ten elements each, with the same sum σ(C_8) − τ. If that sum is 0, the three sums
  are equal, and outside F_0(B) they are all 2 or all −2: 2·56 = 112 signings. If not, η ∈ N′(C_8 ∪ P) and
  η′ ∈ N′(C_8 ∪ P′). By Lemma N each of these two sets is empty or one signing with its negative. So η is one of two
  signings, which fixes ε on C_8 ∪ P; and η′ is one of two opposite signings that must agree with ε on C_8, which fixes
  η′ and so ε on P′. At most 2 signings. Together 114.
- (7,4,1): III = ∅. II, w = ε(u): (ε|C_4, −w) ∈ N(five): ε = −w on C_4 (8.5); (ε|C_7, −w) ∈ N(eight) ⊂ F_0 (8.8):
  σ(C_7) = w: 2·35 = 70.
- (7,3,2): II: (ε|C_3, −ε|P) ∈ N(five): ε = s on C_3, −s on P (8.5); (ε|C_7, s, s) ∈ N(nine): at most 26 signings (8.9),
  by (H) at most 13 for each s: 26. III: ε|P opposite (2), ε|C_3 = (s,s,s) (2), ε|C_7 bad: with sum ±3, at most 20,
  half in F_0(B) by (γ): 40; with another sum, at most 8: 32. Together 72.
- (6,5,1): III = ∅. II, w = ε(u): (ε|C_5, −w) ∈ N(six) ⊂ F_0 (8.6): σ(C_5) = w (10 ways); (ε|C_6, −w) ∈ N(seven): at
  most 4 by (8.7) and (H). 2·10·4 = 80.
- (6,4,2): II: (ε|C_4, −ε|P) ∈ N(six) ⊂ F_0 and (ε|C_6, −ε|P) ∈ N(eight) ⊂ F_0: three equal sums, outside F_0(B) all 2
  or all −2: 2·15·4·1 = 120. III: ε|P opposite, σ(C_4) = 0, ε|C_6 ∈ Bad(C_6) \ F_0(C_6): 2·6·2 = 24.
- (6,3,3): II: (ε|C_6, −ε|C_3) ∈ N(nine): at most 26 signings of C_6 ∪ C_3 (8.9); (ε|C_3, −ε|C_3′) ∈ N(six) ⊂ F_0:
  σ(C_3′) = σ(C_3), at most 3 ways: 78. III: equal signs s in C_3, s′ in C_3′; ε|C_6 of sum 0 needs s = s′ outside
  F_0(B): 20·2 = 40; ε|C_6 one of the at most 2 others: 2·4 = 8. Together 48.
- (5,5,2), classes C, C′, P: II: for a signing a of P let n_a (n′_a) be the number of signings of C (of C′) that lie
  in N(C ∪ P) (in N(C′ ∪ P)) together with −a. Σ_a n_a ≤ 8 (8.7) and n_a = n_(−a) (H), so n_a ≤ 4, and the same for n′.
  II has at most Σ_a n_a·n′_a ≤ 4·8 = 32 signings. III: ε|P opposite (2); (ε|C, ε|C′) bad at one d: both of sum ±3:
  6·6/2 = 18 by (γ); both with five equal signs: 2·2/2 = 2 by (γ); mixed: only one order occurs (Lemma X): 6·2 = 12.
  2·32 = 64.
- (5,4,3): II: (ε|C_4, −ε|C_3) ∈ N(seven): at most 8 signings of C_4 ∪ C_3 (8.7); (ε|C_5, −ε|C_3) ∈ N(eight) ⊂ F_0:
  σ(C_5) = σ(C_3), at most 10 ways: 80. III: σ(C_4) = 0 (6), ε|C_3 = (s,s,s) (2), ε|C_5 bad: sum ±3: 6·2·6/2 = 36 by (γ);
  five equal signs: 6·2·2 = 24. Together 60.
- (4,4,4): II: every two classes give a signing in N(eight) ⊂ F_0 (8.8): three equal sums, outside F_0(B) all ±2
  (2·4·4·4 = 128) or all ±4 (2): 130. III: every class has sum 0 (8.4): inside F_0(B).
These are the nineteen partitions of 12 into at most three parts. The largest number is 154. ∎

**Proof of Remark A′** (the second referee's argument, from its second look, written out; read by nobody). Let the
3-split be (10,1,1) and A = C_10 ∪ {u_1}, eleven elements. By the proof of the row (10,1,1), III = ∅ and II \ F_0 has at
most |N(A)| signings (at most |N(A)|/2 for each w). By the proof of (8.11): if the first live level of 5 of A does not
have structure ((7,1,1,1,1); 0), then |N(A)| ≤ 66 + 20 + 2 = 88, and with |N′(B)| ≤ 8 (Lemma N12) B has at most
88 + 8 = 96 bad signings outside F_0. If it has that structure, at level i: A lies in one class modulo 5^(i−1) and has
a class of seven modulo 5^i. For j < i, B = A ∪ {u_2} meets at most two classes modulo 5^j, so no level below i is live
for B; at level i the group that contains A is full. So i is the first live level of 5 of B, and a class of B modulo
5^i has at least seven elements. By Lemma N12, N_5(B) = ∅ (N_5 ≠ ∅ needs classes of at most 4), so N′(B) = N_7 has at
most 6 signings, and B has at most 92 + 6 = 98 bad signings outside F_0. ∎

**Proof of Corollary B.** Every row but (8,2,2) is at most 152. In the row (8,2,2) the proof covers Bad \ F_0 by four
sets of at most 112, 2, 32 and 8 signings: 154 needs all four numbers and disjointness. |N′(B)| = 8 needs the structure
((4,2,2,2,2); 0) (Lemma N12); 32 in III needs 8 bad signings of the class of eight outside its F_0. All counts are even
(a signing and its negative), so "not 1078" means "at most 1076". (Added after the first referee's report: 1076 is
attained, by the two multisets named in the statement; part 3.) ∎

**Proof of Remark B′.** By Corollary B, B lies in one class modulo 5^(i_1 − 1) and has classes Q_0 (four elements),
Q_1, …, Q_4 (two each) modulo 5^(i_1); and two signings lie in the last piece of II, so N′(C_8 ∪ P) and N′(C_8 ∪ P′) are
not empty (proof of the row (8,2,2)). Let A = C_8 ∪ P = B without P′. A lies in one class modulo 5^(i_1 − 1), so no level
below i_1 is live for A, and for k ≥ i_1 every class of A modulo 5^k lies in some Q_t and has at most four elements.
(c) needs, at some level k, a class of six modulo 5^k that is not all of A; for k < i_1 all of A is one class, and for k ≥ i_1 no class has six: impossible. (b) needs two classes of five elements each modulo 5^(k−1) for some
k, so k − 1 ≥ i_1: impossible. So (a): A is one full group (2,2,2,2,2) at a level k; k > i_1 would put the ten elements
into one class modulo 5^(i_1); so k = i_1 and the classes Q_t without P′ have sizes (2,2,2,2,2): P′ ⊂ Q_0. In the same
way P ⊂ Q_0. ∎

**Proof of Theorem C** (the first referee's argument, written out). Assume (1) and (2). By (2), B lies in one class
modulo 5^(i−1) and meets five classes modulo 5^i: i is the first live level of 5, B is one full group there with sizes
(4,2,2,2,2), the class of four is Q_0 = P ∪ P′, and the four classes of two make up C_8.
*N′(B) has exactly 8 signings.* By (F1) with x = 1, in both directions, a signing is bad at 5^i exactly if the five
classes have equal sums of signs; outside F_0 the common sum is 2v, v = ±1: the eight elements of C_8 have sign v and
Q_0 has sum 2v: 2·4 = 8 signings. So |N_5| = 8, N_7 = ∅ (Lemma N12: one of the two is empty) and N′(B) = N_5.
*II \ F_0 has exactly 112 + 2 signings.* The 112 signings with σ(C_8) = σ(P) = σ(P′) = ±2 are bad at 3^(j_0) ((F1)
with x = 1). By the proof of the row (8,2,2) at most 2 further signings lie in II \ F_0. The two signings ε = v on C_8,
−v on P ∪ P′ are such: let y have order 5^i; y^b depends on b modulo 5^i only, and the multiset C_8 ∪ P has two
elements in each of the five classes modulo 5^i inside one class modulo 5^(i−1), so the sum of y^b over C_8 ∪ P is 0;
v times this sum is the slice of C_8 minus the slice of P; likewise for P′; so the three slices are equal, and ε is
bad at 3^(j_0)·5^i by (F1) with p = 3 (the converse direction). Its sums are 8v, −2v, −2v: it is not in F_0 and not
among the 112.
*III \ F_0 has exactly 4c signings.* Let d be a divisor of n with 3^j ∥ d, j > j_0. A class modulo 3^(j−1) that meets
one of C_8, P, P′ lies in it, so the groups at level j of B are the groups at level j of the three multisets C_8, P,
P′; by (F1) in both directions, ε is bad at d exactly if ε|C_8, ε|P and ε|P′ are bad at d (one half of this is
Lemma T's third case). A signing of two elements p_1, p_2 is bad at d exactly if the signs are opposite and
ζ^(p_1 − p_2) = 1 for a primitive d-th root ζ, that is p_1 ≡ p_2 (mod d) ((8.2) and its proof). So III is the set of
ε such that ε|P and ε|P′ have opposite signs and ε|C_8 is bad at some d with 3^(j_0 + 1) | d modulo which the two
elements of P are congruent and the two elements of P′ are congruent; on III the signs of B add up to σ(C_8). A bad
signing of C_8 outside F_0(C_8) is bad only at divisors d with 3^(j_0 + 1) | d: C_8 lies in one class modulo 3^(j_0),
so its levels 1, …, j_0 of 3 are not live, and if 3^j ∥ d with j ≤ j_0, (F2) applied j times makes the signing bad at
a divisor prime to 3, hence of sum 0 by (8.8). So for these signings the condition 3^(j_0 + 1) | d holds by itself,
and III \ F_0 has 2·2·c signings.
*The four sets are pairwise disjoint,* by the pair (σ(P), σ(P′)) and σ(C_8): on the 112 the pair is (2w, 2w) and
σ(C_8) = 2w; on the 2 it is (−2v, −2v) and σ(C_8) = 8v; on N′(B) three elements of Q_0 have sign v and one has −v, so
one of the two sums is 0 and the other 2v; on III it is (0, 0).
By Lemma T and the proof of the row (8,2,2), Bad(B) \ F_0 is the union of these four sets. So B has
924 + 112 + 2 + 8 + 4c = 1046 + 4c bad signings: (a). c is even (a signing and its negative) and at most 8
(β(8) = 39/128).
(b) *If:* (3) says c = 8, and 1046 + 32 = 1078. *Only if:* by Corollary B the 3-split is (8,2,2) and the first live
level i_1 of 5 has structure ((4,2,2,2,2); 0); by Remark B′ the class of four is P ∪ P′, so the other four classes
modulo 5^(i_1) are four classes of two: (1), and (2) with i = i_1. By (a), 1078 = 1046 + 4c, so c = 8: (3). ∎

## 3. The tests

All counts are exact: every multiset is taken through all its signings (4096 for twelve elements), and "bad at d" is decided from the definition, by reducing the signed polynomial modulo Φ_d with the integer vectors of `eng.redmat`, for every divisor d of the modulus. Every number of this part is written by `mkpart3.py` from the output files, or is a line of an output file. "Tree-shaped random": for each prime power of the modulus the residues are drawn as a random tree (few classes, often one heavy), the primes laid across each other at random (N1's generator, copied).

What each kind of run can break. *Tree-shaped random* and *uniformly random*: they do not know my lists of structures, so they are the check that Lemma N12 misses no structure (as far as chance meets one). *Split-first*: every 3-split equally often, each class with trees of its own, so II and III are often nonempty. *The built family*: the structures of the proof of Lemma N12 and the kind of the multiset on Z_45, laid as the proofs say, so that N_5, N_7, the two extra signings of the row (8,2,2) and the value 154 occur often; it cannot find a structure that my lists miss. *All of Z_9*: powers of 3 only (no N′). *All of Z_15*: every multiset there, up to the translations by 5, 10 and the unit 11, in three runs; N′ at 5 and II with e = 1 or 5; no III (9 does not divide 15), no 7.

**Twelve elements** (`t12test.py`; the docstring lists the assertions a) to e)). Asserted on every multiset: "bad at 1" = "sum 0"; Lemma T, first case; Lemma N12 whole (|N′| ≤ 8; N′ = N_5 ∪ N_7; not both nonempty; the sizes of the classes modulo 5^(i_1); "at most 6 unless ((4,2,2,2,2); 0)"); |II \ F_0| and |III \ F_0| each against its number in Theorem A, and |Bad \ F_0| against the number of the row; for the split (8,2,2): exactly 112 signings outside F_0 are bad at 3^(j_0), and at most 2 further signings lie in II \ F_0. On a part of the multisets (every fourth; in the exhaustive run every sixteenth), Lemma T, third case: for ε in III every ε|C_t is a bad signing of C_t. Not asserted by a program: the second case of Lemma T (equal slices), and the single steps inside the rows.

| run | kind of multisets | multisets | with N′ ≠ ∅ | with N_5 ≠ ∅ | with N_7 ≠ ∅ | (8,2,2) with the two extra signings of II | with exactly 154 beyond sum 0 | third case of Lemma T checked on | failures |
|---|---|---|---|---|---|---|---|---|---|
| `twelve-cls-12.out` | the 3-split chosen first, then each class a tree of its own for 3, 5, 7; moduli 9 to 525 | 111408 | 2629 | 2611 | 18 | 2 | 0 | 530 | 0 |
| `twelve-cls-32.out` | the 3-split chosen first, then each class a tree of its own for 3, 5, 7; moduli 9 to 525 | 43076 | 1013 | 1010 | 3 | 1 | 0 | 204 | 0 |
| `twelve-cls-42.out` | the 3-split chosen first, then each class a tree of its own for 3, 5, 7; moduli 9 to 525 | 32516 | 762 | 753 | 9 | 1 | 0 | 153 | 0 |
| `twelve-ex15s-A.out` | ALL multisets on Z_15 with the 3-splits named, up to the translations by 5, 10 and the unit 11 (no III on Z_15); multisets by split (8, 2, 2): 59400; (7, 5): 41580; (4, 4, 4): 59640; (9, 3): 25025; (10, 2): 15015; (10, 1, 1): 15015; (6, 3, 3): 132300; (5, 5, 2): 120015; (11, 1): 6825; (12,): 1820: COMPLETE | 476635 | 4720 | 4720 | 0 | 15 | 0 | 0 | 0 |
| `twelve-ex15s-B.out` | ALL multisets on Z_15 with the 3-splits named, up to the translations by 5, 10 and the unit 11 (no III on Z_15); multisets by split (6, 4, 2): 220500; (6, 6): 22155; (8, 4): 34650; (7, 3, 2): 173250; (8, 3, 1): 86625: COMPLETE | 537180 | 5240 | 5240 | 0 | 0 | 0 | 0 | 0 |
| `twelve-ex15s-C.out` | ALL multisets on Z_15 with the 3-splits named, up to the translations by 5, 10 and the unit 11 (no III on Z_15); multisets by split (5, 4, 3): 308700; (7, 4, 1): 115500; (6, 5, 1): 132300; (9, 2, 1): 53625: COMPLETE | 610125 | 6360 | 6360 | 0 | 0 | 0 | 0 | 0 |
| `twelve-ex9-0.out` | ALL multisets containing 0 on Z_9 (COMPLETE) | 75582 | 0 | 0 | 0 | 0 | 0 | 94 | 0 |
| `twelve-fam-11.out` | built for Lemma N12 and for the row (8,2,2): the structures of the proofs laid as the proofs say, about 3 in 10 with one residue redrawn at random; moduli 35 to 1225 | 56768 | 29469 | 21503 | 7966 | 3396 | 188 | 178 | 0 |
| `twelve-fam-31.out` | built for Lemma N12 and for the row (8,2,2): the structures of the proofs laid as the proofs say, about 3 in 10 with one residue redrawn at random; moduli 35 to 1225 | 30912 | 15927 | 11704 | 4223 | 1803 | 104 | 111 | 0 |
| `twelve-fam-41.out` | built for Lemma N12 and for the row (8,2,2): the structures of the proofs laid as the proofs say, about 3 in 10 with one residue redrawn at random; moduli 35 to 1225 | 21312 | 8521 | 6185 | 2336 | 2107 | 55 | 99 | 0 |
| `twelve-rand-13.out` | tree-shaped random; moduli 9 to 525 | 116800 | 1208 | 1199 | 9 | 0 | 0 | 425 | 0 |
| `twelve-rand-43.out` | tree-shaped random; moduli 9 to 525 | 47168 | 478 | 475 | 3 | 1 | 0 | 186 | 0 |
| `twelve-unif-25.out` | uniformly random; moduli 9 to 105 | 137408 | 1719 | 1719 | 0 | 0 | 0 | 284 | 0 |
| `twelve-y-44.out` | the kind y alone: 3-split (8,2,2), both ten-element multisets C_8 ∪ P and C_8 ∪ P′ laid so that they carry the third kind of N′ of N1's Lemma N ((4,1^6) at 7 with (6,1,1,1,1) at 5), about 3 in 10 with one residue redrawn; moduli 105, 315, 525, 735 | 2608 | 0 | 0 | 0 | 1990 | 0 | 0 | 0 |
| `twelve-z-45.out` | the kind z alone: the same with the second kind of N′ (two full groups (1,1,1,1,1) of 5), about 3 in 10 with one residue redrawn; moduli 75, 225, 525, 675 | 2736 | 7 | 7 | 0 | 2138 | 0 | 74 | 0 |

Together 2302234 multisets of twelve elements in 15 runs; failures: 0; multisets above 154: none. Cross-check of the count of bad signings with `eng.values` on further multisets: 10 of 10 equal (`twelve-cls-12.out`), 10 of 10 equal (`twelve-cls-32.out`), 10 of 10 equal (`twelve-cls-42.out`), 10 of 10 equal (`twelve-fam-11.out`), 10 of 10 equal (`twelve-fam-31.out`), 10 of 10 equal (`twelve-fam-41.out`), 10 of 10 equal (`twelve-rand-13.out`), 10 of 10 equal (`twelve-rand-43.out`), 10 of 10 equal (`twelve-unif-25.out`).

Remark B′ (a multiset with exactly 154 has 3-split (8,2,2) and its class of four modulo 5^(i_1) is P ∪ P′) was added to the program after the first three runs; it was asserted on every multiset with exactly 154 of the later runs: 159 multisets (104 in `twelve-fam-31.out`, 55 in `twelve-fam-41.out`), and on the multiset of the brief.

The kinds y and z were added after the runs `twelve-fam-11.out` and `twelve-fam-31.out` (in those, the two extra signings of the row (8,2,2) come from the kind of the multiset on Z_45, where C_8 ∪ P is (2,2,2,2,2) at 5: the first kind of N′ of N1's Lemma N). `twelve-fam-41.out` contains the kind y; `twelve-y-44.out` and `twelve-z-45.out` are the kinds y and z alone (z is never drawn by the family itself).

By 3-split, over these runs (signings of 4096):

| 3-split | multisets | largest II \ F_0 met | the proof allows | largest III \ F_0 met | the proof allows | largest Bad \ F_0 met | Theorem A allows | largest N′ met |
|---|---|---|---|---|---|---|---|---|
| (12) | 128630 | 0 | 0 | 0 | 0 | 8 | 8 | 8 |
| (11,1) | 27194 | 0 | 0 | 0 | 0 | 8 | 8 | 8 |
| (10,2) | 34257 | 4 | 4 | 64 | 80 | 72 | 92 | 8 |
| (9,3) | 42460 | 0 | 0 | 70 | 126 | 78 | 134 | 8 |
| (8,4) | 52071 | 0 | 0 | 48 | 48 | 56 | 56 | 8 |
| (7,5) | 61236 | 6 | 16 | 60 | 128 | 68 | 152 | 8 |
| (6,6) | 37678 | 0 | 0 | 40 | 84 | 48 | 92 | 8 |
| (10,1,1) | 42739 | 90 | 94 | 0 | 0 | 90 | 102 | 8 |
| (9,2,1) | 91200 | 0 | 0 | 0 | 0 | 8 | 8 | 8 |
| (8,3,1) | 112396 | 60 | 78 | 0 | 0 | 66 | 86 | 8 |
| (8,2,2) | 101501 | 114 | 114 | 32 | 32 | 154 | 154 | 8 |
| (7,4,1) | 140055 | 70 | 70 | 0 | 0 | 76 | 78 | 8 |
| (7,3,2) | 211232 | 20 | 26 | 40 | 72 | 54 | 106 | 8 |
| (6,5,1) | 159159 | 60 | 80 | 0 | 0 | 60 | 88 | 8 |
| (6,4,2) | 268333 | 120 | 120 | 24 | 24 | 152 | 152 | 8 |
| (6,3,3) | 166896 | 56 | 78 | 40 | 48 | 96 | 134 | 8 |
| (5,5,2) | 151957 | 18 | 32 | 36 | 64 | 46 | 104 | 8 |
| (5,4,3) | 388871 | 60 | 80 | 36 | 60 | 66 | 148 | 8 |
| (4,4,4) | 84369 | 130 | 130 | 0 | 0 | 138 | 138 | 8 |

The number of Theorem A for Bad \ F_0 was met in the rows (12), (11,1), (8,4), (9,2,1), (8,2,2), (6,4,2), (4,4,4); in the other rows it is not shown to be attained. In the split (8,2,2) the largest number met of signings of II \ F_0 that are not bad at 3^(j_0) was 2 (allowed 2).

(Note added after the second referee's report: these fifteen runs asserted 94 and 102 for the row (10,1,1), the numbers of the text as returned, and the table above shows them as allowed; the row now reads 92 and 100; the largest numbers met in it, in the table, are below both. A run with 92 and 100 asserted is at the end of this part.)

Lemma N12, what was met. N_5 ≠ ∅, by the structure of the first live level of 5 (sizes of the full groups; elements outside them): multisets, largest |N_5| met:

- (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 2): 1975 multisets, largest 4
- (((2, 2, 2, 2, 2),), 2): 2049 multisets, largest 4
- (((3, 1, 1, 1, 1), (1, 1, 1, 1, 1)), 0): 2187 multisets, largest 6
- (((4, 2, 2, 2, 2),), 0): 57275 multisets, largest 8

N_7 ≠ ∅, by the structure of the live level of 7 (sizes of the full group; elements outside): multisets, largest |N_7| met:

- ((1, 1, 1, 1, 1, 1, 1), 5): 969 multisets, largest 4
- ((4, 1, 1, 1, 1, 1, 1), 2): 907 multisets, largest 4
- ((4, 3, 1, 1, 1, 1, 1), 0): 7267 multisets, largest 6
- ((6, 1, 1, 1, 1, 1, 1), 0): 5424 multisets, largest 6

**The two multisets that the brief gives** (`t12ex.py`, `examples.out`), with the assertions of `t12test.py` on them:

```
[5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38] on Z_45: bad signings 1078 of 4096; eng.values gives 1078 ; 3-split ((8, 2, 2), 1) ; structure at 5: [(1, [[2, 2, 2, 2, 4]])]
[48, 132, 172, 180, 180, 186, 219, 225, 230, 234, 266, 298] on Z_315: bad signings 1076 of 4096; eng.values gives 1076 ; 3-split ((8, 2, 2), 1) ; structure at 5: [(1, [[2, 2, 2, 2, 4]])]
== the two multisets of the brief
  (8,2,2) multisets with II' nonempty                            1
  multisets                                                      2
  multisets on which the third case of Lemma T was checked       2
  multisets with N' nonempty                                     2
  multisets with N5 nonempty                                     2
  multisets with exactly 154 beyond sum 0                        1
  multisets with exactly 154 on which Remark B' was checked      1
   (8, 2, 2)           2   114 (114)    32 ( 32)   154 (154)   8
  (8,2,2): largest number met of signings of II \ F0 not bad at 3^j0: 2 (allowed 2)
  above 154: []
  FAILURES: 0 []
```

**(8.11) directly** (`t12small.py r11`; "largest met" is the largest |N| met; allowed 94 when it was run; (8.11) now says 92, which is the largest met here; a run with 92 asserted is at the end of this part):

```
== r11, seed 21. ALL multisets of eleven elements containing 0 on Z_5 and Z_7: 9009; then tree-shaped random (2 of 3) and built heavy (1 of 3); by modulus {15: 3036, 25: 3036, 35: 6072, 45: 3036, 55: 3036, 77: 3036, 105: 6072, 165: 3036, 175: 3036, 245: 3036, 315: 3036, 385: 6072, 1155: 3036}
  multisets                                                  57585
  multisets with N nonempty                                  25063
  multisets with |N| >= 90                                   6243
  largest met: {'N': 92}
  FAILURES: 0 []
seconds: 225
```

**Lemma 9 directly** (`t12small.py nine`; (a) and (b) asserted on every multiset; "largest met": the largest number of bad signings, the largest number of bad signings with a sum other than ±3 (allowed 30), the largest sum of the two (allowed 126)):

```
== nine, seed 22. ALL multisets of nine elements containing 0 on Z_9: 12870; then tree-shaped random; by modulus {15: 17796, 21: 17796, 27: 35592, 45: 35592, 63: 17796, 75: 17796, 81: 17796, 105: 35592, 135: 17796, 225: 17796, 243: 17796, 315: 35592, 525: 17796}
  multisets                                                  315402
  multisets with X nonempty                                  88191
  multisets with nine equal signs in X                       12419
  largest met: {'bad': 96, 'other': 28, 'both': 122}
  FAILURES: 0 []
seconds: 225
```

**Lemma 7s directly** (`t12small.py seven`; asserted: the counts by sum, and "sum ±3" = "bad at a power of 3"; "largest met": the largest numbers of bad signings with sum ±3 (allowed 20), with sum ±1 or ±5 (allowed 6), with sum ±7 (allowed 2)):

```
== seven, seed 24. ALL multisets of seven elements containing 0 on Z_15: 38760; then tree-shaped random; by modulus {9: 19515, 21: 19515, 27: 19515, 35: 19515, 45: 39030, 63: 19515, 75: 19515, 105: 39030, 135: 19515, 225: 19515, 315: 39030, 525: 19515, 735: 19515}
  multisets                                                  351000
  multisets with a bad signing of sum +-1                    165
  multisets with a bad signing of sum +-1 or +-5             56348
  largest met: {3: 20, 15: 6, 7: 2}
  FAILURES: 0 []
seconds: 150
```

**Lemma X directly** (`t12small.py mix`; pairs of multisets on one modulus, every common divisor d, not only those of III; "largest met": the largest number of pairs bad at a common divisor whose sums do not add up to 0, for five and five elements (allowed 32) and for seven and five (allowed 128)):

```
== mix, seed 23. ; by modulus {15: 40560, 45: 81120, 75: 40560, 105: 40560, 135: 81120, 225: 81120, 315: 40560, 525: 40560, 675: 40560}
  5 and 5: with M1 nonempty                                  1987
  5 and 5: with M2 nonempty                                  1940
  7 and 5: with M1 nonempty                                  1606
  7 and 5: with M2 nonempty                                  1032
  pairs of multisets (5 and 5 elements)                      243360
  pairs of multisets (7 and 5 elements)                      243360
  largest met: {5: 20, 7: 66}
  FAILURES: 0 []
seconds: 225
```


**Added after the two referees' reports** (`t12c.py`; exact as above: all signings, "bad at d" from the definition). In its twelve-element runs every multiset goes through all assertions of `t12test.py`, with 92 and 100 for the row (10,1,1), and through these: Theorem C (a) whenever (1) and (2) hold, with c counted from the definition (the signings of C_8 by divisor, over the divisors modulo which the two elements of P and the two of P′ are congruent); Theorem C (b) on every multiset (1078 bad signings exactly when (1), (2) hold and c = 8); the additions to Lemma N12 (no signing outside F_0 bad at 7^l alone; |N′| one of 0, 4, 6, 8; |N_5| equal to the number of its structure and 0 for every other structure). Not asserted by a program: the exact values of |N_7| by structure (only that |N′| is 0, 4, 6 or 8). Of each output the lines of the earlier assertions are shortened here to the number of multisets, the rows (8,2,2) and (10,1,1) (largest II \ F_0, III \ F_0 and Bad \ F_0 met, each with the number allowed in brackets, and the largest N′) and the failures; the files have all lines.

The named multisets (`t12c.py named`, `after-named.out`): the first referee's example with 1046; the multiset on Z_45, with its numbers of signings bad at d, which are the six numbers that section 17's second text prints for it; the multiset on Z_315; the first referee's second multiset with 1076; its multiset with 1078 and split level 2:

```
[5, 5, 22, 26, 26, 27, 27, 29, 29, 37, 38, 38] on Z_45 (the first referee's example for its change 1 (one element of the pair {22, 22} moved to 37)): bad signings 1046 of 4096; 3-split (8, 2, 2) at level 1; (1) and (2): True; c = 0; structure at 5: [(1, [[2, 2, 2, 2, 4]])]
[5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38] on Z_45 (the multiset on Z_45): bad signings 1078 of 4096; 3-split (8, 2, 2) at level 1; (1) and (2): True; c = 8; structure at 5: [(1, [[2, 2, 2, 2, 4]])]
[48, 132, 172, 180, 180, 186, 219, 225, 230, 234, 266, 298] on Z_315 (the multiset on Z_315): bad signings 1076 of 4096; 3-split (8, 2, 2) at level 1; (1) and (2): False; c = None; structure at 5: [(1, [[2, 2, 2, 2, 4]])]
[5, 5, 9, 9, 11, 11, 13, 13, 17, 17, 20, 20] on Z_45 (the first referee's second multiset with 1076 (the class of four inside the eight)): bad signings 1076 of 4096; 3-split (8, 2, 2) at level 1; (1) and (2): False; c = None; structure at 5: [(1, [[2, 2, 2, 2, 4]])]
[28, 28, 37, 46, 91, 109, 109, 115, 115, 127, 130, 130] on Z_135 (the first referee's multiset with 1078 and split level 2): bad signings 1078 of 4096; 3-split (8, 2, 2) at level 2; (1) and (2): True; c = 8; structure at 5: [(1, [[2, 2, 2, 2, 4]])]
the multiset on Z_45, number of signings bad at d (those of sum 0 included), by divisor d: 1: 924, 3: 392, 5: 104, 9: 128, 15: 66, 45: 64
== the named multisets
  (8,2,2) multisets with II' nonempty                            3
  multisets                                                      5
  multisets with exactly 154 beyond sum 0                        2
   (8, 2, 2)           5   114 (114)    32 ( 32)   154 (154)   8
  (8,2,2): largest number met of signings of II \ F0 not bad at 3^j0: 2 (allowed 2)
  above 154: []
  FAILURES: 0 []
  -- the added statements (C), (N):
  multisets                                                      5
  multisets with (1) and (2)                                     3
  multisets with (1), (2) and c = 0                              1
  multisets with (1), (2) and c = 8                              2
  multisets with 1076 bad signings                               2
  multisets with 1078 bad signings                               2
  multisets with |N'| = 8                                        5
  multisets with |N5| = 8, as its structure says                 5
  FAILURES of the added assertions: 0 []
seconds: 0
```

All multisets on Z_45 with (1) and (2) at the first levels (`t12c.py ex45`, `after-ex45.out`):

```
== ALL multisets on Z_45 with (1) at split level 1 and (2) at level 1 of 5, up to translation: the eight at 0 modulo 3 as four pairs in the classes 1, 2, 3, 4 modulo 5, P at 1 and P' at 2 modulo 3, both in the class 0 modulo 5; every choice of the residues modulo 9: 46656 multisets
  (8,2,2) multisets with II' nonempty                            46656
  multisets                                                      46656
  multisets with exactly 154 beyond sum 0                        1944
   (8, 2, 2)       46656   114 (114)    32 ( 32)   154 (154)   8
  (8,2,2): largest number met of signings of II \ F0 not bad at 3^j0: 2 (allowed 2)
  above 154: []
  FAILURES: 0 []
  -- the added statements (C), (N):
  multisets                                                      46656
  multisets with (1) and (2)                                     46656
  multisets with (1), (2) and c = 0                              44712
  multisets with (1), (2) and c = 8                              1944
  multisets with 1078 bad signings                               1944
  multisets with |N'| = 8                                        46656
  multisets with |N5| = 8, as its structure says                 46656
  FAILURES of the added assertions: 0 []
seconds: 224
```

Built for Theorem C (`t12c.py famC`, `after-famC-51.out`; the generator lays the split at the first level or deeper and, on moduli with 25, the level i of (2) at 1 or 2):

```
== the kind x of the built family alone ((4,2,2,2,2) at 5; in 6 of 10 the class of four is P u P' and the eight are laid (4,2,2) one level deeper, the rest of the residues at random; in 4 of 10 the 3-split (8,2,2) is laid at random across it), about 3 in 10 with one residue redrawn; seed 51; multisets by modulus {45: 2453, 135: 4906, 225: 2453, 315: 2453, 675: 2453}
  (8,2,2) multisets with II' nonempty                            6918
  multisets                                                      14718
  multisets with exactly 154 beyond sum 0                        660
   (8, 2, 2)       13182   114 (114)    32 ( 32)   154 (154)   8
  (8,2,2): largest number met of signings of II \ F0 not bad at 3^j0: 2 (allowed 2)
  above 154: []
  FAILURES: 0 []
  -- the added statements (C), (N):
  multisets                                                      14718
  multisets with (1) and (2)                                     6917
  multisets with (1), (2) and c = 0                              6257
  multisets with (1), (2) and c = 8                              660
  multisets with 1076 bad signings                               37
  multisets with 1078 bad signings                               660
  multisets with |N'| = 0                                        1723
  multisets with |N'| = 8                                        12995
  multisets with |N5| = 8, as its structure says                 12995
  FAILURES of the added assertions: 0 []
seconds: 330
```

Built for Theorem C (a), so that c takes other values than 0 and 8 (`t12c.py famC2`, `after-famC2-55.out`; mode added to the program after the runs above, which met c = 0 and c = 8 only; no run of mine met c = 2, which exists: by the first referee's second look [36, 84, 153, 207, 243, 245, 245, 261, 280, 280, 294, 297] on Z_315 has (1), (2), c = 2 and 1054 bad signings):

```
== built for Theorem C (a): (1) at split level 1 and (2) forced; the eight with a random 3-tree below the split level; each pair with equal residues modulo the power of 3 in about 7 of 10; other primes a random tree or all elements equal; seed 55; multisets by modulus {135: 2692, 405: 1346, 675: 1346, 945: 1346}
  (8,2,2) multisets with II' nonempty                            6730
  multisets                                                      6730
  multisets with exactly 154 beyond sum 0                        437
   (8, 2, 2)        6730   114 (114)    32 ( 32)   154 (154)   8
  (8,2,2): largest number met of signings of II \ F0 not bad at 3^j0: 2 (allowed 2)
  above 154: []
  FAILURES: 0 []
  -- the added statements (C), (N):
  multisets                                                      6730
  multisets with (1) and (2)                                     6730
  multisets with (1), (2) and c = 0                              6217
  multisets with (1), (2) and c = 4                              35
  multisets with (1), (2) and c = 6                              41
  multisets with (1), (2) and c = 8                              437
  multisets with 1078 bad signings                               437
  multisets with |N'| = 8                                        6730
  multisets with |N5| = 8, as its structure says                 6730
  FAILURES of the added assertions: 0 []
seconds: 270
```

Built family and tree-shaped random, for the additions to Lemma N12 (`t12c.py randx`, `after-randx-52.out`):

```
== half built family (all its kinds), half tree-shaped random; seed 52; multisets by modulus {35: 952, 45: 952, 55: 952, 105: 952, 135: 952, 175: 952, 225: 952, 245: 952, 315: 952, 385: 952, 525: 952, 735: 952, 1225: 952}
  (8,2,2) multisets with II' nonempty                            584
  multisets                                                      12376
  multisets with exactly 154 beyond sum 0                        11
   (10, 1, 1)        454    90 ( 92)     0 (  0)    90 (100)   8
   (8, 2, 2)        1426   114 (114)    32 ( 32)   154 (154)   8
  (8,2,2): largest number met of signings of II \ F0 not bad at 3^j0: 2 (allowed 2)
  above 154: []
  FAILURES: 0 []
  -- the added statements (C), (N):
  multisets                                                      12376
  multisets with (1) and (2)                                     259
  multisets with (1), (2) and c = 0                              248
  multisets with (1), (2) and c = 8                              11
  multisets with 1076 bad signings                               2
  multisets with 1078 bad signings                               11
  multisets with |N'| = 0                                        9863
  multisets with |N'| = 4                                        495
  multisets with |N'| = 6                                        442
  multisets with |N'| = 8                                        1576
  multisets with |N5| = 4, as its structure says                 182
  multisets with |N5| = 6, as its structure says                 91
  multisets with |N5| = 8, as its structure says                 1576
  FAILURES of the added assertions: 0 []
seconds: 330
```

The row (10,1,1) with 92 and 100 asserted (`t12c.py row1011`, `after-row1011-54.out`; its line of the row shows the largest II \ F_0 met beside the 92 allowed, and the largest Bad \ F_0 met beside the 100):

```
== built for the row (10,1,1): an eleven-element multiset on Z_e (built heavy at 5, 7, 11 in 8 of 10, tree-shaped random otherwise), ten of its elements at 0 modulo 3, the eleventh at 1 modulo 3 and, in 8 of 10, a copy of it at 2 modulo 3 (otherwise a random residue modulo e); seed 54; multisets by modulus {105: 1099, 165: 1099, 231: 1099, 525: 1099, 1155: 2198}
  multisets                                                      6594
   (10, 1, 1)       6594    92 ( 92)     0 (  0)    96 (100)   8
  above 154: []
  FAILURES: 0 []
  -- the added statements (C), (N):
  multisets                                                      6594
  multisets with |N'| = 0                                        6572
  multisets with |N'| = 6                                        2
  multisets with |N'| = 8                                        20
  multisets with |N5| = 8, as its structure says                 20
  FAILURES of the added assertions: 0 []
seconds: 300
```

(8.11) with 92 asserted, and at most 20 signings bad at some 7^l·5^k under the structure ((5,1^6); 0) (`t12c.py r11b`, `after-r11b-53.out`; the second referee's multiset on Z_385 first): (The lines are printed in alphabetical order: "of these, with exactly 20 signings …" counts among the 43427 multisets with ((5,1^6); 0) at the live level of 7, not among those with |N| = 92; every one of the 43427 has exactly 20.)

```
the second referee's multiset [92, 149, 165, 168, 175, 266, 280, 320, 350, 360, 370] on Z_385: |N| = 92 of 2048
== r11b, seed 53: the multiset above; ALL multisets of eleven elements containing 0 on Z_5 and Z_7: 9009; then built heavy (2 of 3) and tree-shaped random (1 of 3); by modulus {35: 14250, 77: 7125, 105: 7125, 175: 7125, 245: 7125, 315: 7125, 385: 21375, 1155: 7125}
  multisets                                                      87385
  multisets with ((5,1^6); 0) at the live level of 7             43427
  multisets with |N| = 92                                        9526
  of these, with exactly 20 signings bad at some 7^l 5^k         43427
  largest met: {'N': 92, 'at 7^l 5^k': 20}
  FAILURES: 0 []
seconds: 300
```

**The second referee's larger "largest met" values** (its report, part 4; its searches climb on II \ F_0, III \ F_0 and Bad \ F_0, mine do not; I did not recount these multisets; "All are below their rows", in its words). Its lines:

- (10,2): III 76, Bad 84 on Z_405 at [0, 18, 27, 33, 36, 81, 99, 108, 114, 135, 198, 297].
- (6,6): III 56, Bad 64.
- (7,5): III 66.
- (8,3,1): II 72, Bad 72.
- (7,3,2): Bad 60.
- (5,5,2): Bad 54.
- (5,4,3): Bad 84 on Z_315 at [12, 55, 77, 109, 117, 137, 193, 207, 207, 222, 242, 256].

So the column "largest met" of my table above is not the largest known; the sentence "in the other rows it is not shown to be attained" stays as it is. By the first referee's report its annealing on the number of bad signings (992781 multisets by its table) visited all nineteen splits and met no multiset above 1078, and by the second referee's report its search aimed at 1080 (1315603 multisets) met 154 at most.


**Added after the referees' second looks** (`t12d.py`; exact as above; read by nobody). The four multisets of the two second looks (`t12d.py named2`, `last-named.out`), counted before the last replacements were made. The first referee's two multisets on Z_245 have everything that the cases (iii) and (iv) of "Exactness" named as they were worded at the second look, but their outside elements are not one subclass at the level of 7, and no signing outside F_0 is bad at 7^l·5^(i_1): the wording gave 4 where the count is 0. Its multiset on Z_315 has (1), (2) and c = 2. The second referee's multiset on Z_1155 has 98 bad signings outside F_0, 92 of them in II:

```
[35, 49, 57, 70, 98, 105, 140, 147, 175, 196, 197, 210] on Z_245 (the first referee's multiset against (iii) as it was worded): first live level of 5: i1 = 1; live level of 7: l = 2
    sizes of the full group at level 2 of 7: [4, 1, 1, 1, 1, 1, 1]
    elements outside it: [57, 197]
    the single elements congruent modulo 5^i1: True
    the outside elements one subclass at that level of 7 (congruent modulo 7^l): False
    the outside elements congruent modulo 5^i1: True
    T_4 with a single element a full group at level i1 of 5: True
    number of signings outside F0 bad at 7^l 5^i1 (|N7|): 0;  |N'| = 0;  bad signings: 924 of 4096
[0, 1, 8, 35, 50, 70, 105, 140, 175, 197, 204, 210] on Z_245 (the first referee's multiset against (iv) as it was worded): first live level of 5: i1 = 1; live level of 7: l = 2
    sizes of the full group at level 2 of 7: [1, 1, 1, 1, 1, 1, 1]
    elements outside it: [1, 8, 50, 197, 204]
    the single elements congruent modulo 5^i1: True
    the outside elements one subclass at that level of 7 (congruent modulo 7^l): False
    the outside elements congruent modulo 5^i1: False
    the five outside a full group at level i1 of 5: True
    number of signings outside F0 bad at 7^l 5^i1 (|N7|): 0;  |N'| = 0;  bad signings: 924 of 4096
[36, 84, 153, 207, 243, 245, 245, 261, 280, 280, 294, 297] on Z_315 (the first referee's multiset with c = 2): bad signings 1054 of 4096; 3-split (8, 2, 2) at level 1; (1) and (2): True; c = 2; 1046 + 4c = 1054
[165, 195, 255, 345, 483, 490, 672, 810, 819, 875, 960, 966] on Z_1155 (the second referee's multiset for the row (10,1,1)): 3-split (10, 1, 1) at level 1; |II \ F0| = 92, |III \ F0| = 0, |N'| = 6, |Bad \ F0| = 98; bad signings 1022 of 4096
assertions of t12test.py on the four multisets: FAILURES 0 []; of t12c.py: FAILURES 0 []
seconds: 0
```

Built for Remark A′ (`t12d.py row98`, `last-row98-61.out`). Asserted on every multiset of split (10,1,1): at most 98 bad signings outside F_0; at most 88 in II \ F_0 unless the ten with one of the two single elements have ((7,1,1,1,1); 0) at their first live level of 5; at most 6 in N′ when II \ F_0 has 90 or more; and all assertions of `t12test.py` (with 92 for the row) and of `t12c.py`:

```
== row98, seed 61: built for Remark A' (6 of 10: the eleven laid as in the second referee's multiset: (7,1,1,1,1) at 5, at 7 a class of five made of the four single elements of 5 and one element u of the seven, 11 all different, about 1 in 4 with one residue redrawn; 4 of 10: the family of the earlier run for the row); the ten at 0 modulo 3, u at 1 and, in 85 of 100, a copy of u at 2 modulo 3; multisets by modulus {105: 531, 165: 531, 525: 531, 1155: 1593}
  multisets                                                                3186
  multisets of split (10,1,1)                                              3186
  of these, with ((7,1,1,1,1); 0) at 5 for the ten and a single element    2527
  of these, with II = 92                                                   822
  of these, with exactly 98 beyond sum 0                                   624
  largest met: II \ F0 92 (allowed 92), N' 8, Bad \ F0 98 (Remark A' allows 98)
  FAILURES of Remark A': 0 []; of the assertions of t12test.py: 0 []; of t12c.py: 0 []
seconds: 270
```


## 4. What is used from the texts, and whether I read its proof

- **Q3** (`quarter/three/result.md`): read whole once, at reading speed, before starting. Used: (F1), (F2): statements
  only (the text takes them from its brief and from Lean; I have seen no proof of either). (F3): with its two-line
  proof. Proposition 3 with (R1), (R2): proof read; in the text as returned Lemma 9 (a) repeated its cases; since the
  second referee's proof of Lemma 9 (a) only its bound P(X) ≤ E3(m) is used, for five and for seven elements. E3(5), E3(7): as printed there, not
  recomputed by me. Remarks 3.2, 3.3: proofs read. Lemma P, Lemma G: proofs read (two lines each). Proposition 5: proof
  read once; I use only its two terms for seven elements (3/64, 1/64), which I recomputed by hand from its formula in
  my notes (the four structures of 5, the one of 7). Remark 6.1: proof read and followed step by step (Lemma R is that
  proof). β(6) = 11/32, β(8) = 39/128: proofs read once, not checked line by line. Both are needed exactly: with 3/8
  for six elements the row (6,4,2) would read 176, and the row (8,2,2) uses 8 = 256·(39/128 − 35/128) with no slack.
- **N1** (`nine/n1/result.final.md`): read whole once. Lemma T, Lemma 8, Lemma N and the proof of Theorem 5: proofs read
  with care, since my rows and Lemma N12 are built on their pattern; not checked against tests of my own beyond what
  part 3 says (the first case of Lemma T and, on a part of the multisets, the third case are asserted in my runs; N′
  of ten elements is not recounted by me). Lemmas 1 to 7 and Theorems 1 to 4: read once at reading speed, not checked
  line by line. Used from them: Lemma 2, Lemma 3 (a) (the numbers 11/256 and 3/256) and Theorem 1 (96 of 512), in
  Lemma 9 (b), that is in the row (9,3); Lemma 3 (a) enters also the rows (8,3,1), (7,3,2), (6,3,3), through (8.9),
  whose proof in N1 uses it (the second referee's correction: the text as returned said "in Lemma 9 (b) only");
  Lemma 3 (b) (of its numbers "33 unless", "9 unless" and 1 of 1024; its 39 and its 11 are not used, since the two heavy structures are counted directly; the text as returned used the 11) in (8.11) only, that is in the row (10,1,1); Lemma 5 is no
  longer used (it served my former proof of Lemma 9 (a)). Theorem 5 (β(10) = 73/256) is used in the row (10,2) only, and is needed
  there: Q3's own bound for ten elements (83/256, Remark 6.1) would give 2·80 + 4 + 8 = 172 for that row. N1's head says
  that its last replacements after the referees' second looks were read by no referee; I did not read the referees'
  reports.
- **What rests on this morning's results, and with how much room** (reworded after the two referees' reports, in
  their words where they give words). Every row rests on N1's Lemma T and on items of its Lemma 8. Of this morning's
  numbers the row (8,2,2) uses Lemma N alone, with no slack; like every row it rests on Lemma T, and on (8.2), (8.4).
  The row (6,4,2) (152, attained) uses (8.4), (8.6), (8.8), β(6) and Lemma N12 with a room of 2 signings; the row
  (4,4,4) uses (8.8). N1's Lemma 3 (a) enters the row (9,3) through Lemma 9 (b) and the rows (8,3,1), (7,3,2), (6,3,3)
  through (8.9). Room of the rows that use this morning's theorems on nine, ten and eleven elements: (9,3): 134 of
  154; (10,1,1): 100 (102 in the text as returned); (10,2): 92.
- **Programs:** `eng.py` read whole; my programs use its `redmat`, `divisors` and, as a cross-check, `values`. Of N1's
  programs I read `test10b.py`, `explore12.py`, `test_S.py` and the first 80 lines and two generator functions of
  `test9.py`; the helpers `signs`, `facs`, `info`, `split3`, `live_levels`, `crt_maker`, `tree_res`, `gen_struct`,
  `gen_cls` in my `t12lib.py` and `t12test.py` are copied from them (changed only to take the number of elements).
- **Not opened:** the second text of this morning (`nine/n2/`), section 25's text, `apart.md`, the first and second
  texts of section 17, every referee report, `eng2.py`, `check_mixed.py`, the other role's folder, any `expect` or
  `score` file. So nothing of them is used, and I cannot say whether a lemma of mine stands in one of them. (This is
  the state of the text as returned; the next item says what I have read since.)
- **Read after the two referees' reports, for the credits of part 5 and for the changes** (item added in the
  revision): the two reports, whole. In section 17's second text (`quarter/two/result.md`): lines 383 to 392, the
  paragraph with the multiset on Z_45 (the first referee names lines 387 to 389). In Q3 again: lines 272 to 276 and
  282 to 289 (the proof of Proposition 5: "half of them have last sign −v"; the sizes (2,2,2,2,2) and (4,2,2,2,2) with
  "all 2 or all −2 has share 2·(1/4)^5 = 2/1024"). In N2 (`nine/n2/result.final.md`): its lines 24 and 76 (Lemma 3 (c)
  and its proof), nothing else. In N1 again: lines 123 to 129 (Lemma 4) and line 704 (its part 7 on (7,5)). In section
  25's text (`kodd3/s/result.final.md`): lines 12 to 15 (Theorem 1 with (a), (b), (c)) and the search hits for
  "Theorem 1" and "v_d = v_1". In `apart/apart.md`: lines 19 to 26 (its "Given" and the points 1 to 4 of "What follows
  by counting"). In section 17's first text (`quarter/one/result.md`): lines 424 to 429 (the "four patterns"
  sentence). Of the referees' programs and outputs I opened nothing; the numbers of theirs that this text cites are
  taken from their reports. For the last replacements I read the two reports of the second looks
  (`../report-referee-t12a-2.md`, `../report-referee-t12b-2.md`), whole, and nothing else new.

## 5. Whose is what

- **The brief's (leads, unchecked there):** the road (Lemma T, Lemma 8 carried up to eleven elements, a Lemma N for
  twelve, a table by the nineteen 3-splits); the two multisets as its lower ends (recounted here: 1078 and 1076).
  (Corrected after the first referee's report:) the multiset on Z_45 is not the brief's own. By the account of section
  17's second text (`quarter/two/result.md`, lines 387 to 389) the search of that text's referee met it ("The
  referee's search met a larger share for m = 12"); that text prints 924, 392, 104, 128, 66, 64 signings bad at
  d = 1, 3, 5, 9, 15, 45, and my count by divisor is equal (part 3, `after-named.out`).
- **N1's:** Lemma T, Lemma 8, Lemma N, the form of the table and the way each row is argued (its Theorem 5); fact (γ);
  the argument "only one of the two mixed orders can occur" for two classes of five (its row (5,5)): my Lemma X for
  five and five elements is that argument restated, and (A), (B) are its sentences. Its part 7 already counts, for
  twelve elements, the two pieces 112 + 32 of the row (8,2,2) and 120 + 24 of the row (6,4,2) (it writes 56/2048 +
  16/2048 and "60 + 12"), says that 5/2048 is left for "what the divisors prime to 3 give, directly (N′(B)) and inside
  II (a signing of N′ of the ten elements of the eight and a pair)", that it bounded neither, and that the largest N′
  it met had 8 signings. Every row of Theorem A is argued in the way of the rows of N1's Theorem 5 and with its
  sentences: (10,2), (8,4) as its (8,2), (6,4); (8,2,2), (6,4,2), (4,4,4) as its (6,2,2), (4,4,2); (10,1,1), (9,2,1),
  (8,3,1), (7,4,1), (6,5,1) as its (8,1,1), (7,2,1), (6,3,1), (5,4,1); (7,3,2), (5,4,3) as its (5,3,2); (6,3,3) as its
  (4,3,3); (5,5,2) and (7,5) as its (5,5); (9,3) as its (7,3). The proof of Lemma N12 follows the proof of its Lemma N
  (the same two cases, more structures).
- **Q3's:** everything underneath: (F1) to (F3), Lemma P, Lemma G, Propositions 3 and 5, Remarks 3.2, 3.3, 6.1 and the
  method "a flat full group gives bad signings of smaller multisets". Lemma R is the proof of its Remark 6.1 read for
  any divisor. That nine equal signs are bad with sum ±9 for classes (3,3,3) is in its Remark 3.3. The cover and the
  shares of Lemma 7s are fact (α) of N1's Theorem 5 and Q3's Theorem 6. (Added after the first referee's report:)
  the count 8 for the structure ((4,2,2,2,2); 0), which Lemma N12 uses, is in Q3's proof of Proposition 5 ("all 2 or
  all −2 has share 2·(1/4)^5 = 2/1024"); fact (H) is Q3's sentence in that proof ("The set of bad signings of
  T ∪ {b_0} is closed under negation, so half of them have last sign −v"), which Q3 itself credits to the symmetry
  (F1) of `theorem-twice.md` §3.
- **N2's and section 25's (item added after the first referee's report).** Lemma R for nine elements and every
  divisor is N2's Lemma 3 (c) with its proof (`nine/n2/result.final.md`, lines 24 and 76), which I had not opened: it
  shows, for nine elements and every divisor d, that no signing is bad at d when the power of 5 in d is the second
  live level ("this is Remark 6.1 of the third text for nine elements"). By the first referee's report the first step
  of case (i) of Lemma N12 is an instance of section 25's Theorem 1 (b) for the prime 7; the referee read only that
  statement and writes that the credit to Q3's Lemma G is the right source; I had not used it, and have now read the
  statement.
- **Mine, as far as I know** (reworded after the two referees' reports. My own search was: Q3 and N1 for the words
  "±5", "sum ±1", "nine equal", "all nine"; the hits are other uses of these words (the sums ±3, ±5, ±7, ±11 of the
  four patterns; a sum ±1 beside an empty subclass) and the sentence of Q3's Remark 3.3 named above. The referees
  searched more, by words and not by whole readings, by their reports: the first "found Lemma N12, the step "at most
  2", Corollary B and Remark B′ in none of the texts named"; the second searched N2, section 17's first and second
  texts, section 25 and `apart.md` and "found no statement of Lemma 9, of Lemma X for seven and five, or of (8.11) in
  them"): Lemma N12, less the count 8 for ((4,2,2,2,2); 0), which is Q3's; in the row (8,2,2) the step "at most 2
  signings" from the uniqueness in Lemma N; (8.11) with 94 (the 92 and its proof are the second referee's); the
  statement of Lemma 9 and its part (b) (the proof of (a) as it now stands is the second referee's; mine was the list
  of cases); Lemma X for seven and five elements; the assembly of Theorem A (the nineteen numbers); Corollary B and
  Remark B′. In Lemma 7s (the second referee's correction, in its words): "the sum ∓1 for (2,2,1,1,1), ±5 for
  ((1,1,1,1,1); 2), and that the sum tells the kind for every multiset of seven elements"; "the sums ±1 and ±5", as
  the text as returned had it, was too wide: the sum ±5 for the structure ((3,1,1,1,1); 0) is the single pattern's
  sum and is earlier. It stands in N1's Lemma 4 ("on it the signs of B add up to 5v", under its hypothesis on the
  3-split), in section 25's Theorem 1 (c) (v_d = v_1 + Σ e_p·p), in `apart/apart.md` point 3 (the events of single
  primes have different totals ±p) and in the "four patterns" sentence of section 17's first text ("the sum of the
  signs is ±3, ±5, ±7, ±11"); I have read the four places (part 4, last item).
- **The referees' (added in the revision):** Theorem C, statement and argument, and the example with 1046 (the first
  referee); the sentence on N_5, N_7 without live levels and the remark that the proof of Lemma N12 gives exact
  numbers (the first referee; the paragraph "Exactness" is my writing-out); the proof of Lemma 9 (a), the 92 of (8.11)
  with its proof and its multiset on Z_385, the wordings on slack in parts 0 and 4, and the correction of the
  fourteen-element note (the second referee). From the second looks (added with the last replacements): the
  correction of the cases (iii) and (iv) of "Exactness" with the two multisets on Z_245, the narrower "Given" of
  Theorem C and the multiset on Z_315 with c = 2 (the first referee); Remark A′, that is the 98 for the row (10,1,1)
  with its argument and its multiset on Z_1155, and the three replacements on (8.11) and on the tests (the second
  referee).

## 6. What I am least sure of, in the order in which a referee should attack

1. **Lemma N12.** The lists of structures were made by hand (largest prime 7: the seven size lists and the placing of
   the outside elements; largest prime 5: (1a), (1b)). The row (8,2,2) uses its 8 with no slack. It is tested directly
   (N′, N_5, N_7 counted on every multiset of part 3; the structures met are listed there), but the family built for
   it follows my own proof, so a structure that I missed by hand could be missing from the family too; the tree-shaped
   random runs are the independent part.
2. **The row (8,2,2), the step "at most 2".** It needs Lemma N of N1 exactly as it stands (N′ of ten elements is empty
   or one signing with its negative), for the two multisets C_8 ∪ P and C_8 ∪ P′. If some ten-element multiset had
   four signings in N′ the row would read 156 or more. I did not recount N′ for ten elements; what is tested is the
   consequence (at most 2 further signings of II in every multiset of split (8,2,2) of part 3; each of the three kinds
   of N′ of N1's Lemma N was built on purpose for the two ten-element multisets).
3. **The rows with small slack:** (7,5) (152; Lemma X and the six products), (6,4,2) (152), (5,4,3) (148),
   (4,4,4) (138), (9,3) (134), (6,3,3) (134). In (7,5) the largest number met in the tests is far below the number of
   the proof, so that row is tested far from equality.
4. **Lemma X**, steps (C), (D): the order in which the primes are stepped down for seven elements, and that the sum
   tells the kind (Lemma 7s).
5. **Lemma 9 (b)**, which leans on three statements of N1. ((a) had a list of twelve cases, the split (6,3) the
   thinnest of them; it now has the second referee's one-line proof.)
6. **(8.11)**: it leans on N1's Lemma 3 (b) for every structure but two (the heavy one of 5 and, since the second
   referee's 92, the heavy one of 7).
7. **The tests of twelve elements:** exhaustive only on Z_9 and on Z_15 (where III is empty and 7 does not occur);
   everything with III beyond Z_9, with 7 or 11, or with deeper levels of 5 is tested by random and built multisets
   only; uniformly random multisets rarely have the structures that matter.
8. The "Given" statements themselves: I checked none of them line by line.
9. **(Added in the revision; brought up to date after the second looks.) What was added after the first reports:**
   Theorem C as I wrote
   the referee's argument out (its step "III \ F_0 has exactly 4c signings" uses (F1) in both directions for the three
   classes); the paragraph "Exactness" of Lemma N12, whose values of |N_7| by structure no program of mine asserts (the first referee's second look asserted them, after correcting (iii) and (iv));
   the proof of (8.11) with 92. These have now been read by the two referees at their second looks, each for its part
   (part 0): Theorem C and (8.11) with 92 hold as written, by their reports; in "Exactness" the first referee found
   (iii) and (iv) wrong as worded, and they are corrected by its replacements. What has been read by nobody: the last
   replacements, made after those looks (the last item of part 8), and among them Remark A′ with its proof, which
   rests on the statement of Lemma N12.

## 7. What I tried that failed, what is not done, slips of process

- **First count of the row (8,2,2): 156.** With "at most 2 of 1024 signings of C_8 ∪ P, then σ(P′) = σ(P) in at most 2
  of 4 ways" the piece inside II came to 4 and the row to 156. The second pair gives the same condition on C_8 ∪ P′,
  and with the uniqueness in Lemma N this fixes ε on P′: 2, and 154.
- **The row (7,5) by products alone** comes to 60 + 40 + 36 + 12 + 16 + 16 + 8 = 188; Lemma X removes the 36. That
  (7,5) "would need more than the product bound" is N1's own remark (its part 7); credited here after the second
  referee's report.
- **Not done:** which multisets have 1078 was not done in the text as returned (Corollary B and Remark B′ gave
  necessary conditions only); the first referee's report answers it, and its answer is Theorem C. Still not done:
  whether the numbers of the other
  rows are attained (part 3 shows what was met); no search of my own for multisets above 1078 beyond the test runs
  (the referees' searches are named at the end of part 3).
- **Fourteen elements (what the method gives; my arithmetic, nothing proved; one multiset counted, see the end of the item).** There are 24 splits.
  The method needs: N′ for twelve elements (Lemma N12: at most 8, but no longer unique up to sign, so the step "at most
  2" of the row (8,2,2) is lost for (10,2,2)); N for thirteen elements (a second live level of 5 can carry signings
  there) and a Lemma N for fourteen (new structures: two full groups of 7; (6,2,2,2,2) and (4,4,2,2,2) at 5, which
  alone give 30 and 32 signings outside F_0 by the count of (1a)); β(12) (now 539/2048) for the row (12,2); and bounds
  for thirteen elements by sum. Counted as in Theorem A, of 16384: the row (10,2,2) starts at 2·210 + 4·40 = 580 (three
  equal sums ±2; the pairs opposite and the ten bad outside its F_0), before N′ and the piece inside II; the row
  (6,6,2) comes to 2·15·15 = 450 in II and, by products, 2·(2·20·2 + 2·2) = 168 in III, together 618 (the text as
  returned had 2·(2·20·2 + 2) = 164 and 614; corrected after the second referee's report: this is twice the count of
  the row (6,6), and halving the pairs of two "others" is not justified, since their sums can be ±6 and ±2), although on Z_9
  two classes (2,2,2), (2,2,2) and a pair give at most 450 + 68 by my count: the product over classes is too coarse there (a
  signing of sum 0 of one class is counted even when it is not bad at the common divisor). So for fourteen the rows
  with two classes of even size need the common divisor to be followed, as Lemma X does for odd classes. One count was made for
  fourteen elements (`t14ex.py`, `fourteen.out`; the first multiset recounted by a second path, `t14re.py`,
  `fourteen-recount.out`; the lines stand at the end of this part): the brief's ten-element multiset A on Z_45, put
  into the class 0 modulo 3 as 3A, with two pairs of equal elements in the classes 1 and 2 modulo 3, both pairs in one
  class modulo 5 (3-split (10,2,2); classes (6,2,2,2,2) modulo 5), on Z_135. Its count is a lower bound for β(14) and
  nothing more. Q3 prints 0.2449 as the largest share that its searches met for fourteen elements; I know no other
  value (I opened none of the other texts, and searched nothing). I stopped here, as the brief says.
- **Slips of process (mine).** (1) One bare call of the Python interpreter, with an empty program on standard input (a
  mistyped command that was meant to be an edit; it computed nothing); the rule is the cap script. (2) The first trial
  of `t12test.py` asserted a statement that is false as I had worded it ("no signing outside F_0 is bad at a divisor
  prime to 3 that 11 divides": false when all of B lies in one class modulo 11, because then bad at 5 and bad at 55 are
  the same); 37 "failures" of that assertion, none of any other, are in `trial-fam-with-a-wrong-assertion.out`; the
  assertion was removed (the claim of Lemma N12 is N′ = N_5 ∪ N_7, which is asserted). Everything else ran through the
  cap script, at most three processes at a time, each under fifteen minutes; I wrote only in my folder; nothing is left
  running (checked by command at the end: no process of mine; three Python processes of another instance of this account, `rtest.v1.py`, were running then, and I ended none).

**The counts for fourteen elements** (the lines of `fourteen-recount.out`, then of `fourteen.out`):

```
3-split ((10, 2, 2), 1) ; first live level of 5: [(1, [[2, 2, 2, 2, 6]])]
bad at d and outside "sum 0", by divisor d: 1: 0, 3: 420, 5: 30, 9: 120, 15: 44, 27: 32, 45: 0, 135: 0
SUMMARY: the multiset [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110] of fourteen elements on Z_135 has 4038 bad signings of 16384 (2019/8192; 606 beyond the 3432 whose signs add up to 0); eng.values gives 4038: equal
A on Z_45: bad 292 of 1024
r = 0: B = [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 87, 108, 110, 110] on Z_135: bad signings 4038 of 16384; beyond the 3432 of sum 0: 606; share 0.24646
r = 1: B = [1, 1, 9, 12, 18, 36, 45, 54, 56, 56, 60, 66, 87, 108] on Z_135: bad signings 4038 of 16384; beyond the 3432 of sum 0: 606; share 0.24646
r = 2: B = [2, 2, 9, 12, 18, 36, 45, 54, 60, 66, 82, 82, 87, 108] on Z_135: bad signings 4038 of 16384; beyond the 3432 of sum 0: 606; share 0.24646
r = 3: B = [9, 12, 18, 28, 28, 36, 45, 54, 60, 66, 83, 83, 87, 108] on Z_135: bad signings 4038 of 16384; beyond the 3432 of sum 0: 606; share 0.24646
r = 4: B = [9, 12, 18, 29, 29, 36, 45, 54, 60, 66, 87, 108, 109, 109] on Z_135: bad signings 4038 of 16384; beyond the 3432 of sum 0: 606; share 0.24646
pairs at 0 and 1 modulo 5: B = [9, 12, 18, 36, 45, 54, 55, 55, 56, 56, 60, 66, 87, 108] on Z_135: bad signings 4036 of 16384; beyond sum 0: 604
pairs at 2 and 3 modulo 5: B = [9, 12, 18, 36, 45, 54, 60, 66, 82, 82, 83, 83, 87, 108] on Z_135: bad signings 4036 of 16384; beyond sum 0: 604
pairs at 3 and 4 modulo 5: B = [9, 12, 18, 28, 28, 29, 29, 36, 45, 54, 60, 66, 87, 108] on Z_135: bad signings 4036 of 16384; beyond sum 0: 604
pairs at 0 and 3 modulo 5: B = [9, 12, 18, 36, 45, 54, 55, 55, 60, 66, 83, 83, 87, 108] on Z_135: bad signings 4036 of 16384; beyond sum 0: 604
```

**Files** (all in `twelve/t12/`): programs `t12lib.py`, `t12test.py`, `t12small.py`, `t12ex.py`, `t12ex15.py`, `t12y.py`, `t14ex.py`, `t14re.py`, `mkpart3.py`, `assemble.py` and the small edit scripts `fix5.py`, `fix6.py`, `fix7.py`, `addb.py`, `addy.py`, `addz.py`, `edit15.py`, `fix8.py`, `fix9.py`, `fix10.py`; outputs `twelve-*.out`, `small-*.out`, `examples.out`, `fourteen.out`, `fourteen-recount.out`, the trial outputs `trial-*.out` (three of 25 seconds, one of them with the wrong assertion named in part 7, and one of 15 seconds for the kind y); the pieces `part0.md`, `part1.md`, `part2.md`, `part3.md`, `part4567.md`; `result.md` (this text).

## 8. Changes after the two referees' reports (read by the two referees at their second looks, each for its part), and the last replacements after those looks (read by nobody)

The reports are `../report-referee-t12a.md` (the row (8,2,2) with Lemma R, Lemma N12, Corollary B, Remark B′: "the first
referee") and `../report-referee-t12b.md` (the eighteen other rows with Lemmas 7s, 9, X and (8.11): "the second
referee"). The text as they read it is `result.as-returned.md`; this revision was made from it by one program
(`revise.py`), which checks that the old words of each replacement stand exactly once and records every replacement
in `revision-log.txt`. Of Theorem A's table only the row (10,1,1) changed (94 and 102 to 92 and 100); β(12) and every
other number of the text as returned stand, except the two numbers of the fourteen-element note named below. No
statement lost content; what was added is marked where it stands.

*First report, required changes.*
1. Corollary B: "III \ F_0 has exactly 32 signings" is a condition of its own; the heading no longer says "not claimed
   sufficient" but that the conditions as listed were not sufficient; the last sentence reads "every multiset …
   without 1078 … at most 1076", with the two multisets that attain 1076. The referee's "if and only if" and its
   formula 1046 + 4c are taken, as a statement of its own: **Theorem C** (part 1), with the referee's argument written
   out and checked by me line by line (part 2) and a test of mine (`t12c.py`; part 3, at its end; the referee's
   multiset with 1046 first). §0, part 5 and part 7 ("Not done") say so.
2. Lemma N12, "Given": (8.7) taken out; (8.2) marked in the proof where it is used.
3. Lemma N12, statement: the referee's sentence on N_5 and N_7 without live levels, in its words; and the two things
   that the proof gives (no signing outside F_0 is bad at 7^l alone; the numbers are exact, so |N′(B)| is 0, 4, 6 or
   8), with a paragraph "Exactness" at the end of the proof and a test (`t12c.py`).
4. Part 4, "Slack": reworded in the referee's words (in one item with the second referee's change 1).
5. Credits, part 5: the multiset on Z_45 (found by the search of the referee of section 17's second text, by that
   text's account); the count 8 of ((4,2,2,2,2); 0) and fact (H) (Q3's proof of Proposition 5); Lemma R for nine
   elements (N2's Lemma 3 (c)); the referee's remark on section 25's Theorem 1 (b). What I read for it: part 4, last
   item. With it: §0, Theorem A and a heading of part 3 called the multiset on Z_45 "the brief's" or "of the brief";
   they now say "that the brief gives".

*Second report.*
1. (Required.) Parts 0 and 4 say what is used with no slack, in the referee's words; part 4 no longer says that N1's
   Lemma 3 (a) is used "in Lemma 9 (b) only".
2. (Required.) Credits, part 5, "Mine": the sums of Lemma 7s (what is earlier, what is the text's), with the four
   places read; in part 7 the remark on (7,5) is credited to N1.
3. (Offered; taken.) Lemma 9 (a): the referee's one-line proof replaces my list of twelve cases. I checked it: (F1)
   at x = 1 gives three equal subclass sums in every class modulo 3^(i−1), so the sum of each such class, and of the
   whole, is divisible by 3. Lemma 9's "Given" and the list of "Given" in part 1 are corrected (the proof of
   Proposition 3, E3(4) = 0 and N1's Lemma 5 are no longer used). The former proof is kept out of the text; it stands
   in `result.as-returned.md`.
4. (Offered; taken.) (8.11) reads 92, with the referee's proof written out (part 2) and a test (`t12c.py r11b`, the
   referee's multiset on Z_385 first). The row (10,1,1) of Theorem A then reads 92 and 100 (it read 94 and 102), and
   its line in the proof says 46 for each w. No other row is changed. The fifteen runs of part 3 asserted 94 and 102
   for that row; a new run asserts 92 and 100 (`t12c.py row1011`).
5. (Required.) Part 7, fourteen elements, the row (6,6,2): 164 and 614 are corrected to 168 and 618.
6. (Offered; taken.) Part 3 cites the referee's larger "largest met" values, as the referee's and in its lines.

*Asked by the author of the brief.* §0 says what readings the text has had. As at the second looks it said: two
referees, one look each, each with its part and its verdict in its own words, and that the changes after their reports
had been read by nobody. It now says what the second looks found (the last item of this part).

*Not accepted:* nothing.

*Found by me while doing this, and changed.* (a) Part 6, item 6 said that (8.11) leans on N1's Lemma 3 (b) "for every
structure but one"; with the new proof it is two. (b) Part 4 said that N1's Lemma 5 is used; it no longer is. Both
follow from changes that the reports asked for or offered. I found nothing else wrong.

*Process of the revision* (about 19 minutes). New programs: `t12c.py` (the tests named above; outputs
`after-*.out`) and `revise.py`. Everything ran through the cap script, at most three processes of mine at a time, each
under fifteen minutes. I wrote only in my folder; `result.as-returned.md` is untouched. I did not open the folders
and files that the message asking for this revision forbids; a listing of the folder `twelve/` showed me names of
files that begin with `expect` and `score`, and I opened none of them. Nothing of mine is left running (checked by
command at the end).

**Files added in the revision:** `t12c.py`, `revise.py`, `revision-log.txt`, `after-named.out`, `after-ex45.out`,
`after-famC-51.out`, `after-famC2-55.out`, `after-randx-52.out`, `after-row1011-54.out`, `after-r11b-53.out`, and the small
edit script `addc2.py`; `result.as-returned.md` is the
text as the referees read it.

*Last replacements, after the referees' second looks (`../report-referee-t12a-2.md`, `../report-referee-t12b-2.md`);
read by nobody.* Made by one program (`revise2.py`) from the text as at the second looks
(`result.as-at-second-look.md`). It takes the referees' Old and New words from their reports, checks that each Old
stands exactly once (matched across line breaks) and records every replacement in `revision2-log.txt`; the changes are
in `result.changes-after-second-looks.diff`.
- The first referee's replacements 1 to 3, word for word. 1 and 2: in the paragraph "Exactness" of Lemma N12 the cases
  (iii) and (iv) now name the condition that the outside elements are one subclass at level l of 7; as worded at the
  second look they gave 4 where the count is 0. Before making them I counted the referee's two multisets on Z_245 with
  a program of mine; they show what the report says (part 3, at its end). 3: the "Given" of Theorem C (its (a) and the
  "if" of (b) rest on the row (8,2,2) alone; the "only if" on all nineteen rows).
- Its offered replacements 4 and 5: taken, word for word. 4: the value c = 2 exists (its multiset on Z_315; counted by
  me too, part 3 at its end). 5: part 6, item 9 says that its second look asserted the values of |N_7| by structure.
- The second referee's replacements 1 to 3, word for word. 1: part 4, which numbers of N1's Lemma 3 (b) are used.
  2: §0 "Tests", what the earlier runs asserted for the row (10,1,1) and for (8.11). 3: part 3, a sentence on how to
  read the lines of `after-r11b-53.out`.
- Its observation that the row (10,1,1) is in truth at most 98 (offered): taken, as **Remark A′** (part 1), with the
  referee's argument written out (part 2), its multiset on Z_1155 counted by me and a run of mine with 98 asserted
  (`t12d.py row98`; part 3, at its end). The row of the table and the number 100 of Theorem A stay as they are. Read by
  nobody; it rests on the statement of Lemma N12, which is the first referee's part.
- The sentences on the readings are brought up to date: the line under the title; §0 "Status"; the heading of
  Theorem C; part 6, item 9; the heading of this part and its item "Asked by the author of the brief". §0 "Tests" has
  one sentence more, part 3 the counts named above, part 4 what I read for this, part 5 whose the new things are.

Nothing else was changed.

*Process of the last replacements.* New programs: `t12d.py` and `revise2.py`. Everything ran through the cap script,
one process of mine at a time, each under fifteen minutes. I wrote only in my folder;
`result.as-returned.md` and `result.as-at-second-look.md` are untouched. Nothing of mine is left running (checked by
command at the end).

**Files added with the last replacements:** `t12d.py`, `revise2.py`, `revision2-log.txt`, `last-named.out`,
`last-row98-61.out`, `trial-row98.out` (a trial of `t12d.py row98`), `result.changes-after-second-looks.diff`,
`result.final.sha256`; `result.as-at-second-look.md` is the text as the referees read it at their second looks.
