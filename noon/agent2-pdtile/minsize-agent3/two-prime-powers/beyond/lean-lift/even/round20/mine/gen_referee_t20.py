"""agent3, 30 November 2026.  Writes the three referees' briefs for the text of role T20 from mine/referee-t20-template.md,
with the list of what is known taken word for word from the authors' brief (brief-twenty-COMMON.md)."""
R = '/home/agent3/lean/lift-check/even/round20/'
tpl = open(R + 'mine/referee-t20-template.md').read()
brief = open(R + 'brief-twenty-COMMON.md').read()
a = brief.index("- **Section 17's three texts**"); b = brief.index('## Three roles')
known = brief[a:b].rstrip()
assert known.count('\n- **') >= 5 and '219190' in known
PARTS = {
 'a': dict(folder='referee-t20a',
   part="the twenty elements at divisors prime to 3: Tool 2′, Lemma A15, Fact E14, Lemma L7′, Lemma C20 ((5), (7), (11), (13), (17), and N_19 = ∅) and Lemma N20 ((a), (b), (c); 2178, \"attained\" and \"exactly if\"), with their proofs.",
   others="the row lemmas; the Rules and the table",
   above="""1. **Lemma N20 (b)**: the case k > i (the set T(B, i): that a signing bad at 5^k·e″ with k > i restricts to a signing of N on each class modulo 5^i), the case k = i with Fact E and Fact E14, the set T″, and the numbers 2048, 1928, 1920, 1808, 1904, 1842.
2. **Lemma C20 (5)**: "two levels of 5 force even classes and a class of ten or twelve" (its steps (α) to (γ)); the seven heavy structures and "more than 1024 only for them"; the numbers 2050, 1920, 1800, 1792, 1680, 1680, 1584 and "exact".
3. **Lemma N20 (a)**: at most 128 signings outside "sum 0" at divisors prime to 15; the kinds 11 and 13 (20 and 6) and what they exclude (a class of at least nine elements modulo 7^l; the argument for ((6,3,3,1^8); 0)); the numbers n(9), n(10), ω(8), ω(9) for the powers of 7.
4. **Lemma L7′** (new for twenty: "only the first live level of 7") and **Fact E14**.
5. **Lemma C20 (7)**: 932 and 306, with n(13) = 1733, n(14) = 462, ω(12) = 932, ω(13) = 252 and the list for the full groups without a single element (its cases r = 5, 7, 8); (11) 92; (13) 26; (17) 2; N_19 = ∅, for which the text has no test.
6. **Lemma A15** and **every number n(r), ω(u)** of the two tools, each at its source and as it stands there.
7. Lemma N20 (c)'s 2076 is a plain sum and crude by the text's own word (the largest value it met outside the heavy groups is 1152). The rows of the table do not need it sharper, but a text on the row (16,2,2) may: under E, say what you can PROVE for the largest |N′(B)| of a multiset that is not one full group (4,4,4,4,4) at a level of 5.""",
   tests="multisets of twenty elements on moduli prime to 3 with every structure at 5 (one level and two; the seven heavy structures; the structures just below them, ((4,4,4,4,2); 2) and its like; a heavy group whose large class has a structure at a deeper level of 5), at 7 (full groups with and without a single element; two full groups; two live levels), at 11, 13, 17 and 19, with |N′| held against 2178 and against the number that Lemma N20 gives for the structure; where it is feasible, ALL multisets of a small modulus up to symmetry (Z_25, Z_35) and not a random sample."),
 'b': dict(folder='referee-t20b',
   part="the row lemmas: Lemma L173 ((i) and (ii)), Lemma L155, Lemma P108, Lemma P126, Lemma P866, and the uses of T18's Lemmas P106 and P88 for the rows (10,6,4) and (8,8,4) in the proof of Theorem A20; with their proofs and with every statement of an earlier text that they take as Given.",
   others="the twenty elements at divisors prime to 3 (Lemma N20); the Rules and the table",
   above="""1. **Lemma L155** (the row (15,5); without it the row is open): the case list (the class of five by its 3-split and the kinds (N), (II), (III); the class of fifteen; the order of the two split levels); the two column maxima 2796 and 2520, which the text takes from a PROOF of T15 (find them there: do they bound what the lemma takes them to bound, and for which multisets of fifteen elements?); 24428.
2. **Lemma P108** (the row (10,8,2)): the bounds (|O_K|, M_K) by 3-split that it takes from T16's Lemma S8 (read Lemma S8 as it stands: does it say this?); N1's Theorem 5 "with the numbers by 3-split" (the author did not open N1: open it); the three cases; 3504.
3. **Lemma P126** (the row (12,6,2)): T18's Lemma K6 as it stands; |O_C| ≤ 88, 56, 92 for two classes; m_C ≤ 312; 3704.
4. **Lemma P866** (the row (8,6,6), which stays open): the expression, what "z_t if j_t ≤ j*" needs, and its largest value 5120 (recompute it over all orders of the three levels, ties included).
5. **Lemma L173** (the row (17,3)): (i) for seventeen elements with 3-split (15,1,1) (4584); (ii) the count b + 2o; T17's Theorem 1 with "15344 if the 3-split is not (15,1,1)" as it stands there.
6. **The rows (10,6,4) and (8,8,4)**: "the class of four has sum 0 under a bad signing", and Lemmas P106 and P88 (976, 816) as they stand in T18's final text, with their standing there.
7. Under E: five rows are open, (12,4,4) by 438 and (8,8,4) by 416; the author's part 7 has a lead for them (a bound for S′ and N′ together, with its two short runs). At eighteen a referee of the table closed three rows by short arguments of its own. Can you close one, or give a better proved number for one? Leave (16,2,2) aside: two other texts are about it.""",
   tests="pairs and triples of classes (ten and eight; twelve and six; eight, six and six; seventeen and three; fifteen and five) BUILT so that signings of III exist (random classes meet almost none: the text's own tests say so), on moduli 3^k·5·7 with k up to 5, with the number of the pairs or triples held against the lemma's number; and whole multisets of twenty elements with these first splits, with |III \\ F_0| held against the lemma's number."),
 'c': dict(folder='referee-t20c',
   part="the Rules (R0) to (R6) for twenty elements with their proofs, Theorem A20 (all 44 rows), Corollary B20 and Remark O; and every number that the table takes as Given, at its source.",
   others="the twenty elements at divisors prime to 3 (Lemma N20); the row lemmas",
   above="""1. **Recompute all 44 rows** from the Rules with a program of your own, written from the Rules' text; and **every number of the "Given" of Theorem A20** (O(r) for r up to 18, NP(r), NU(r), os(r)) at its source, as it stands there: the author did not open N1, T12, T13 or T14 and read no proof of T15, T16, T17 or T19.
2. **(R4)**: "II \\ F_0 lies in E ∪ S′", |E| as an equality and E ⊂ II (with (F1)); the bound for |S′| with t_X and u_X. (R2), (R3) and (R6) as they are written for twenty: does any step use the number of elements?
3. **The row (14,4,2)**, which closes with 48 to spare, and the closed rows that are nearest to the bound among those with odd classes ((17,3), (7,7,6), (13,7)): each piece.
4. **(R5) and the II part of (R6)**: by the text's own word "probed by no multiset of mine". Build multisets with a class of odd size in which II is not empty, and hold them against the columns.
5. **β(18)**: the text says that β(18) = 14401/65536 (which rests on four texts and one line of mine) enters as O(18) = 8984 in the row (18,2) only. Is that so? Where does NP(18) = 544 (T18's Lemma N18) enter?
6. **Remark O**: the pieces of the brief's multiset (22880, 544, 8832, 2178) and what the remark says of the five open rows.
7. Under E: a row that closes, or a better proved number for an open row other than (16,2,2).""",
   tests="multisets of twenty elements of EVERY one of the 44 first splits, built so that II and III are not empty (classes with 3-trees of their own; split levels 1 and 2), on moduli 3^k·5·7 and with 11 or 13, with each piece (E, the rest of II, III outside \"sum 0\", N′) held against its column and the total against the row; and for the five open rows a search of your own for a multiset above 219190."),
}
for k, p in PARTS.items():
    s = tpl.replace('@@KNOWN@@', known).replace('@@FOLDER@@', p['folder']).replace('@@PART@@', p['part']).replace('@@OTHERS@@', p['others']).replace('@@ABOVE@@', p['above']).replace('@@TESTS@@', p['tests'])
    assert '@@' not in s
    open(R + 'brief-referee-t20%s.md' % k, 'w').write(s); print('brief-referee-t20%s.md' % k, len(s.split()), 'words')
