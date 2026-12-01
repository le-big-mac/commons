"""After the reports: the required changes in part1.md and part2.md, each an exact replacement that must be found once,
and the statements and proofs added after the reports appended (part1add.md, part2add.md)."""
def rep(txt, old, new, name):
    assert txt.count(old) == 1, (name, txt.count(old))
    return txt.replace(old, new)

p1 = open('part1.md', encoding='utf-8').read()
p2 = open('part2.md', encoding='utf-8').read()
p1 = rep(p1, 'Theorem A18 with the three columns of its table (E, "II other", III; for the rows marked † the second numbers).',
 'Theorem A18 with the three columns of its table (E, "II other", III; for the rows marked † the second numbers). Of these, the numbers of the rows (15,3), (10,6,2), (8,8,2) (8316, 8412, 8178 below) rest on T18\'s Lemmas L153 (a), P106, P88, which were added to T18 after its reports (its third referee\'s) and were each read as new by one other referee ("holds"), and the 1344 of the row (8,6,4) rests on T16\'s Lemma P86; without the three lemmas of T18 those rows read 9038, 9228, 8914 (named here after the second referee\'s report, its change 2).', 'p1-1')
p1 = rep(p1, 'Proposition 1 with its second sentence "for every multiset with a 3-split (m,2,2)".',
 'Proposition 1 with its second sentence "for every multiset with a 3-split (m,2,2)" (a parenthesis added to R14a after its second referee\'s report, which stood at that referee\'s second look).', 'p1-2')
p1 = rep(p1, 'a full group of U at a level k > i lies inside one U_t, and each U_t holds at most one.',
 'a full group of U at a level k > i lies inside one U_t, and each U_t holds at most one, over all the levels above i.', 'p1-3')
p1 = rep(p1, '(R14a\'s Lemma W has 580 for the set that it bounds; 596 is enough here and needs no injectivity.)',
 '(R14a\'s Lemma W has 580 for the set that it bounds; 596 is enough here and needs no injectivity. By the second referee, its change 5, the count 420 + 16 + 160 of the row (10,2,2) in the proof is T14\'s own: the numbers 436 and 160 that T14\'s table has in brackets in that row.)', 'p1-4')
p1 = rep(p1, '*Given: Lemma T, the fact on two elements, Theorem A18\'s three columns (read by `rows1418.py`), Lemma 666, Lemma E666 (1), Fact Z14, Lemma Y14.*',
 '*Given: Lemma T, the fact on two elements, Theorem A18\'s three columns (read by `rows1418.py`), and through them T18\'s Lemmas L153 (a), P106, P88 (the rows (15,3), (10,6,2), (8,8,2)) and T16\'s Lemma P86 (the 1344 of the row (8,6,4)), with the standing said under "Given" above; Lemma 666, Lemma E666 (1), Fact Z14, Lemma Y14.* (Without the three lemmas of T18 the numbers 8604 and 172 and the "8412 outside the four rows" fail for a class of eighteen with those three 3-splits.)', 'p1-5')
p1 = rep(p1, '*Given: Proposition 1, Lemma I22, Fact K20, Lemma F22, R16b\'s Lemma E20 (|E| ≤ 128 for twenty elements); the arithmetic of `tables22.py`.*',
 '*Given: Proposition 1, Lemma I22, Fact K20, Lemma F22, (F1) with x = 1 (in (I) and (II)), R16b\'s Lemma E20 (|E| ≤ 128 for twenty elements); the arithmetic of `tables22.py`.*', 'p1-6')
p1 = rep(p1, 'and |S| ≤ |N′(A)| = |Pure_i(A) \\ F_0(A)| + |E(A)|.\n', 'and |S| ≤ |N′(A)| = |Pure_i(A) \\ F_0(A)| + |E(A)|; likewise for A′.\n', 'p1-7')
p1 = rep(p1, '*Given: Lemma T, Lemma G (i), (F2), Fact E, Fact E14, (8.8), Lemma Y14, Lemma W22, Lemma F22, Lemma S22.*',
 '*Given: Lemma T, Lemma G (i), (F2), Fact E, Fact E14, (8.8), Lemma Y14, Lemma W22 (and through it, in (a) and (c), T18\'s Lemmas L153 (a), P106, P88 and T16\'s Lemma P86), Lemma F22, Lemma S22.*', 'p1-8')
p1 = rep(p1, 'and |Z(C)| ≤ 8432, 8400, 8402, 8398.\n',
 'and |Z(C)| ≤ 8432, 8400, 8402, 8398. (The proof uses less than (ν): N′(U) = E(U) for two of the three unions in the row (6,6,6), for the two unions with the class of four in (8,6,4), and for one union, of the class of ten or of fourteen with one small class, in (10,4,4) and (14,2,2): the second referee\'s change 6.)\n', 'p1-9')
