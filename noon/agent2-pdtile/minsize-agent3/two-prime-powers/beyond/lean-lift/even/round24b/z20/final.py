"""Z20, the last replacements after the referees' second looks: makes result.md from result.as-at-second-look.md
(read-only, untouched) and the pieces in rev2/.  Every replacement must match exactly once."""
def rd(p): return open(p, encoding='utf-8').read()
t = rd('result.as-at-second-look.md')
def rep(old, new):
    global t
    assert t.count(old) == 1, (t.count(old), old[:80])
    t = t.replace(old, new)
def between(start, end, new):
    global t
    assert t.count(start) == 1, (t.count(start), start[:80])
    i = t.index(start); j = t.index(end, i + len(start)); t = t[:i] + new + t[j:]
def before(marker, new):
    global t
    assert t.count(marker) == 1, (t.count(marker), marker[:80])
    t = t.replace(marker, new + marker)
R = lambda name: rd('rev2/' + name)
READ = ("Read since, at the second looks: as new and as written here by referee z20b (\"Proposition 5⁺ holds in both directions, and so do Propositions 4⁺, 5⁺⁺, N and the three lines for the 336.\"), "
        "and by referee z20a, whose argument it is (\"Propositions 4⁺, 5⁺⁺ and N are what I offered, and each proof holds as written.\"), which is not an independent reading.")
# title, part 0
between("# Z20: the class of twenty outside N′.", "\n\n## (0) In short", "# Z20: the class of twenty outside N′. The clause for the main row is false by 2 as the role paragraph and the plan's parts 5 and 7 word it (31850 occurs); for the record's class, and for every C for which no level of 7 is live, the planner's 31848 holds; a corrected clause, proved; the table; what is open (revised after two referees' reports and their second looks)")
between("**(This part was rewritten after two referees' reports.", "## (1) What is claimed", R('s_part0.md') + "\n")
# the "Given" list
rep("- For Theorem 7, row (14,4,2): W18's Lemma 3 (fourteen elements: |Z(D)| ≤ 580).", "- For the row (14,4,2) of Theorem 6 (a) and of Theorem 7: W18's Lemma 3 (fourteen elements: |Z(D)| ≤ 580).")
# Proposition 4+
rep("asserted by a program of mine (`test_b3.py`, part 3). Read by nobody else.**", "asserted by a program of mine (`test_b3.py`, part 3). " + READ + "**")
# Lemma B
rep("T16's Statement 66⁺ (for the 336).*", "T16's Statement 66⁺ (for the 336; written out in T16 after its second referee's report, in that referee's wording).*")
rep("they are referee z20a's writing, checked line by line by me against T16's text.)", "they are referee z20a's writing, checked line by line by me against T16's text; read since, as written here, by referee z20b at its second look, with Propositions 4⁺, 5⁺⁺, N: \"… and the three lines for the 336\" hold.)")
rep("(Without (H) the 18 is not empty: a class of sixteen with 3-split (6,6,4) and |Z| = 2218, so s_C = 10, was met by referee z20b, where R16a had 8 as the largest met; recounted by me: part 3.",
    "(Without (H) the 18 is not empty: s_C = 10 is T16's Remark E664′; referee z20b's class is that multiset lifted to Z_405 with the full 336, so |Z| = 2218 and |Z_III| = 8872 for (16,2,2); recounted by me: part 3. (Changed at the last replacements, referee z20b's change 2 at its second look: as it stood, the 10 was said to be \"met by referee z20b, where R16a had 8 as the largest met\"; T16's Remark E664′, its second referee's, has the multiset on Z_15 with \"|S′| = 10, all ten bad at 15 and at no smaller divisor\": looked up in place.)")
