"""W18, the last replacements after the referees' second looks, made from the frozen text result.as-at-second-look.md into result.md (the files in parts/ stay as at the second look).  Every replacement asserts that its Old stands exactly once."""
s = open('result.as-at-second-look.md', encoding='utf-8').read()
log = []
def rep(old, new, what):
    global s
    assert s.count(old) == 1, (s.count(old), what, old[:70])
    s = s.replace(old, new); log.append(what)
MARK = "the first referee at its second look, offered; its argument, read by nobody else"

# ---------------- REQUIRED
# the second referee's R1 (part 0), word for word; then the matching second number beside it
rep("without the first 8488, without the second 8526 (8558 without both)",
    "without the first 8488, without the second 8526 by Statement 6⁺, which is added after the reports (8558 by Proposition 6 alone, and without both) (8524 for 8526 with 124 for 126 in Statement 6⁺: " + MARK + ")", "R1 + 8524")
# the place «8304 + 164)» named by both (the first referee's 2, the second's R2): made once
rep("8304 + 164).", "8304 + 158, Proposition 6 as it stands; as returned 8304 + 164).", "pair 8304 + 164")
# the place «Proposition 6 (164; 128 for n_X = 0)» named by both (the first referee's 1, the second's R3): made once
rep("Proposition 6 (164; 128 for n_X = 0);",
    "Proposition 6 as returned (the cases A and B, with 164, and 128 for n_X = 0; the numbers 158 and 120 that it has now are the second referee's);", "pair Proposition 6 (164; 128)")
# the place in Remark E4 named by both (the second referee's R4, required; the first referee's 6, offered): made once
rep("With ten it fails, by the referee's word (a class that is (2,2,2,2,2) at the next level); I did not count that.",
    "With ten Lemma 10 fails (a class that is (2,2,2,2,2) at the next level): [0, 0, 5, 5, 10, 10, 15, 15, 20, 20] on Z_25 has two signings in N′, those of ten equal signs, bad at 25 only; counted by the second referee at its second look, not by me. Whether the bound of Theorem 11 fails with ten is not known: two multisets with first split (10,4,4) built on that class have |Z(C)| = 8328, by the same count. The first referee, by whose word \"it fails\" stood here as revised, counted at its second look as well: [0, 0, 5, 5, 10, 10, 15, 15, 20, 20, 1, 1] on Z_25 has four signings of N′ and is not 5-free; that count too is not mine.", "pair Remark E4 at ten")
# the second referee's R5 (part 0), word for word
rep('Their required changes are two credits, "Given" lines, the standing of a third referee\'s remark that carries one row, and one sentence of this part;',
    'Their required changes are three credits (two the first referee\'s, one the second\'s), "Given" lines, the standing of a third referee\'s remark that carries one row and of a lemma of R10\'s referees behind the 130 of (10,4,4), and one sentence of this part;', "R5")

# ---------------- OFFERED, all taken word for word
rep("the exact largest value lies between 120 and 126.)",
    "the exact largest value lies between 120 and 126. **The first referee at its second look (offered; its argument, read by nobody else):** case (4) of the proof uses of \"n_Z ≥ 32\" only case G, as case (3) does, and by (0) case G holds for n_Z = 30 too; so for n_Y = 6 and n_Z = 30 the proof of (4) gives 6·30/2 = 90 (N_5) and 72 + 30 + 6 = 108 (N_7) where (2) has 126, and the statement holds with 124 for 126: the row is at most 8428 (8524 without Remark P86′), and the exact largest |S′| lies between 120 and 124.) (**At the last replacements, mine:** I checked that argument line by line against the cases (0) to (4), as I was asked to before taking it: n_Z = 30 is case G by (0); both kinds of case (4) use of n_Z only that X ∪ Y is one full group whose classes have at most six elements, and my enumeration in it is over both lists of sizes; so for n_Z = 30 the kind N_5 again has n_X = 0 and |S′| ≤ 6·30/2 = 90, and the kind N_7 has |T_X| ≤ 72 and |S′| ≤ 72 + 30 + 6 = 108; with the 118 of (1), the 106 of (2) for n_Y ≤ 4, the 124 of (3) and the 112 of (4) the largest is 124. It holds. The statement keeps its 126, which is what both referees read; the 124 has been read by the first referee, whose it is, and by me.)", "first 3 (124)")
