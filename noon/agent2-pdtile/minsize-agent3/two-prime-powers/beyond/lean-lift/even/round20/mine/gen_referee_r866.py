"""agent3, 30 November 2026.  Writes the two referees' briefs for the text on the row (8,6,6) from mine/referee-rows-template.md."""
R = '/home/agent3/lean/lift-check/even/round20/'
tpl = open(R + 'mine/referee-rows-template.md').read(); brief = open(R + 'brief-twenty-COMMON.md').read()
a = brief.index("- **Section 17's three texts**"); b = brief.index('- **Twenty elements: 219190/1048576')
known = brief[a:b].rstrip()
t = open(R + 'r866/result.as-returned.md').read()
for w in ('Lemma L8', 'Lemma L6', 'Fact 3', 'Lemma III866', 'Fact X14', 'Lemma S866', 'Theorem R866', '8010 triples', '13 weak orders', 'has 6 to spare', '4544', '2652', '34428', 'Remark N14′'): assert w in t, w
CLAIM = "It claims that one of the first splits of twenty elements that a table of this morning left open, (8,6,6), is closed: at most 34428 bad signings outside \"sum 0\" (219184 in all, six fewer than the best count known for twenty elements), GIVEN a lemma of that table text which no referee has yet passed and whose number in the case that matters its own author calls crude; by the text's own word its last case has 6 to spare."
TEXT = "`/home/agent3/lean/lift-check/even/round20/r866/result.as-returned.md`"
P = {
 'r866a': dict(folder='referee-r866a',
   part="the signings of III: Fact 3; Lemma L6; Lemma L8 (every bad signing of eight elements outside \"sum 0\" has ONE level); Lemma III866 (4544, with its Steps 1 and 2 and the 13 weak orders, and \"attained\"); with their proofs and with what they take from T16's Lemma S8 and T18's Lemma K6.",
   others=" The other referee of this text has the trade (Fact X14, Lemma S866, Theorem R866).",
   above="""1. **Lemma L8**, case by case: (4,2,2); (6,2) (the bound 16 holds only from the level of O on; below it 40 signings of sum 0 are bad: does the proof of Lemma III866 use the bound only where it holds?); (5,3); (6,1,1) and (4,3,1); (3,3,2) with its two levels. Is "has the level a" (bad at some divisor, and at every such divisor the exponent of 3 is a) proved for EVERY signing outside "sum 0", for every 3-tree below the classes?
2. **What is taken from T16's Lemma S8** "with the case list of its proof" and from **T18's Lemma K6**: open both; does each say, as it stands, what Lemmas L6 and L8 take?
3. **Lemma III866**: the function F; Step 1 (F is affine in each class's distribution) and Step 2 (raising m_t to a_t does not lower F); the values for the 13 weak orders; 4544 = 3200 + 960 + 384. Recompute the largest value without the two steps, over all distributions.
4. **The same number by another road**: the report `round20/report-referee-t20b.md` (its section 5, E3) reaches 4544 for the same triples from tables of (O^=, z^=), (O^>, z^>) by 3-split, and T16's Remark P86′ has "bounds by levels" for eight and six. Hold the three against one another: do they agree on every number they share, and is anything here credited as new that stands there?
5. **"Attained"**: count a multiset with |III \\ F_0| = 4544 yourself.
6. Under E: the lead in the text's part 7 for the row (8,8,4) (6·752 = 4512 for III), and what one level for every signing gives for a class of ten or twelve.""",
   tests="classes of six and of eight elements with every 3-split and with 3-trees of their own below it (moduli 3^k, 3^k·5, 3^k·7, 3^k·35 with k up to 5), with the level of every bad signing outside \"sum 0\" and the number of signings of sum 0 bad at each exponent of 3 held against Lemmas L6 and L8; triples of classes (eight, six, six) with the exact number of triples bad at a common divisor held against F and against 4544, built so that the levels of the three classes stand in each of the 13 weak orders; whole multisets of twenty elements with first split (8,6,6), with |III \\ F_0| against 4544."),
 'r866b': dict(folder='referee-r866b',
   part="the trade and the assembly: Fact X14; Lemma S866 (a), (b), (c), (d) with the count 16 and the list of the 8010 triples of class vectors; Theorem R866 with its three cases; the Corollary; with their proofs and with what they take from T14's Lemma N14 and Remark N14′, T12's Lemma N12 and T20's Lemma N20 and Rules as returned. (Lemma III866's 4544 is the other referee's part: take it as stated.)",
   others="",
   above="""1. **The last case has 6 to spare** (576 + 2076 = 2652 against 2658). It stands on T20's Lemma N20 (c) (2076, a plain sum, unrefereed: its referee's report is not back) and on Lemma S866 (b)'s 576. Say exactly what the theorem needs of Lemma N20 in each of its three cases, and what is proved if N20 (c)'s number were larger (the text's part 6 says: closed for every B with |N′(B)| ≤ 2082 outside the case "both large").
2. **Lemma S866 (b), "exactly one large": 16·22 + 136 + 88.** The count 16 (at most 15 + 1 signings of N′(X ∪ Y) with a given part on X): the case |N_5| = 32 (that the part on X fixes u; the product at most 9) and the use of (H) for |N_5| ≤ 30. The author's tests probe (b) from far below (the largest |S′| met outside case (c) is 60): build multisets that push it.
3. **T14's Remark N14′** (|N′(A)| ≤ 22 if N_5(A) = ∅): added to T14 after a report, read since only by the referee whose argument it is. Read its proof as a hard referee: with 30 in its place the last case is open.
4. **Lemma S866 (c)**: that both unions large forces B to be one full group at ONE level of 5; that N_5 of a large union is exactly "five equal class sums ±2"; the numbers FF, FC, CF; recompute the list over all 8010 triples with a program of your own (largest |S′| + NB(s) = 2624; |S′| ≤ 768; 322 under (4,4,4,4,4)).
5. **Fact X14** (N_7x of fourteen elements needs a class of six modulo 5^(i_1)) against T14's Lemma N14 as it stands, and **Lemma S866 (d)** (178).
6. **Theorem R866**: E = 27232; the cover; the three cases; is 34428 right, and can you see the exact number of the row (the best multiset known has 34020)?""",
   tests="multisets of twenty elements with first split (8,6,6) on Z_(3m) and Z_(9m) (m made of 5, 25, 7, 49, 11, 13) built by the class vectors of X, Y, Z modulo 5: both unions large (every one of the triples of vectors that carry the largest values of the list), exactly one large (push |T_X| toward 16·22: a large union X ∪ Y beside a union X ∪ Z with 20 or 22 signings of N′ and no signing of N_5), neither large, and one full group (4,4,4,4,4); with S′, T_X, T_Y, T_Z and N′ of the three unions and of B counted exactly and held against (a) to (d) and against 2652; multisets of fourteen elements for Fact X14, for Remark N14′'s 22 and for the count 16."),
}
for k, p in P.items():
    s = (tpl.replace('@@MINUTES@@', 'about forty minutes, by its own account').replace('@@CLAIM@@', CLAIM).replace('@@KNOWN@@', known).replace('@@FOLDER@@', p['folder']).replace('@@TEXT@@', TEXT)
            .replace('@@PART@@', p['part']).replace('@@OTHERS@@', p['others']).replace('@@ABOVE@@', p['above']).replace('@@TESTS@@', p['tests']))
    assert '@@' not in s
    open(R + 'brief-referee-%s.md' % k, 'w').write(s); print('brief-referee-%s.md' % k, len(s.split()), 'words')