# Proposition 5+
rep("ADDED AFTER THE REPORTS, at the coordinator's request; mine; read by nobody.**",
    "ADDED AFTER THE REPORTS, at the coordinator's request; mine. Read since, as new, by both referees at their second looks: referee z20a: \"Proposition 5⁺ holds as written, in both directions and with both shapes\"; referee z20b: \"Proposition 5⁺ holds in both directions\". Three wordings were changed at the last replacements (referee z20b's change 6) and one sentence was added (referee z20a's, on the one live level): these are read by nobody.**")
rep("and then Y_E(C) = {c_0, −c_0}, both with the witness (j_1, 7^l). (\"If\" does not use (H).)",
    "and then Y_E(C) = {c_0, −c_0}, both with the witness (j_1, 7^l), which is not always the only one (second witnesses with e = 77, 91, 539 and 35 were met: referee z20b's counts). (Without (H), \"if\" still gives that c_0 and −c_0 lie in Y_E(C), with that witness; that Y_E(C) holds nothing else is Proposition 5 and uses (H). As it stood at the second looks: \"'If' does not use (H).\") **Moreover l is the only live level of 7 of C** (this sentence is referee z20a's, from its second report, read by nobody; its two lines are in the proof, checked by me, and a program of mine asserts it: part 3).")
rep("let q^a ∥ e\\* and e″ = e\\*/q^a; a full group G of U at level a of q has q ≥ 11 occupied subclasses among fourteen elements,",
    "let q^a ∥ e\\* and e″ = e\\*/q^a; q is 11 or 13, since a full group needs q ≤ 14 elements; a full group G of U at level a of q has q occupied subclasses among fourteen elements,")
rep("and 14 − q elements (three or one) lie outside G, in groups that are not full (a second full group needs q more elements), each in a subclass V with π|V bad at e″ and |V| ≠ 1, 3 by (★1); so |V| = 2, two plus signs, against (8.2).",
    "and 14 − q elements (three for q = 11, one for q = 13) lie outside G, in groups that are not full (a second full group needs q more elements), each in a subclass V with π|V bad at e″ and |V| ≠ 1, 3 by (★1). For q = 13 the one element left is a subclass of one element: against (★1) directly. For q = 11 the three left would lie in subclasses of two elements, which three elements cannot fill; and a subclass of two has two plus signs, against (8.2).")
rep("Level l is live for C, because a full group of U lies in a group of C.\n",
    "Level l is live for C, because a full group of U lies in a group of C. It is the only live level of 7 of C (referee z20a's two lines, added at the last replacements): below l, C lies in at most two classes modulo 7^(l−1), hence modulo 7^m for every m < l, so no group at a level m < l is full; above l, a class modulo 7^l holds at most four elements of C (4 − n_q in the shape (A), at most two in (B): the shapes are drawn next), so no group at a level above l has seven elements.\n")
# Proposition 5++ and Proposition N
rep("its offer (b)); checked by me; asserted by a program of mine (`test_b3.py`). Read by nobody else.** *Given: Proposition 3; (F2);",
    "its offer (b)); checked by me; asserted by a program of mine (`test_b3.py`). " + READ + "** *Given: Proposition 3; (F2); the rows of Theorem 6 (a), for the number (named at the last replacements: referee z20b's change 5);")
rep("its offer (c)); checked by me; asserted by a program of mine (`test_b3.py`). Read by nobody else.**",
    "its offer (c)); checked by me; asserted by a program of mine (`test_b3.py`). " + READ + " (The words on E(C) were changed at the last replacements and are read by nobody.)**")
rep("Then every signing of N′(C) is of the kind E, that is N′(C) = E(C), and **|N′(C)| ≤ 128**.",
    "Then every signing of N′(C) is of the kind E: N′(C) is R16a's set E(C) (the signings outside F_0 bad at some e > 1 prime to 15; not the E(C) of this text's setting), and **|N′(C)| ≤ 128**. (As it stood at the second looks: \"that is N′(C) = E(C)\", which reads false with this text's own E(C): referee z20b's change 1.)")