rep("Hence |T_X| ≤ 2·16 + 4·10 = 72 and", "Hence |T_X| ≤ 2·16 + 4·10 = 72 (6·10 = 60 if no η′ is constant on X) and", "first 4")
rep("Lemma N12; (★1), (★2); Fact E; Remark E1;", "Lemma N12; (F2); (★1), (★2); Fact E; Remark E1;", "pair (F2) in Remark E2")
rep("(each row with exactly what it is given, and who has read it;",
    "(each row with what it is given beyond the small tools (T18's Tool 1, Q3's (F1), N1's Lemma 8, T14's Fact Q, R16a's (★1), (★2), where a row does not name them), and who has read it;", "first 7")
rep("against Lemma M (η ∈ N_7(U)).", "against Lemma N12 (N_5(U) and N_7(U) are not both non-empty; η ∈ N_7(U)).", "second O1")
rep("(the referee cites T18's proof of Lemma E666 (4), which I did not read)",
    "(the referee cites T18's proof of Lemma E666 (4), which I did not read; by the second referee's second look that proof and that of (5) have \"two of the n are 8 … Then n_c = 0\" for C one full group (6,6,2,2,2) or (8,4,2,2,2), so this remark is their statement for every C)", "second O3")
rep("T18's Rules (R2), (R4) with the numbers of its table, and **T18's Lemma P106**", "T18's Rule (R4) with the numbers of its table, and **T18's Lemma P106** in the place of (R2)", "second O4a")
rep("T18's Rules (R2), (R4) with **T18's Lemma P88**", "T18's Rule (R4) with **T18's Lemma P88** in the place of (R2)", "second O4b")
rep("|Z(C)| ≤ 8468 → 8462 for the 3-split (8,6,4) (and 8430 by Statement 6⁺).",
    "|Z(C)| ≤ 8468 → 8462 for the 3-split (8,6,4) (and 8430 by Statement 6⁺); its last sentence \"|Z(C)| > 8432 only if n_X = 2, …\" is taken out of the statement and stands quoted there.", "second O5")

# ---------------- the matching second numbers (8428, 8524) beside 8430 and 8526, marked in the same way
rep("**and at most 8430 by Statement 6⁺, ADDED AFTER THE REPORTS (the second referee's: |S′| ≤ 126), given Remarks P86′ and N14′**;",
    "**and at most 8430 by Statement 6⁺, ADDED AFTER THE REPORTS (the second referee's: |S′| ≤ 126), given Remarks P86′ and N14′** (8428 with 124 for 126: " + MARK + ");", "8428 in part 0")
rep("without the third 8526 there.", "without the third 8526 there (8524 with 124 for 126 in Statement 6⁺: " + MARK + ").", "8524 in the Given")
rep("≤ **8430** by Statement 6⁺, given also T14's Remark N14′ | Proposition 6; Statement 6⁺ | 8424 |",
    "≤ **8430** by Statement 6⁺, given also T14's Remark N14′ (8428 with 124 for 126: " + MARK + ") | Proposition 6; Statement 6⁺ | 8424 |", "8428 in Theorem 8's row")
rep("without the first 8488, without the second 8526** (8558 without both; with the multiset",
    "without the first 8488, without the second 8526** (8558 without both; 8524 for 8526 with 124 for 126 in Statement 6⁺: " + MARK + "; with the multiset", "8524 in Theorem 8's sentence")
rep("| (8,6,4) | 8304 + s_C ≤ **8462**; **8430** by Statement 6⁺ |",
    "| (8,6,4) | 8304 + s_C ≤ **8462**; **8430** by Statement 6⁺ (8428 with 124 for 126: " + MARK + ") |", "8428 in the table as it stands")
rep('8468, 8468, 8488, 8444 without them".) ∎',
    '8468, 8468, 8488, 8444 without them".) (With 124 for 126 in Statement 6⁺, ' + MARK + ': 8428 for the 8430 of the second row and 8524 for its 8526.) ∎', "8428, 8524 in the proof of Theorem 8")
rep("the largest |S′| for (8,6,4) (between 120 and 126; 158 without Remark N14′)",
    "the largest |S′| for (8,6,4) (between 120 and 126, or 124 by the first referee's offer at its second look; 158 without Remark N14′)", "124 in part 0, not proved")

# ---------------- the account of the readings
rep("part 8 lists every numbered change of the reports with what I did.)**",
    "part 8 lists every numbered change of the reports with what I did.)** **(After the referees' second looks the last replacements were made: the text that they read at those looks is `result.as-at-second-look.md`; the differences since are in `result.changes-after-second-looks.diff`; the end of part 8 lists them.)**", "part 0 head")
