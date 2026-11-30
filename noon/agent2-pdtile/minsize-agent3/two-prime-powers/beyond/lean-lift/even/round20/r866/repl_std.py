"""R866, the last replacements, second part: the sentences on who has read what, brought up to date; the new lines of parts 0, 3, 4, 5, 6, 7, 8.
Every quotation of a referee is asserted to stand in its second-look report (the marks ** set aside).  usage: repl_std.py HH:MM"""
import sys
END = sys.argv[1]
T = open('result.md').read()
RA2 = open('/home/agent3/lean/lift-check/even/round20/report-referee-r866a-2.md').read().replace('**', '')
RB2 = open('/home/agent3/lean/lift-check/even/round20/report-referee-r866b-2.md').read().replace('**', '')
def qa(s): assert s in RA2, s; return '"' + s + '"'
def qb(s): assert s in RB2, s; return '"' + s + '"'
n = 0
def rep(old, new):
    global T, n
    assert T.count(old) == 1, (old[:70], T.count(old)); T = T.replace(old, new); n += 1
E, F, G, TH = qa("(e): holds."), qa("(f), Claims K′ and K without T14's Lemma R14: hold."), qa("(g), the twelve elements without N12's added sentences: holds."), qa("Theorem R866⁺ (i) to (iv): hold.")
PROBE = qa("(e) is probed from far below: the largest |S′| I met with one large union is 120.")
OWN_B = qb("Each step is sound as written, and no statement is wider than its proof. This is not an independent reading.")
L5A = qa("The author's argument for (a), read as new, is a proof:")
MAY_A = qa("May it stand? Yes: my part, Remarks L1 to L5, Lemma S866⁺ (e), (f), (g) and Theorem R866⁺ may stand as they are after R1 to R7.")
MAY_B = qb("After replacements 1 to 16, my part (Fact X14, Lemma S866, Theorem R866, the Corollary), my additions as the author wrote them out (Lemma S866⁺, Theorem R866⁺) and what I read as new (Remarks L1 to L5) may stand as they are.")
NOF = qb("Nothing fails. Every bound of the text holds on the multiset with 218824, which my counter also gives.")
L3B, L5B = qb("holds with replacements 11 and 12"), qb("holds with replacement 13")
L3A = qa("The looseness was in my own report (\"448 at equal levels\"). The proof has it right.")
L3F = qb("\"At most 448 if all levels are equal\" is false as worded.")
# ---- the title
rep("(role R866; revised after two referees' reports)", "(role R866; revised after two referees' reports, and by their replacements after their second looks)")
# ---- part 0
rep("Two referees have read the text as returned, each alone, each briefed to assume that it is wrong, one look each so far.",
    "Two referees have read the text as returned, each alone, each briefed to assume that it is wrong; each has since taken a second look, at the text as revised, and has there read as new what the other drew (as revised this sentence ended \"one look each so far\"). At the first looks:")
rep("**Everything marked \"ADDED AFTER THE REPORTS\" (Lemma S866⁺, Theorem R866⁺, Remarks L1 to L5, and their tests) is the referees' in substance, was written out, checked and tested by me, and has been read by nobody.**",
    "Everything marked \"ADDED AFTER THE REPORTS\" (Lemma S866⁺, Theorem R866⁺, Remarks L1 to L5, and their tests) is the referees' in substance and was written out, checked and tested by me (as revised this sentence ended: \"and has been read by nobody\").\n\n"
    "**The second looks.** The first referee: " + MAY_A + " The second: " + NOF + " and " + MAY_B + " Their replacements are made (part 8); one of them corrects a clause that was false as worded, in Remark L3 (" + L3F + " the second; " + L3A + " the first, whose remark it is). "
    "**Which added pieces were read as new by a referee other than the one who drew them.** Lemma S866⁺ (e), (f), (g) and Theorem R866⁺ (i) to (iv), the second referee's, were read as new by the first: " + E + " " + F + " " + G + " " + TH + " Of its test: " + PROBE + " The second referee, of its own statements as I wrote them out: " + OWN_B + " "
    "Remarks L1 to L5, the first referee's, were read as new by the second: L1, L2 and L4 hold as written, L3 " + L3B + ", L5 " + L5B + " (the table of its section (4)); the first referee, of its own, in section (2) of its report, and of my proof in Remark L5: " + L5A + " "
    "**Not read as new by another referee:** clause (v) of Theorem R866⁺ (the second referee's) and Remark S1 (the first referee's), both new at the second looks; each has been read by the referee who drew it and by me, and a short look at each by the other referee follows. Each second look says in its last section what it did not read. "
    "What I changed at the last replacements (the replacements themselves, the notes after clause (v) and after Remark S1, the Corollary as redrawn, these sentences on who has read what, the new lines of parts 3 to 8) is read by the coordinator against the reports by program, (v) and Remark S1 once more by a referee, and the rest by nobody else.")
rep("**Theorem R866⁺ (added):** 27232 + 4544 + 468 + 2178 = 34422 given only |N′(B)| ≤ 2178; 34300 given Lemma N20 as returned; 34020 exactly under (4,4,4,4,4).",
    "**Theorem R866⁺ (added):** 27232 + 4544 + 468 + 2178 = 34422 given only |N′(B)| ≤ 2178; 34300 given Lemma N20 (as returned, and as it stands in the table text's final form); 34020 exactly under (4,4,4,4,4); and, new at the second looks: 34272 given also the final table text's Remarks R1 and R2 (clause (v), the second referee's); and by Remark S1 (the first referee's) |S′| ≤ 452 for every multiset of the row, so 34406 in place of 34422, and exactly 34068 under (12,2,2,2,2) given Remark R2.")