# Lemma W
rep("as returned Theorem 6 (d) used it from a proof.**", "as returned Theorem 6 (d) used it from a proof. Read since by referee z20a at its second look: \"Lemma W is R18a's Lemma W22 with its proof, word for word but for the names.\"**")
# Lemma C
rep("at which both are bad, not both bad at e and not both of sum 0, number at most 828.",
    "at which both are bad, not both bad at e and not both of sum 0, number at most 828 (R1064's proof and R1084's Lemma A108 word the last clause \"sums not adding up to 0\", and Remark E3's quoted words carry no clause on sums; the types A (σ(κ) ≠ 0) and B (σ(κ) = 0 and σ(η) ≠ 0) of R1064's proof cover the wider wording used here: clause added at the last replacements, referee z20b's change 8).")
# Theorem 6
rep("for (d): Lemma W. The numbers marked ⁺:", "for (d): Lemma W; for the last clause of (c): Proposition 5⁺ (named at the last replacements: referee z20b's change 5). The numbers marked ⁺:")
rep("So under the record's structure the planner's 31848 is true and proved. (Given N24's Fact P24, \"no level of 7 is live for C\" is enough: Proposition 5⁺⁺, added after the reports.)",
    "So **for the record's class, and for every C for which no level of 7 is live, the planner's 31848 is true and proved; missing a class modulo 7 does not suffice when 49 divides the modulus (two multisets with 31850 on Z_99225)**. (Changed at the last replacements, in referee z20a's words, its change 1 at the second look; as it stood: \"So under the record's structure the planner's 31848 is true and proved.\" \"No level of 7 is live for C\" is enough given N24's Fact P24: Proposition 5⁺⁺; without that fact: no level of a prime from 7 on, as above. The two multisets are referee z20a's, on Z_99225 = Z_(3^4·5^2·7^2), each with |Z(C)| = 31850 and two signings of least witness divisor 147: [672, 6153, 6153, 7679, 7679, 28042, 30205, 30352, 38710, 38857, 42329, 42329, 61670, 68145, 75565, 86478, 86478, 90412, 92575, 93422] lies in one class modulo 7 (the shape (A) of Proposition 5⁺ at l = 2), and [2297, 9955, 13070, 13867, 15603, 20328, 32782, 35875, 42329, 50204, 51297, 52885, 55987, 56778, 66802, 68145, 72303, 83665, 84854, 92729] in two classes modulo 7 (the shape (B)); both recounted by me: part 3.)")
# Theorem 7
rep("R1244's Statement O12⁺ and Lemma W16 (2); R1064's Lemma B (3);", "R1244's Statement O12⁺ and Lemma W16 (1), (2); R1064's Lemma B (3);")
rep("given T14's Remark N14′ the first is 672 (724 by R1064's Lemma B⁺, a referee's), given T16's Remark N16′",
    "given T14's Remark N14′ the first is 672; it is 724 by R1064's Lemma B⁺ (a referee's there), which does not rest on Remark N14′ but on a sentence of T14's proof of Lemma N14, or on two statements of T14 in its place (as it stood at the second looks the 724 stood under \"given T14's Remark N14′\": referee z20b's change 4); given T16's Remark N16′")
rep("this needs R866's 468 with T14's Remark N14′, T20's Lemma P88′, Lemma C and the three bounds for S′.",
    "this needs R866's 468 with T14's Remark N14′, T20's Lemma P88′, Lemma C and two of the three bounds for S′, 738 and 708 (with T20's 1120 the row (8,8,4) is 32288, already below 32346; as it stood at the second looks: \"and the three bounds for S′\": referee z20b's change 4).")