rep('they are made (part 8). **Everything marked "ADDED AFTER THE REPORTS", and every sentence changed now, has been read by nobody but me.**',
    'they are made (part 8). (As revised after the first reports this paragraph ended: "Everything marked "ADDED AFTER THE REPORTS", and every sentence changed now, has been read by nobody but me.")\n\n'
    '**Second looks (this paragraph was written after them).** Each referee has taken a second look, a short one, at the text as revised after the first reports: they read the changes and the additions, not the main proofs again; so each statement of the text as returned has been read in full once, at the first look, by the referee of its part. The first referee (its own changes and additions; and, as new, what rests on what the second referee drew: Statement 6⁺, Remarks 5⁺, 12⁺ and 15, Proposition 6 as it stands and Theorem 8\'s table): "Every point holds. Two small replacements are required, both for an old number of Proposition 6 that still stands unmarked; neither touches a statement." "After replacements 1 and 2 the text may stand as it is." The second referee (its own changes and additions; and, as new, Remarks E1 to E4, which the first referee drew, the two credits that I took on the first referee\'s word, and Theorem 8\'s table): "All seven of my changes are made, and my own additions stand as I meant them." "after R1 to R5 the text may stand as it is." The second referee opened the two sources of the credits (T12\'s proof of Lemma N12; T18\'s proofs of Remark E666′ and of Lemma E666 (4), (5)) and found both credits right. What a referee read "as new" it had not drawn itself; what a referee read of its own additions is not an independent reading; the head of each added statement says which referee read it as new, with its verdict in its words. The replacements that the second looks required or offered are made (the end of part 8). **No referee has read the text as it stands after these last replacements, and what was changed at them has been read by no referee as made.** Among it is the first referee\'s offered sharpening of Statement 6⁺ (124 for 126), an argument of its second look that has been read by that referee and by me only.', "part 0 readings")
# heads of the statements and remarks added after the reports
rep("asserted by a program of mine (part 3, the tests added after the reports); read by nobody else.**",
    'asserted by a program of mine (part 3, the tests added after the reports). Second looks: read as new by the first referee ("Remark 5⁺ (s_C ≤ 2): holds."), and by the second, whose it is ("Remark 5⁺: holds. As I meant it, including the step that η′ does not have fourteen equal signs."), which is not an independent reading. (As revised: "read by nobody else".)**', "head Remark 5+")
rep("asserted by a program of mine on built multisets, both kinds of its case (4) among them (part 3); read by nobody else.**",
    'asserted by a program of mine on built multisets, both kinds of its case (4) among them (part 3). Second looks: read as new by the first referee ("Statement 6⁺ (|S′| ≤ 126): holds. I went through (0) to (4) line by line against T14\'s Lemma N14, Remark N14′, T16\'s Statement N10⁺ and Lemma M."), and by the second, whose it is ("Statement 6⁺: holds. Each step of (0) to (4) is as I meant it, and the statement is no wider than the argument."), which is not an independent reading. (As revised: "read by nobody else".)**', "head Statement 6+")
rep("asserted by a program of mine on the referee's multiset with three such unions and on its neighbours (part 3); read by nobody else.**",
    'asserted by a program of mine on the referee\'s multiset with three such unions and on its neighbours (part 3). Second looks: read as new by the second referee ("Remark E1: holds", with one offered replacement, made), and by the first, whose it is ("All four hold, and each statement is no wider than its argument."), which is not an independent reading. (As revised: "read by nobody else".)**', "head Remark E1")
rep("so this remark is their statement for every C); asserted by a program of mine (part 3); read by nobody else.**",
    'so this remark is their statement for every C); asserted by a program of mine (part 3). Second looks: read as new by the second referee ("Remark E2: holds", with two offered replacements, made), and by the first, whose it is ("All four hold, and each statement is no wider than its argument."; of the case (6,6,0,0,0): "This gives N′ = ∅ outright there."), which is not an independent reading. (As revised: "read by nobody else".)**', "head Remark E2")
rep("checked by me; asserted by a program of mine (part 3); read by nobody else.**",
    'checked by me; asserted by a program of mine (part 3). Second looks: read as new by the second referee ("Remark E3: holds."), and by the first, whose it is ("All four hold"), which is not an independent reading. (As revised: "read by nobody else".)**', "head Remark E3")
rep('asserted by a program of mine (part 3, the family "nine"); read by nobody else.**',
    'asserted by a program of mine (part 3, the family "nine"). Second looks: read as new by the second referee ("Remark E4: holds with a replacement", which is made below), and by the first, whose it is ("All four hold"), which is not an independent reading. (As revised: "read by nobody else".)**', "head Remark E4")