p1 = rep(p1, 'N22\'s Lemma N22 (a), (b), and for one sentence of (iv) the last line of its Lemma C22;',
 'N22\'s Lemma N22 (a), (b), and for one sentence of (iv) the last line of its Lemma C22; in (ii), through Lemma W22 and Lemma H22 (a), T18\'s Lemmas L153 (a), P106, P88 and T16\'s Lemma P86;', 'p1-10')
p1 = rep(p1, '(C is then one full group (4,4,4,4,2) at that level of 5, and |Y(C)| ≤ 8 by T18\'s Lemma E666 (2)), which occurs (part 3).',
 '(C is then one full group (4,4,4,4,2) at that level of 5, and |Y(C)| ≤ 8 by T18\'s Lemma E666 (2)), which occurs: the eleven pairs [56905, 25965, 19496, 81962, 79112, 84641, 49103, 52220, 55094, 91979, 18203] on Z_93555 (the second referee\'s) have 130636 = 87516 + 1154 + 33760 + 8206, 836068 in all, by its count and by mine (part 3).', 'p1-11')
p1 = rep(p1, 'and if no level of 5 is live for B: then N′(B) = E(B), at most 514 signings,',
 'and if no level of 5 is live for B: then N′(B) = E(B) (a sentence of N22\'s Lemma N22 (e)), at most 514 signings,', 'p1-12')
p1 = rep(p1, 'by Remark U; |S| ≤ 2·1906 otherwise)', 'by Remark U; |S| ≤ 2·1904 if A is one full group (10,4,2,2,2) or (12,2,2,2,2) at a level of 5; |S| ≤ 2·1906 otherwise)', 'p1-13')
p1 = rep(p1, '(ν_s = 7522, 7134, 7242, 7144, N22 (b)).', '(ν_s = 7522, 7134, 7242, 7144, N22 (b); N22 (b) has 7128 for (14,2,2,2,2) given R14a\'s Fact E16, which this text is given: so 3126 for the 3110).', 'p1-14a')
p1 = rep(p1, '(no text has one)', '(no text had one when this was written; the text on twenty elements of this round has: Theorem R22-U)', 'p1-14b')
p1 = rep(p1, 'and those A are treated apart (T20\'s Remark R1 (i): |N′(A)| ≤ 2048 for them; 2178 always).',
 '(T20\'s Remark R1 (i): |N′(A)| ≤ 2048 for them; 2178 always) and |N′(B)| ≤ 7386 for the B, not heavy, for which both A and A′ are one full group (4,4,4,4,4) at a level of 5. (The last clause was added after the second referee\'s report, its change 1; as returned: "and those A are treated apart", which is not sufficient as worded: for such B, Lemma I22 with Remark U gives |S| ≤ 2180, and (H) then needs |N′(B)| ≤ 10254 − 688 − 2180 = 7386, which X + ξ ≤ 7518 does not give.)', 'p1-14c')
p1 = rep(p1, 'Lemma 666\'s sentence on 1248; R16b\'s Lemma E20 (7);', 'Lemma 666\'s sentence on 1248; for (4), through Lemma W22 and Lemma H22 (a), T18\'s Lemmas L153 (a), P106, P88 and T16\'s Lemma P86; R16b\'s Lemma E20 (7);', 'p1-15')
p1 = p1.rstrip('\n') + '\n' + open('part1add.md', encoding='utf-8').read()
p2 = rep(p2, 'a full group has at least five elements, and U_t has at most eight: at most one full group in each U_t.',
 'a full group has at least five elements, and U_t has at most eight: at most one full group in each U_t at each level. And at most one over all the levels above i (added after the first referee\'s report, its change 1, in its words): for k < k′ a full group at level k′ lies in one class modulo 5^k, so inside one subclass of the group at level k (then that subclass has five elements, nine in all) or outside it (ten in all).', 'p2-1')
p2 = rep(p2, 'bad at m: |V| = 1 and |V| = 3 are impossible ((8.3)), so |V| = 2 with opposite signs ((8.2)).',
 'bad at m: |V| = 1 is impossible (Q3\'s fact on one element: Lemma G (iii)) and |V| = 3 is impossible ((8.3)), so |V| = 2 with opposite signs ((8.2)).', 'p2-2')
p2 = p2.rstrip('\n') + '\n' + open('part2add.md', encoding='utf-8').read()
open('part1.md', 'w', encoding='utf-8').write(p1)
open('part2.md', 'w', encoding='utf-8').write(p2)
print('part1.md and part2.md revised: 17 + 2 replacements, two blocks appended')