rep("| (8,6,6) | 27232 + 468 + 4544 | 32244 given T14's Remark N14′ (32626 with T20's 850) |", "| (8,6,6) | 27232 + 468 + 4544 | 32244 given T14's Remark N14′ (32626 with T20's 850; 32228 with 452, given also R866's Remark S1: below the table) |")
rep("and (16,2,2) alone given T14's Remark N14′. I did not check the planner's two thresholds.)",
    "and (16,2,2) alone given T14's Remark N14′. I did not check the planner's two thresholds.) **R866's Remark S1** (added at the last replacements; referee z20a's offer (e) at its second look; I looked the remark up): its statement is for a multiset that is one full group (12,2,2,2,2) at a level of 5 with both unions large, |S′| ≤ 452 there, and the sentence after its proof draws \"|S′| ≤ 452 for every multiset of the row (418, 448, 306, 452)\"; its head says \"OFFERED BY THE FIRST REFEREE AT ITS SECOND LOOK: its own, unrefereed\". With it the row (8,6,6) reads 27232 + 452 + 4544 = 32228 (given also T14's Remark N14′, on which the 418 rests). I read its statement and that sentence, not its proof; the row keeps 32244 as its number, and no other statement of this text uses the remark.")
# Remark 10
rep("over 385 choices of the residues of p, q modulo 25 and 7 the largest total is 3205724.", "over 385 choices of the residues of p, q modulo 25 and 7 the largest total is 3205724 (376 below the 3206100 of the record reduced to Z_42525).")
before("## (2) The proofs", R('s_rem10add.md').lstrip('\n') + "\n")
rep("**Remark 10 (the main row: three counts, and what a text on it must show; nothing here is proved).**", "**Remark 10 (the main row: counts on built multisets, and leads for a text on it; nothing here is proved).**")
rep("Three counts now answer that for BUILT multisets; they bound nothing.)", "Three counts answered that for BUILT multisets after the first reports, and more were added after the second looks (the end of this remark); they bound nothing.)")
# proof of Theorem 6 (b)
rep("(As returned: \"as the brief and the plan describe it\".)", "(As returned: \"as the brief and the plan describe it\".) On a modulus with 49, missing a class modulo 7 does not keep level 2 of 7 from being live: the two multisets on Z_99225 of the statement (part 3).")
# part 3
rep("### Tests added after the two referees' reports (read by nobody)", "### Tests added after the two referees' reports")
rep("and that the largest row is 31850). Output (`iitab.out`;",
    "and that the largest row is 31850). **This output is as returned** (flag added at the last replacements, referee z20b's change 3): its row (14,4,2) has T20's 7368, and so 31392 and 31512, where Theorem 6 (a) now has 6960, 30984 and 31104 (31080 with Proposition 4⁺); and its last column is without Proposition 4⁺ and Lemma D. The sums as they stand are asserted in `rows_after.out`. Output (`iitab.out`;")
rep("it asserts 32872 and 30688). Output (`rows20.out`):",
    "it asserts 32872 and 30688). **This output is as returned** (flag added at the last replacements): the rows (10,6,4), (12,4,4), (8,8,4) of Theorem 7 now read 32346, 32298, 32144 (`rows_after.out`). Output (`rows20.out`):")
rep("referee z20b's class of sixteen with 2218 and its (16,2,2) with |Z_III| = 8872;", "the class of sixteen with 2218 (T16's Remark E664′'s multiset, lifted by referee z20b) and referee z20b's (16,2,2) with |Z_III| = 8872;")
rep("4968 (4944 met), 2226 for sixteen (2218 met): not met.",
    "4968 (4944 met), 2226 for sixteen (2218 met): not met here. (5256 is attained for III(B) \\ (F_0(B) ∪ N′(B)), which lies in Z_III, by R1244's own word at its Lemma III12: \"5184 and 5256 are both attained: 5184 by the brief's multiset, 5256 by a built family with T12's extremal class of twelve\"; looked up in place, not counted here: referee z20b's change 9 at its second look.)")