rep("(its 5.5; by its report its copy B's); checked by me; read by nobody else.**",
    '(its 5.5; by its report its copy B\'s); checked by me. Second looks: read as new by the first referee ("Remark 12⁺: holds."), and by the second, whose it is ("Remark 12⁺: holds."), which is not an independent reading. (As revised: "read by nobody else".)**', "head Remark 12+")
rep("not counted again by me; read by nobody else.**",
    'not counted again by me. Second looks: read as new by the first referee, who counted again ("Remark 15: holds; the counts agree with mine.": the best multiset of each family, and the first family whole), and by the second, whose it is ("Remark 15: holds."), which is not an independent reading. (As revised: "read by nobody else".)**', "head Remark 15")
rep("So: |Z(C)| ≤ 8468 given Remarks N14′ and P86′;",
    '(Second looks: this table was read as new by both referees: "Theorem 8\'s table as it stands: holds.", the first, with the offered replacement of "exactly", made in its head; "Theorem 8\'s table as it stands: holds", the second, with the offered replacement for the rows of Lemmas P106 and P88, made. As it stands after the last replacements it has been read by no referee.) So: |Z(C)| ≤ 8468 given Remarks N14′ and P86′;', "table readings")
rep("With one more remark the row is at most 8430: Statement 6⁺.)",
    'With one more remark the row is at most 8430: Statement 6⁺ (8428 under the mark that stands there). Second looks: the proposition as it stands was read as new by the first referee ("Proposition 6 as it stands (158 and 120): holds."; it counted |S′| = 120 for the multiset on Z_15), and by the second, whose numbers they are ("The statement and the proof of Proposition 6 are right").)', "Proposition 6 readings")
rep("I had read those proofs only to their first paragraphs.",
    'I had read those proofs only to their first paragraphs. Second looks: the second referee opened T12\'s proof of Lemma N12 and T18\'s proofs of Remark E666′ and of Lemma E666 (4), (5): "The two credits: both right."', "credits readings")
rep("### Tests added after the two referees' reports (read by nobody)",
    "### Tests added after the two referees' reports (at the second looks the first referee read the head paragraphs and the block of the enumerations, the second the correcting paragraph and the output of `enum_after.py`; the rest has been read by nobody)", "part 3 heading")
rep("0. **(After the reports.) What is added now and has been read by nobody,** most doubtful first:",
    "0. **(After the reports.) What was added then** (read since at the second looks, each addition as new by the referee that had not drawn it: part 0 and the heads in part 1), most doubtful first, as I listed it when nobody had read it:", "part 6 item 0")
rep("## 8. Changes after the two referees' reports (read by nobody)",
    "## 8. Changes after the two referees' reports (at its second look each referee looked at its own changes as made: \"made as asked; hold\", \"made otherwise, and that is fine\", the first; \"All seven of my changes are made\", the second), and the last replacements after those looks (read by no referee as made)", "part 8 heading")

rep("Remarks E1, E2, E3: nobody but me. |", "Remarks E1, E2, E3: the second referee at its second look, as new (\"holds\" for each); the first, whose they are. |", "cell (6,6,6)")
rep("Remark 5⁺: nobody but me. |", "Remark 5⁺: the first referee at its second look, as new (\"holds\"); the second, whose it is. |", "cell (10,4,4)")
rep("The changed numbers and Statement 6⁺: nobody but me. |", "The changed numbers and Statement 6⁺: the first referee at its second look, as new (\"holds\" for each); the second, whose they are. The 8428: the first referee, whose it is, and me. |", "cell (8,6,4)")
rep("Statement 6⁺ (the row (8,6,4) at most 8430);", "Statement 6⁺ (the row (8,6,4) at most 8430; 8428 with 124 for 126: " + MARK + ");", "8428 in part 0, added")
rep("Not done: the largest |S′| for (8,6,4), between 120 and 126.", "Not done: the largest |S′| for (8,6,4), between 120 and 126 (124 by the first referee's offer at its second look).", "124 in part 7")
rep("find the largest |S′| for (8,6,4) between 120 and 126.", "find the largest |S′| for (8,6,4) between 120 and 126 (124 by the first referee's offer at its second look).", "124 in part 8")
rep("(role W18; revised after two referees' reports)", "(role W18; revised after two referees' reports; last replacements after their second looks)", "title")
s = s.rstrip('\n') + '\n\n' + open('p6-second-looks.md', encoding='utf-8').read()
open('result.md', 'w', encoding='utf-8').write(s)
print(len(log), 'replacements made:'); print('; '.join(log))
