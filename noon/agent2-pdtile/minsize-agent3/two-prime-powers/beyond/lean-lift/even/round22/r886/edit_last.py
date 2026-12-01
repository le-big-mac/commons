"""R886, the last replacements after the two second looks (run through the wrapper; computes nothing).
Every replacement asserts that its old words stand exactly once in its part file."""
def sub(name, pairs):
    s = open(name).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old)); s = s.replace(old, new)
    open(name, 'w').write(s)
sub('part1-add.md', [
 # ---- the account of the readings (outside the replacements)
 ("### Statements ADDED AFTER THE REPORTS (each is a referee's in substance; written out, checked line by line and tested by me; read by nobody else)",
  "### Statements ADDED AFTER THE REPORTS (each is a referee's in substance; written out, checked line by line and tested by me; read since at the two second looks: each head says by which referee as new, and what a referee read of its own additions is not an independent reading; at the second looks this heading ended \"read by nobody else\")"),
 ("asserted by programs of mine (part 3).**",
  "asserted by programs of mine (part 3); read since, as new, by the first referee at its second look (\"Lemma S886⁺ (|S′| ≤ 2624; the theorem at 130638): holds as written.\"), and by the second referee, whose it is (\"Lemma S886⁺ (statement 8): holds.\" \"Every step is as I meant it and the statement is no wider.\"), which is not an independent reading.**"),
 ("one consequence is drawn otherwise than in the report (the last sentence).**",
  "one consequence is drawn otherwise than in the report (the last sentence); read since, as new, by the first referee at its second look (\"Statement U16 (iii′): holds, with replacement 3. On 290 against 418 the author is right.\"), and by the second referee, whose statement it is and whose count the departure corrects (\"Statement U16 (iii′) (statement 9): holds with one replacement. The author is right; my first report was wrong on this consequence.\").**"),
 ("recomputed by me case by case (`arith886.py`).**",
  "recomputed by me case by case (`arith886.py`); read since, as new, by the first referee at its second look (\"Remark V⁺: holds\"; \"The author's reading is right: the report's 131232 needs Fact E16.\"), and by the second referee, whose it is (\"Remark V⁺ (statement 10): holds.\"), which is not an independent reading.**"),
 ("tested by me on each of the three 3-splits of the class of six (part 3).**",
  "tested by me on each of the three 3-splits of the class of six (part 3); read since, as new, by the second referee at its second look (\"Remark R (statement 11): holds with one replacement (\"Given\").\" \"I went through it line by line.\"), and by the first referee, whose it is (\"Remark R: holds, with replacement 5.\"; of my wording of the case (4,1,1): \"The case (4,1,1) of d*, read as new: it is a proof.\"), which for its own argument is not an independent reading.**"),
 ("(M4) checked against R866's proof of Lemma L8.**",
  "(M4) checked against R866's proof of Lemma L8; read since, as new, by the second referee at its second look (\"Remark M (statement 12): holds.\"), and by the first referee, whose it is (\"Remark M: holds, with replacement 4.\"), which is not an independent reading.**"),
 ("ADDED AFTER THE REPORTS: the second referee's (its E4, E5).**",
  "ADDED AFTER THE REPORTS: the second referee's (its E4, E5); read since, as new, by the first referee at its second look (\"Remark E: holds.\"), and by the second referee, whose it is (\"Remark E (statement 13): holds\"), which is not an independent reading.**"),
 ("(Remark V⁺ (V2⁺), the second referee's E3, read by nobody else; the form as returned,",
  "(Remark V⁺ (V2⁺), the second referee's E3, read since, as new, by the first referee at its second look; the form as returned,"),
 ("by Lemma S886⁺ (the second referee's E2, written out by me, read by nobody else).",
  "by Lemma S886⁺ (the second referee's E2, written out by me; read since, as new, by the first referee at its second look: \"holds as written\")."),
 # ---- the replacements
 ("I read its statement, not its proof).*",
  "I read its statement, not its proof); for the consequences in the second sentence (what follows \"So\"): Lemma S886 (a), (b), (c), (d) and the kind (α) of Lemma S886⁺ with their \"Given\" (so T14's Lemma N14 with Remark N14′: the 418 needs the remark; without it the unions that are not special give 30·8 + 450 = 690 and 128704, above the multiset of Remark X); for the number 128432 also Statement C, Lemma III886 and N22's 8206.*"),
 ("(The report has 290 and 128304 for every such multiset; 290 is the count of two special unions, and when they are not special I can prove 22·8 + 22·22/2 = 418.)",
  "(The report has 290 and 128304 for every such multiset; 290 is the count of two special unions; they are not special as soon as X does not have two elements in each class of four, for instance when X is two of the classes of four, and then I can prove 22·8 + 22·22/2 = 418; the second referee at its second look agrees: its sentence was wider than its argument, and 418 and 128432 are what is proved. Whether 290 holds there too is open.)"),
 ("≤ 16·96 + 11·96 + 32 = **2624** if exactly one is special",
  "≤ 16·96 + 11·96 + 32 = **2624** if exactly one is special (the first referee at its second look, read by nobody: the other union is then of kind (α), so 2614; only the pair (γ,γ) carries the 2624)"),
 ("It fails only if N_5(A_1) = ∅ and N_5(A_2) = ∅ or N_5(A_3) = ∅:",
  "It fails only if N_5(A_1) = ∅ and at least one of N_5(A_2), N_5(A_3) is empty:"),
 ("Lemma T; (F1), (F2), (F3); (8.5); the two trivial facts; β(4).*",
  "Lemma T; (G); (F1), (F2), (F3); (8.3), (8.5); the two trivial facts; β(4).*"),
 ("for (M4) R866's proof of Lemma L8, case (5,3), and (8.3).*",
  "for the numbers in brackets of (M2), (M3) also Lemma S886⁺ and Remark V⁺; for (M4) R866's proof of Lemma L8, case (5,3), with its Fact 3, and (8.3).*"),
 ("and they are attained on Z_9, Z_27, Z_81.",
  "and they are attained on Z_9, Z_27, Z_81 (these three have j_0 = 1; that the same holds on every modulus and for every j_0 with the same v_3(n) − j_0, by multiplying the three multisets through, is not written out)."),
 ("544 above the count 128524.",
  "544 above the count 128524 (given also R14a's Fact E16, N22 (b) has 7128 for 7144: 129052, 528 above)."),
 ("**14. Theorem R886⁺ (the theorem in its forms, the one that needs least first).**",
  "**14. Theorem R886⁺ (the theorem in its forms: (i) to (iii) on one remark, on the other, on both; (iv), (v) with further statements; (vi) on neither remark).** (The arrangement is mine; read as new by both referees at their second looks: the first: \"Theorem R886⁺: every number holds; the \"Given\" of (iv) and (v) is not exact and the title's claim about the order is not right (replacements 1, 2, 6).\"; the second: \"Theorem R886⁺ (statement 14): holds.\" The title and the lines (i), (iv), (v) are changed by their replacements and have been read by no referee as they stand now.)"),
 ("T16's Lemma N16 (a) to (e) WITHOUT Remark N16′",
  "T16's Lemma N16 (the first sentences of its statement and (a) to (e)) WITHOUT Remark N16′"),
 ("*Given also R14a's Fact E16:* without Remark N16′ at most 131232 (266 to spare) ((V1⁺)); and at most 128432 if B is one full group (6,4,4,4,4) at a level of 5 with Y its class of six (Statement U16 (iii′)).",
  "*Given R14a's Fact E16 and T14's Lemma N14 with Remark N14′:* with T16's Lemma N16 (a) to (e) without Remark N16′ at most 131232 (266 to spare) ((V1⁺)); and, with nothing of T16 (so with Remark N14′ and without Remark N16′), at most 128432 if B is one full group (6,4,4,4,4) at a level of 5 with Y its class of six (Statement U16 (iii′))."),
 ("*Given also N22's Lemma N22 (d):* at most 103616 + 16192 + 2624 + 7998 = 130430 if B is not one full group (6,4,4,4,4) at a level of 5; *given its (b):* at most 129068 for the kind of Remark E.",
  "*Given both lemmas with both remarks and N22's Lemma N22 (d):* at most 103616 + 16192 + 2624 + 7998 = 130430 if B is not one full group (6,4,4,4,4) at a level of 5; *given T14's Lemma N14 and T16's Lemma N16 (e), each without its remark, and N22's Lemma N22 (b):* at most 129068 for the kind of Remark E."),
])
sub('part2-add.md', [("has three equal signs ((8.3))", "has three equal signs (R866's Fact 3, by its proof)")])
sub('part7.md', [("open exactly when N_5(A_1) = ∅", "open only when N_5(A_1) = ∅")])
sub('part6.md', [("**Of what is added after the reports** (all of it read by nobody), in the order in which a referee should attack:",
                  "**Of what is added after the reports** (read since at the two second looks, each piece as new by the referee who had not drawn it: part 0 and the heads of statements 8 to 14; at the second looks this parenthesis read \"all of it read by nobody\"), in the order in which a referee should attack:")])