before("**By clause, whether a program of mine asserts it.**", R('s_tests2.md'))
# part 4
rep("Lemma 3 (580, for the row (14,4,2) of Theorem 7 only): statement; proof read.", "Lemma 3 (580, for the row (14,4,2) of Theorem 7 and, since the reports, of Theorem 6 (a)): statement; proof read.")
before("## (5) Whose is what", "- **At the last replacements, looked up in place:** T16's Remark E664′ (statement); the plan's part 5 and part 7 (the two sentences with 31848); R866's Remark S1 (statement, and the sentence after its proof; proof not read) and the head of Theorem R866⁺; R1244's sentence on 5256 at its Lemma III12; the two second reports whole; referee z20a's `lift49.out` and `b24c.out`; the coordinator's `shapes/yE-2.out` and `yE-3.out` (the outputs; not the program).\n\n")
# part 5
rep("so that the plan's 31848 is not the largest value under (H)", "so that the role paragraph's 31848 is not the largest value under (H)")
rep("The multisets with 31216, with |Y_E| = 30, with 2218, 8872 and 6960 are the referees'", "The multisets with 31216, with |Y_E| = 30, with 8872 and 6960 are the referees', and the one with 2218 is T16's Remark E664′'s multiset lifted by referee z20b")
# part 6
rep("(i) **Proposition 5⁺**, written in this second sitting and read by nobody:", "(i) **Proposition 5⁺**, written in the second sitting (as it stood at the second looks: \"and read by nobody\"; both referees have read it since, and it holds; its three changed wordings and its added sentence are read by nobody):")
rep("it arises for the row texts, and I used of them only R866's Lemma III866 (a bound for III \\ F_0), R1244's Statement O12⁺ (a bound for O\\*) and R1064's Lemma A (item 1).",
    "it arises for the row texts. Of them the text uses, for Z_III, R866's Lemma III866 (a bound for III \\ F_0), R1244's Statement O12⁺ (a bound for O\\*) and R1064's Lemma A (item 1), and, since the reports, for S′ in Theorem 7 four more, each a bound for S′ itself: R1064's Lemma B (3), R1244's Lemma W16, R884's Lemma G884 (i) and R866's Theorem R866⁺. (As it stood at the second looks: \"I used of them only R866's Lemma III866 …, R1244's Statement O12⁺ … and R1064's Lemma A\": both referees' second reports.)")
# part 7
rep("the class of sixteen at 2226 (2218 is met: referee z20b's)", "the class of sixteen at 2226 (2218 is met: T16's Remark E664′'s multiset, lifted by referee z20b)")
rep("the like of W18's Proposition 12; a count for twenty-four elements (Remark 10).", "the like of W18's Proposition 12; a count of my own for twenty-four elements (Remark 10 holds the referees' and the coordinator's counts).")
before("- **A statement of mine that was wrong before it was written down:**", "- **Not taken as a row's number** (last replacements): R866's Remark S1 (452 for |S′| of (8,6,6), so 32228), which is unrefereed there: it is said beside Theorem 7's table with its standing, and the row keeps 32244. Referee z20a's offers (a) to (d) of its second report are quoted in Remark 10 and not checked.\n")
# part 8
rep("## (8) Changes after the two referees' reports (read by nobody)", "## (8) Changes after the two referees' reports, and after their second looks")
rep("W18's Lemma 2 (a) (four elements bad at d have sum 0 for every d; (8.4) is about divisors prime to 3, and d is divisible by 3 here);",
    "W18's Lemma 2 (a) (four elements bad at d have sum 0, for every d) (a reason that stood here for the other name was struck at the last replacements: it was wrong, referee z20a's change 3 at its second look);")
t = t.rstrip('\n') + '\n' + R('s_part8b.md')
def block(v): return '```\n' + v.strip('\n') + '\n```'
for k in ('recount3.out', 'test_e2-4.out'):
    key = '@@FILE:%s@@' % k; assert t.count(key) == 1, k; t = t.replace(key, block(rd(k)))
assert '@@' not in t
open('result.md', 'w', encoding='utf-8').write(t)
print('result.md written: %d words, %d characters' % (len(t.split()), len(t)))