rep("So |S′| ≤ 468 for every multiset of the row.", "So |S′| ≤ 468 for every multiset of the row (452 by Remark S1, new at the second looks).")
rep("It was revised after the two reports between 10:03 UTC (the time written by my first command of the revision into `start-revision.txt`) and 10:25 UTC (by command, when this text was put together).",
    "It was revised after the two reports between 10:03 UTC (the time written by my first command of the revision into `start-revision.txt`) and 10:25 UTC (by command, when that text was put together). The last replacements, after the two second looks, were made between 10:48 UTC (the time written by my first command into `start-last.txt`) and " + END + " UTC (by command, when the replacements were applied).")
# ---- part 1: the "Given", the heads of the added statements
rep("**unrefereed when this text was returned, Lemma N20** in this form", "**unrefereed when this text was returned and final since, with the same numbers, after three referees' two looks each, Lemma N20** in this form")
rep("### Statements ADDED AFTER THE REPORTS (each is a referee's; written out, checked line by line and tested by me; read by nobody else)",
    "### Statements ADDED AFTER THE REPORTS (each is a referee's; written out, checked line by line and tested by me; at the second looks each was read as new by the other referee, except clause (v) of Theorem R866⁺ and Remark S1, which are new at the second looks: part 0)")
rep("tested by me (part 3); read by nobody else.** *Given: what Lemma S866 is given;",
    "tested by me (part 3); read since, as new, by the first referee at its second look (" + E + " " + F + " " + G + "; of its test: " + PROBE + "), and by the second referee, whose statements they are (" + OWN_B + ") (at the second looks: \"read by nobody else\").** *Given: what Lemma S866 is given;")
rep("the second referee's (its E4); checked by me; read by nobody else.**",
    "the second referee's (its E4); checked by me; (i) to (iv) read since, as new, by the first referee at its second look (" + TH + "), and by the second, whose they are (not an independent reading); clause (v), added at the second look, is the second referee's and has been read by it and by me only (at the second looks, of (i) to (iv): \"read by nobody else\").**")
rep("written out and checked by me; tested by me (part 3); read by nobody else.** *Given: Lemmas L6, L8, III866 with their proofs; Lemma K6",
    "written out and checked by me; tested by me (part 3); read since, as new, by the second referee at its second look (L1: holds as written), and by the first referee, whose remark it is (" + qa("L1: holds.") + "), which is not an independent reading (at the second looks: \"read by nobody else\").** *Given: Lemmas L6, L8, III866 with their proofs; Lemma K6")
rep("the first referee's (its E2); written out and checked by me; tested by me (part 3); read by nobody else.**",
    "the first referee's (its E2); written out and checked by me; tested by me (part 3); read since, as new, by the second referee at its second look (L2: holds as written), and by the first referee, whose remark it is (" + qa("L2: holds, with replacement R7") + "), which is not an independent reading (at the second looks: \"read by nobody else\").**")
rep("proved here without that proof; tested by me (part 3); read by nobody else.**",
    "proved here without that proof; tested by me (part 3); read since, as new, by the second referee at its second look (L5 " + L5B + "), and by the first referee, whose remark it is, who read my proof of (a) as new (" + L5A + ") (at the second looks: \"read by nobody else\").**")
rep("has |III \\ F_0| ≤ 6·752 = 4512 (T20 as returned: 4896).",
    "has |III \\ F_0| ≤ 6·752 = 4512 (T20 as returned: 4896). (**The clause on 448 was false as worded** at the second looks, \"at most 448 if all levels are equal;\", and is changed at the last replacements in the first referee's words (its R5; the second's 11 asks for the same place): " + L3F + " (the second referee); " + L3A + " (the first, whose remark it is). The pair that both name, [0,0,0,0,1,1,2,2] with eight equal elements on Z_9, has 560 pairs and one level: counted by me before the change (part 3). The \"Given\" is the second referee's replacement 12. Read as new by the second referee at its second look: L3 " + L3B + ".)")
# ---- part 6 and part 7
rep("**After the reports** (two referees, one look each, found no gap in the text as returned; what follows concerns what I added, which nobody has read).",
    "**After the reports** (two referees, one look each, found no gap in the text as returned; what follows concerned what I added, which nobody had read when this list was written. At the second looks each addition was read as new by the other referee and none failed: part 0; one clause of Remark L3 was false as worded and is changed. **New at the second looks and to be attacked first: clause (v) of Theorem R866⁺ (it takes three numbers of the final table text's Remarks R1 and R2, whose proofs neither its referee nor I read) and Remark S1 (its step \"η′ … is constant (K′)\" and the unwritten step that X is the four classes of two).**)")
rep("With the table text's new Remark R1 (1906, read by nobody but its author's referee) the last case would fall further; I did not use it.",
    "With the table text's Remark R1 (1906; when this was written, read by nobody but its author's referee; in the final table text read as new by its second referee) the last case falls further: clause (v) of Theorem R866⁺, added at the second look, uses it.")
rep("(6) No second referee's program was run by me, and the referees have not read the additions.",
    "(6) No second referee's program was run by me. (As revised this line ended: \"and the referees have not read the additions\"; they have since, at their second looks: part 0.)")
# ---- part 8, heading and one line
rep("## 8. Changes after the two reports, by report and number", "## 8. Changes after the two reports, and after the two second looks, by report and number")
rep("the title carries \"given T20's Lemma N20 (unrefereed)\".", "the title carries \"given T20's Lemma N20 (unrefereed)\" (since the second looks, by the second referee's replacement 6: \"given T20's Lemma N20\").")
open('result.md', 'w').write(T)
print('sentences brought up to date: %d; quotations checked against the two second-look reports' % n)