sub('part0.md', [
 ("which I wrote out, checked line by line and tested, and which nobody else has read.**",
  "which I wrote out, checked line by line and tested, and which the first referee has since read as new at its second look (\"Lemma S886⁺ (|S′| ≤ 2624; the theorem at 130638): holds as written.\").**"),
 ("**Everything marked \"ADDED AFTER THE REPORTS\" (Lemma S886⁺, Statement U16 (iii′), Remarks V⁺, R, M, E, Theorem R886⁺, with their proofs and tests) is the referees' in substance, was written out, checked line by line and tested by me, and has been read by nobody.**",
  "Everything marked \"ADDED AFTER THE REPORTS\" (Lemma S886⁺, Statement U16 (iii′), Remarks V⁺, R, M, E, Theorem R886⁺, with their proofs and tests) is the referees' in substance and was written out, checked line by line and tested by me (at the second looks this sentence ended \"and has been read by nobody\").\n\n**The second looks.** Each referee has since taken a second, short look at the text as revised: they read the changes and the additions, not the main proofs again, so each statement of the text as returned has been read in full once, at the first look, by the referee of its part. The first referee (its own changes and additions; as new: Lemma S886⁺, Statement U16 (iii′), Remarks V⁺ and E and Theorem R886⁺, which rest on what the second referee drew): \"Nothing fails.\" and \"after replacements 1 to 6 the text may stand as it is.\" The second referee (its own changes and additions; as new: Remarks R and M, which the first referee drew, and Theorem R886⁺): \"All four points hold, with three small REQUIRED replacements\" and \"after R1, R2 and R3, what I read at this look may stand as it is\". Where I had departed from the second referee's first report (290 only when the two unions are special, otherwise 418, so 128432): the first referee: \"On 290 against 418 the author is right.\"; the second: \"on 290 against 418 the author is right and my first report was wrong\". What a referee read \"as new\" it had not drawn itself; what a referee read of its own additions is not an independent reading; the heads of statements 8 to 14 give, for each, the verdicts in the referees' words. Their ten required replacements are made and their eight offered ones are taken (part 8, the last list); one offered replacement brings a number of the first referee's from its second look (2614 where exactly one union is special: Lemma S886⁺ (d⁺)), which no referee has read and which I checked line by line. **No referee has read the text as it stands after these last replacements, and what is changed now (the replacements, these sentences on who has read what, the heads of statements 8 to 14, the last list of part 8) has been read by no referee as made.**"),
])
sub('part8.md', [("## 8. Changes after the two reports, by report and number", "## 8. Changes after the two reports, by report and number, and the last replacements after the two second looks")])
# ---- the programs: the first referee's 2614 as an assertion; the new numbers in the arithmetic
l = open('lib886.py').read()
old = "            elif one: assert r['Sp'] <= 16 * 96 + 1088 == 2624, ('S886+ one special', B, n, r)\n"
assert l.count(old) == 1
l = l.replace(old, "            elif one:      # the last replacements: the first referee's 2614 (the other union is of kind (alpha))\n                other = k3 if r['sp2'] else k2\n                assert other == 'a' and r['Sp'] <= 16 * 96 + 11 * 96 + 22 == 2614, ('S886+ one special: the other union of kind alpha, 2614', B, n, r)\n")
open('lib886.py', 'w').write(l)
a = open('arith886.py').read()
old = "print('all asserted (after the reports)')\n"
assert a.count(old) == 1
a = a.replace(old, "assert 16 * 96 + 11 * 96 + 22 == 2614 and max(2624, 2614, 2594, 2058, 2456) == 2624 and 30 * 8 + 450 == 690 and E + III + 690 + 8206 == 128704 and 128704 > 128524 and E + III + 2116 + 7128 == 129052 and 129052 - 128524 == 528\nprint('the last replacements: one special 2614; without Remark N14\\' 690 and 128704; with 7128 for 7144: 129052, 528 above 128524')\n" + old)
open('arith886.py', 'w').write(a)
print('parts and programs edited')
