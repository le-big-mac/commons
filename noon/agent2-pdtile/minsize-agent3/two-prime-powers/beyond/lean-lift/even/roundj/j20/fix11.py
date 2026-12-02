# edits of result.tmpl.md after the two referees' reports, fourth batch (the list of what is newer; part 7)
p = 'result.tmpl.md'
s = open(p, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
rep("and prints those that do not (the year and this text's own count of words); that is printed,",
    "and prints those that do not (as it stands: this text's own count of words); that is printed,")
rep("- *Blocks set in this text and not whole in the copy as at the second looks* (10 of the 33 set):",
    "- *Blocks set in this text and not whole in the copy as at the second looks* (10 of the 35 set; the same ten as in the text as returned, and by its report referee j20a's program finds the same ten):")
rep("- *Whole there:* the 23 other blocks set, among them T20-A20-returned, T20-values, the four of Lemma N20, R16a-R20, R16a-R20p, R16a-R20pp, R866-n14, R866-30, R866-item1, the table of roads and the \"Given\" lines of R1064, R1244-R, R1244-O12 and R884-V.",
    "- *Whole there:* the 25 other blocks set, among them T20-A20-returned, T20-values, the four of Lemma N20, R16a-R20, R16a-R20p, R16a-R20pp, R16a-W20ppp, R866-n14, R866-30, R866-item1, the table of roads and the \"Given\" lines of R1064, R1244-R, R884-V, and the two statements O12⁺ (R1244-O12, R1064-O12: whole at the second looks and not as returned, each with its bracket on what a report changed).")
s = s.rstrip("\n") + """

## 7. Changes after the two referees' reports (read by nobody)

Every numbered change of the two reports and every missing item, with what I did. "Looked up" means: at the source named, by a program of this folder or by a search whose stem the text gives. Where the two reports ask for the same thing it is made once. No number of Theorem J20 changed.

**Referee j20a** (`../report-referee-j20a.md`).

1. *"No text gives a row with two of them dropped together" (false).* Made as asked, in words of my own after looking both rows up: part 4, under the table, row by row, with what was searched for the other rows. The same as referee j20b's 2.
2. *The list of statements whose failure would open a row.* Made as asked: (a) Lemma C is no longer listed without "either … or"; (b) the 6 and the 12 are told as rooms of the 2076 of (c), and the room 130 of the 2178 on road 0 of (10,6,4), the referee's own sum, is formed again and marked as its own. The same as referee j20b's 13.
3. *Proposition B′ under six closed rows, not four; T15's head cut.* Made as asked: first sentence, part 0, parts 3 and 4. My program adds that the number is looked up, without binding, in three more rows. The head is quoted to "(its (a))" and with its clause on who read it.
4. *NP(18) stands in the formulas of eight closed rows.* Made as asked, with the credit as the report gives it (seven rows T20's third referee's, looked up in that report; (17,2,1) referee j20a's); my program finds the eight and that the number binds in none.
5. *"Do the row texts take any?"* Made as asked: the heading and the answer are "a joined value"; the values for fewer elements that the row texts take from single texts are listed, each looked up in its "Given".
6. *The two wordings of Lemma N20 (b) for (8,6,6).* Made, in one point otherwise: check (c) and a new row of the table of part 4 tell the form that Theorem R866 takes and where the step stands. NOT taken: the report's sentence that the stem "wording" stands in none of the four row texts; by my search it stands in each, of other things; what is so is that "two wordings" and "> 1024" stand in none of the four, and that the proof of Theorem R866 has the step in one clause, which the text now quotes.
7. *The standing of the 146; block R1244-O12 cut.* Made as asked: the block is set whole; R1064's statement of the same name is set beside it; T12's sentence is looked up at its source; both standings are told and neither is settled.
8. *Row (15,5): the 2796.* Made as asked (the sentence is quoted in the table of part 4).
9. *Table of forms.* Made as asked: R1244's Theorem R⁺ (as returned) and Remark N16″, R866's Remark S1 and item (ii) are in the table; item (iii) is told in R866's words, here, in part 3 and in part 5, clause 6.
10. *"None joined" for β(2), …, β(17).* Made as asked: part 3 says which titles I looked at and that for β(2), β(3), β(4) I have the briefs' word and one line of a referee's table.
11. *Two labels of check (f).* Made as asked (the line numbers looked up).
- *"What a reader of Theorem J20 must be told about the values for fewer elements"*: taken into part 3 (that the conclusion of Remark 18 as it stands is a replacement made after the second looks; that T18's Theorem A18 is itself given β(2), …, β(17) and Proposition B′; T19's Lemma B19 in the list of part 4).
- *Missing items.* M1 (T16's Lemma S8 under (10,8,2)): made, a row of the table; whether the proof of Lemma P108 uses the case of S8 that rests on T12's proof is checked by nobody. M2: change 8. M3: change 3. M4 (the form of Lemma N20 in Theorem R866; "(R4) with its proof"): made, a row of the table and check (c). M5 (two steps of T20's proofs repeated in R884): made, in the table. M6 (R10's Statement O10⁺ as returned): made, in the table. M7 (what Lemma P126 takes): made, a row of the table and the list.
- *The referee's own sums* (unread by its word): the room 130 and the row (15,3,2) without Lemma 15s (25242): both formed again (`sums20.out` (j7), `rows44.out`) and marked as its own.

**Referee j20b** (`../report-referee-j20b.md`).

1. *The sentence on item (a) of Lemma N20 (wrong).* Made as asked, with one thing otherwise: the sentence on the 128 that the report gives as T20's words is, at the source, T20's first referee's, quoted in T20's part 0; the text says so.
2. The same as referee j20a's 1; made once.
3. *Three footings of the record row.* Made: three rows of the table of part 4 ((O⁺c); T16's Statement N14⁺; what the two authors are least sure of, with the referee's sum 34460 formed again and marked as its own), and the sentence that the two tellings share everything but the step.
4. *Check (d) wider than it shows.* Made as asked: part 0 (d) and check (d) name the edge R16a → R16b.
5. *"No text says … how many".* Made, otherwise: R16a's count of 210 of 3150 is quoted, and the text says what I did not search.
6. *T15's head cut.* Made as asked (as j20a's 3).
7. *The head of the theorem, (2).* Made as asked: "(F1) for the two wordings", and that the texts' "attained" is a count.
8. *"219160 is the corollary's".* Made as asked: it is the box's sum, 184756 + the corollary's 34404; the stem is in none of the seven final texts (my search).
9. *"What each author changed last".* Made as asked, with R16a's words on its third look.
10. *"With one definition of the first split".* Made as asked.
11. *The check of the numbers is printed, not asserted.* Made as asked.
12. *Offered: item (ii) of Theorem R866⁺ is enough.* Taken; formed again (`sums20.out` (j3)).
13. The same as referee j20a's 2 (b); made once.
- *Missing among what the closing of (16,2,2) rests on*: all four items made (change 3).
- *The referee's own arguments and sums* (unread by its word): the closing of the record row from two statements as returned: looked up in both copies as returned, formed again, written out as **Remark J1** (part 1), and point (1) of the first sentence is worded by it; the lower thresholds: formed again, **Remark J2** (part 3); the line on the modulus: **Remark J3** (part 3), with a step of mine for its "if" and a look at the two multisets.
- *Its section 5* (sentences for the coordinator's note): nothing changed for it, as the coordinator's message says.

**Numbers that changed in what the text tells** (none in Theorem J20): the closed rows under which Proposition B′ stands: six for four; the rooms 6 and 12: now of the 2076, not of the 2178; the threshold 219160 of part 3, point 3: now given item (ii) (34402) where it was given item (iii) (34300); the counts of my programs' own material: 56 cut blocks for 48, 66 equalities for 58, 35 blocks set for 33. New numbers, each a text's or a sum formed by a program: 34404 as the sum of Remark J1; 34376, 219154 and 219142 (Remark J2); 2835 as a divisor of the modulus (Remark J3); 130; 25242; 34460; 34604; 34266 and 219022 (R1244's Theorem R⁺); 34406 (R866's Remark S1).

**Remarks added, and whose they are:** Remark J1, Remark J2 and Remark J3 are referee j20b's (in J3 one step is mine); each is marked in its head and has been read by nobody.

**A fault of form that no referee named:** in the tables of my own words the bars inside a cell (as in |N′(B)|) broke the cells; `assemble20.py` now writes them so that they stay inside their cell.

**What I could not do or did not do:** whether the proof of T20's Lemma P108 uses the case (5,3) of T16's Lemma S8; the room of the 2178 in Theorem R866 as returned; the numbers of T20's "Given" against their sources; a search of the seven texts for further sums with two statements dropped; any proof, that of Remark W20‴ among them, on which Remark J3 leans.
"""
open(p, 'w', encoding='utf-8').write(s + "\n")
print("fourth batch ok")
