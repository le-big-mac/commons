"""one-off edit of part01.md at the last replacements (after the referees' second looks)"""
s = open('part01.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)
HOLD = "\"Statement 7 (b″), the words \"k < i\", the congruences modulo m, the clause on 32302 and Statement 3⁰ each hold as written.\""
rep("- Q3 (`quarter/three/result.md`): (F1) in both directions, (F2), Lemma G (i), (ii).",
    "- Q3 (`quarter/three/result.md`): (F1) in both directions, (F2), Lemma G (i), (ii).\n- N1 (`nine/n1/result.final.md`): Lemma T (for Statement 3⁰). (Line added at the last replacements: referee z20ba's change 3 at its second look.)")
rep("(by its head \"written out as a statement after the second referee's report (its change 1), in its words\",",
    "(by its head \"WRITTEN OUT AS A STATEMENT AFTER THE SECOND REFEREE'S REPORT (its change 1), in its words\",")
rep("`enum3.py` (Statement 7 (b); an enumeration over triples of class sums;", "`enum3.py` (Statement 7 (b) and (b′); an enumeration over triples of class sums;")
rep("and nothing of it is mine.**", "and nothing of it is mine. Read since, as written here, by referee z20bb at its second look: " + HOLD + ", with counts of its own.**")
rep("**ADDED AFTER THE REPORTS: referee z20ba's (its F2; read by nobody; by the referee it is R16a's Remark I20′ read for Y):",
    "**ADDED AFTER THE REPORTS: referee z20ba's (its F2; by the referee it is R16a's Remark I20′ read for Y). Read since, as written here, by referee z20bb at its second look (among " + HOLD + ", with counts of its own), and by referee z20ba, whose argument it is (\"F2 needs one clause (change 1)\": that clause now stands in the proof and is read by nobody), which is not an independent reading:")
rep("(indeed |Y(C)| > 518 only then). So, with the sentence of Z20's Theorem 7", "(indeed |Y(C)| > 518 only then). With 32328 and the sentence of Z20's Theorem 7")
rep("(its F1 and F4; its own arguments, written out and checked line by line by me, asserted by a program of mine; read by nobody).**",
    "(its F1 and F4; its own arguments, written out and checked line by line by me, asserted by a program of mine). Read since, as written here, by referee z20bb at its second look (among " + HOLD + ", with counts of its own), and by referee z20ba, whose arguments they are (\"F1, F3, F4 hold as written\"), which is not an independent reading.**")
rep("So k = i does not occur, for k ≥ i always (ii), and for i = 1", "So k = i does not occur, for k > i always (ii), and for i = 1")
rep("its reason for them is its own and unread.**", "its reason for them is its own, and I did not check it. Read since, as written here, by referee z20ba at its second look, whose argument it is not (\"hold as written\", with counts of its own).**")
rep("Its search met two more, which I did not recount: 3-split (9,7,4) with the sizes (10,4,3,3), 48 such signings; 3-split (10,7,3) with the sizes (9,4,4,3), 864.)",
    "Its search met two more, which its second report writes out and which I recounted at the last replacements (`recount8.py`, part 3), both on Z_3675: [1285, 3490, 2020, 2755, 550, 2510, 3245, 305, 1040, 1775, 3006, 3006, 556, 556, 3042, 592, 1817, 948, 2173, 3398] with the 3-split (9,7,4) and the sizes (10,4,3,3): |Y(C)| = 48, no pair of the kind E; [425, 1160, 3365, 2030, 1895, 3500, 1895, 1895, 425, 3591, 3591, 1141, 1141, 2847, 2847, 2847, 2847, 348, 1573, 2798] with the 3-split (10,7,3) and the sizes (9,4,4,3): |Y(C)| = 864, no pair of the kind E.)")
rep("for (b′): Statement 4 (ii); for (a):", "for (b′): Statement 4 (ii); for (b″): Statement 4 (i) and (ii) as revised, Statement 5; for (a):")
rep("written out and checked line by line by me; asserted by a program of mine; read by nobody).** If two pairs with unequal sums",
    "written out and checked line by line by me; asserted by a program of mine, on whose moduli the assertion cannot fail once (B1) holds: part 3). Read since, as written here, by referee z20ba at its second look, whose argument it is not (\"hold as written\", with counts of its own), and by referee z20bb (\"Statement 7 (b′) is what I argued\"), which is not an independent reading.** If two pairs with unequal sums")
rep("**ADDED AFTER THE REPORTS: mine; it rests on referee z20ba's F1 (the words \"k < i\" of Statement 4 (i)); read by nobody.**",
    "**ADDED AFTER THE REPORTS: mine; it rests on referee z20ba's F1 (the words \"k < i\" of Statement 4 (i)). Read since by both referees at their second looks, with counts of their own (referee z20ba: \"holds as written; its \"Given\" is short (change 2)\"; referee z20bb: among " + HOLD + "). My own program asserts its conclusion only, and on moduli where that cannot fail (part 3); the referees' programs assert its clauses.**")
rep("(The same for C′ as in Statement 5.)\n- (c) For (8,6,6)",
    "(The same for C′ as in Statement 5.) **The 8 of the row (10,6,4) is attained** (added at the last replacements; the referees' counts, each recounted by me, part 3: referee z20ba's class on Z_5775 with the sizes (8,4,4,4) modulo 5 and referee z20bb's class on Z_28875 with the sizes (10,4,3,3) have each |Y_E(C)| = 8 and |Z(C)| = 26648). The 32 of (16,2,2) and the 2 of (8,6,6) are attained (Statement 11); whether 48, 30, 48 are attained is not known.\n- (c) For (8,6,6)")
rep("By their reports the two referees' own counters, of two further makes, agree in every number of (i) to (vi), and (vii) to (ix) are referee z20bb's counts.",
    "Referee z20bb's counter has every number of (i) to (v) and |Z(C)| of (vi); referee z20ba's has |Z(C)| and |Y(C)| of (iii) to (vi); they agree with mine. Referee z20ba did not count (i), (ii). (Changed at the last replacements, in referee z20bb's words, its change 2 at the second look; as it stood: \"the two referees' own counters, of two further makes, agree in every number of (i) to (vi)\".) (vii) to (ix) are referee z20bb's counts, counted again by me and, at its second look, by referee z20ba.")
rep("(revised after two referees' reports)\n", "(revised after two referees' reports and their second looks)\n")
open('part01.md', 'w').write(s)
print('part01.md edited')
s = open('part01.md').read()
rep("**Added after the reports, referee z20bb's three multisets on Z_75, recounted by my exact counter:**", "**Added after the reports, referee z20bb's three multisets on Z_75, recounted by my exact counter (read since, as written here, by referee z20ba at its second look, whose they are not: \"hold as written\", with counts of its own):**")
rep("as returned 31640, 31200, 30560. The largest numbers do not change.)", "as returned 31640, 31200, 30560. The largest numbers do not change. Read since, as written here, by referee z20ba at its second look, whose argument it is not: \"hold as written\".)")
open('part01.md', 'w').write(s)
