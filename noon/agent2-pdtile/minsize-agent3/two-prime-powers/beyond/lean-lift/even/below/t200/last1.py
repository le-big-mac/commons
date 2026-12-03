# last1.py -- the last replacements in the source text after the referees' second looks: every old piece must stand
# exactly as often as stated.
p = 'text200.src.md'
s = open(p, encoding='utf-8').read()
E = []
def ch(old, new, n=1):
    E.append((old, new, n))

# title, first sentence
ch("(role T200 of the round \"below\"; revised after two referees' reports)",
   "(role T200 of the round \"below\"; final: revised after two referees' reports and after their second looks)")
ch("(themselves given lemmas of the limit texts, two lemmas of `kpairs/p2`, and of J's text only Lemma J1 (i), (F2) and one line of (J3);",
   "(themselves given lemmas of the limit texts and, from 38 on, the tail number, which by sa is the sum of a number that \"@@QSATAIL1@@\" and of one that a program gives; two lemmas of `kpairs/p2`; and of J's text only Lemma J1 (i), (F2) and one line of (J3);")
ch("(I°) GIVEN the same with NP°(m) in the place of NP\\*(m) at every even m from 26 to 200, that is:",
   "(I°) GIVEN the same, without the two lemmas of `kpairs/p2` and without the line of (J3), with NP°(m) in the place of NP\\*(m) at every even m from 26 to 200, that is:")
ch("revised after their reports on 3 December 2026 (part 12), with no number changed; what is changed or added at the revision, the line for NP°(m) and the remarks that take up the referees' own findings among it, has been read by nobody; not in Lean, read by no person.**",
   "revised after their reports on 3 December 2026 (part 12), with no number changed; the text as revised (`result.as-at-second-look.md`) was read by the same two referees at short second looks, where the new line for NP°(m), the step (ii′) of the proof, stands with both, and neither required a number or a bound of a numbered statement to change; revised once more after those looks (part 13); what is changed or added after the second looks has been read by nobody; not in Lean, read by no person.**")

# part 0
ch("**Added at this revision, read by nobody:** the step (ii′)",
   "**Added at the first revision** (as at the second looks this list was headed \"read by nobody\"; the next paragraph tells what the second looks read): the step (ii′)")
ch("part 12; and every changed sentence.\n\n1. **Both statements close",
   "part 12; and every changed sentence.\n\n*Second looks, and the last replacements.* Both referees took a second look at the text as revised (frozen for them as `result.as-at-second-look.md`), each also reading as new what was made of the other's findings. Referee ta, in its words: \"@@Q2TA@@\" It finds its changes made, formed the 23 runs of Remark S and the table of quotients again, held the statement lines as returned against the revised ones by program, and required four changes; one corrects a digit of its own first report that the text carried. Referee tb, in its words: \"@@Q2TB@@\" It read the step (ii′) as new at (H) of R's Facts and at the two definitions of N′ (\"@@Q2TBSAME@@\"), says that I was right in two of the three wordings that I did not take and that the third held at a place of sa that it had not named, and required four changes; two correct wordings of its own first report that the text carried. Neither required a number or a bound of a numbered statement to change. Each second look was short (by the coordinator's files the reports came back 7 and 6 minutes after the referees were asked), and each report says at its end what was not read (among it: by referee ta, \"Given\" (1), (2), (4) and parts 4, 5, 9 to 12 beyond the places that its searches showed; by referee tb, the unchanged parts of the text beyond what its searches met). The second reports are `../report-referee-t200-ta-2.md` and `../report-referee-t200-tb-2.md`; the differences since those looks are `result.changes-after-second-looks.diff`. All required changes of the second reports are made (part 13). **No number of a numbered statement has changed; two numbers of the table of quotients changed in their last digit** (the closing bound, now rounded down: @@K:XMAX200@@ at 200 and @@K:XMAX150@@ at 150, for the nearest values 0.254882 and 0.255405). **What I changed after the second looks (the changes listed in part 13, and the lines marked \"added after the second looks\") has been read by nobody, and will be read by nobody unless a further look reads it.**\n\n1. **Both statements close")
ch("where a size closes while it is at most 0.254882 at 200; in (I°) the top row (m − 4, 2, 2) sits at the fixed point of its own recursion; in (I\\*) the second row at 200 is (196,2,2), close below the top row (188,6,6), so the top row of (I\\*) should be expected to change beyond 200.",
   "where a size closes while it is at most @@K:XMAX200@@ at 200 (rounded down; as at the second looks \"0.254882\", the nearest value, which is not a bound: referee ta's change 4); at 200 the quotient of (I°) agrees with the fixed point of its top row (m − 4, 2, 2) to the sixth place (0.200148 against 0.200149), and at the other sizes from 170 on it lies above it by at most @@K:FIXHI@@ (as at the second looks: \"the top row (m − 4, 2, 2) sits at the fixed point of its own recursion\", which was shown at 200 only: referee tb's change 3); in (I\\*) the second row at 200 is (196,2,2), below the top row (188,6,6) by 0.000436 of Z(200), after 0.001285 of Z(150) at 150, so that, by referee ta, the top row of (I\\*) should be expected to change beyond 200 if NP\\*(m)/Z(m) stays near 0.0117 (the forecast and its condition are the referee's).")
ch("of the three statements for these sizes (I°) takes least.",
   "(I°) takes less than (I\\*): the same list without Lemma J (ii), Lemma J′ and the line of (J3); in the place of Theorem V (a), which T26 (I) takes, it takes sa's list, and whether every item of that list also stands under Theorem V (a) nobody looked up (as at the second looks: \"of the three statements for these sizes (I°) takes least\", which was shown against (I\\*) only: referee tb's change 1).")
ch("and put together again at @@DATE@@.",
   "and put together again at @@DATE1@@. The last replacements after the second looks: from @@STAMPLAST@@ (the stamp of the first file of that step, `look4.py`), put together at @@DATE@@.")

# (3*) and part 7: referee sac's second program
ch("Of a second program sa says: \"@@QSASAC@@\" (that sentence is about sa's text as returned, whose NP\\*(36) was 117524274 and which had no second row).",
   "Of a second program sa says, of its text as returned (whose NP\\*(36) was 117524274 and which had no second row): \"@@QSASAC@@\"; and of its final table, in its part 0, item 7, of referee sac's second look: \"@@QSASAC2@@\", and: \"@@QSANONUM@@\" (The two last quotations added after the second looks: referee tb's offered point, each found once in sa; read by nobody.)")
ch("Whether a second program has formed the final table is not said in what I read of sa.",
   "Of the final table sa's part 0, item 7 says, of referee sac's second look: \"@@QSASAC2@@\", and: \"@@QSANONUM@@\" (Added after the second looks, in the place of \"Whether a second program has formed the final table is not said in what I read of sa\": referee tb found the place, and I looked both sentences up, one place each; so the wording of its first report that I did not take holds at a place of sa that it had not named; read by nobody.)")

# (ii')
ch("ADDED AFTER THE REPORTS, on the word of both referees and of the coordinator; read by nobody).**",
   "ADDED AFTER THE REPORTS, on the word of both referees and of the coordinator; as at the second looks: \"read by nobody\"; read at those looks by both referees, with whom it stands: part 0).**")
ch("and sa's N′(B) is the object of R's N′ (sa: \"@@QSANP@@\", there \"From T24\").",
   "and sa's N′(B) is the object of R's N′ (sa: \"@@QSANP@@\", there \"From T24\"). *Added after the second looks (both referees, each alone, by their second reports their own; held side by side by me; read by nobody):* R's N′(A) is N(A) \\ F_0(A), with N(A) the signings \"@@QRNDEF@@\"; a signing that is bad at e = 1 has sum 0, so R's \"e = 1 included\" adds nothing outside F_0, and a signing outside F_0 lies in N(A) exactly if it is bad at some divisor e > 1 of n prime to 3, which is sa's definition: the two are the same set for every multiset on every odd modulus. *Given:* the two definitions, and that \"bad at 1\" means that the signs add up to 0. *It does not reach* anything but the identity of the two sets.")

# table of quotients
ch("every number below formed again by my `rev200.py` (`rev200.out`); read by nobody but its referee and me.**",
   "every number below formed again by my `rev200.py` (`rev200.out`); as at the second looks: \"read by nobody but its referee and me\"; part 0 tells what the second looks read; two digits, the head of (2) and the lines marked \"added after the second looks\" are changed or added after those looks and read by nobody.**")
ch("| the largest O(m)/Z(m) at which a size closes | @@J:star:XMAX@@ | the same numbers |",
   "| O(m)/Z(m) up to which a size closes (the largest such quotient, rounded down) | @@K:XMAX150@@ at 150, @@K:XMAX200@@ at 200 | the same numbers |")
ch("The room in these terms at 200 is 0.254882 − @@J:star:OZ200@@ in (I\\*) and 0.254882 − @@J:circ:OZ200@@ in (I°); by the referee the bound 0.254882 goes on falling to the limit √(π/2) − 1 = 0.253314 (the limit is the referee's; I did not form it).",
   "The room in these terms at 200 is at least @@K:XMAX200@@ − @@J:star:OZ200@@ in (I\\*) and @@K:XMAX200@@ − @@J:circ:OZ200@@ in (I°). (As at the second looks the bound read \"0.254882\" at 200 and \"0.255405\" at 150, the nearest values, which are not bounds: the largest quotients at which a size closes are @@K:XMAX200_9@@… and @@K:XMAX150_9@@…; referee ta's change 4, of its own first report: \"@@Q2TAROUND@@\"; formed again and rounded down by `last200.py`.) *Added after the second looks (referee ta's, by its second report its own; formed again; read by nobody):* the bound falls at every even step from 26 to 400 (@@K:XMAXfalls@@); by the referee it falls towards the limit √(π/2) − 1 = 0.253314 (the limit is the referee's; I did not form it).")
ch("(2) *In (I°) the top row (m − 4, 2, 2) sits at the fixed point of its own recursion.* At 200, in parts of Z(200):",
   "(2) *At 200 the quotient of (I°) agrees with the fixed point of its top row (m − 4, 2, 2) to the sixth place (0.200148 against 0.200149); at the other sizes from 170 on it lies above it by at most @@K:FIXHI@@.* (As at the second looks this head read \"In (I°) the top row (m − 4, 2, 2) sits at the fixed point of its own recursion\", which was shown at 200 only: referee tb's change 3, in its words. Its check, by its second report its own, formed again by `last200.py`, read by nobody: at the @@K:FIXN@@ sizes from 170 to 200 the quotient minus the fixed point of the size is, at m = @@K:FIXLIST@@.) At 200, in parts of Z(200):")
ch("while this row stays on top and NP°(m)/Z(m), |E|/Z(m) and S′/Z(m) stay where they are, O(m)/Z(m) stays near 0.2001, which is 0.0547 below the bound at 200.",
   "while this row stays on top, NP°(m)/Z(m), |E|/Z(m) and S′/Z(m) stay where they are and the factor 4·Z(m − 4)/Z(m), 0.252532 at 200, stays (the last condition added after the second looks: referee tb's offered point), O(m)/Z(m) stays near 0.2001, which is 0.0547 below the bound at 200.")
ch("(3) *In (I\\*) the top row should be expected to change beyond 200.* At 200: @@J:star:SEC200@@; at 150 the same two rows stood @@J:star:GAP150@@ apart in these units.",
   "(3) *In (I\\*) the top row should be expected to change beyond 200 if NP\\*(m)/Z(m) stays near 0.0117 (the forecast and its condition are referee ta's; the condition added after the second looks).* At 200: @@J:star:SEC200@@; at 150 the rows of the same two kinds, (138,6,6) and (146,2,2), stood @@J:star:GAP150@@ apart in these units.")
ch("In the referee's words: \"so a reader beyond 200 should expect the top row of (I\\*) to change\".",
   "In the referee's words: \"so a reader beyond 200 should expect the top row of (I\\*) to change\". *Added after the second looks (referee ta's, by its second report its own; formed again by `last200.py`; read by nobody):* at the tenth sizes from 150 to 200 this distance is @@K:GAPTEN@@; it does not fall at every even step (not at @@K:GAPNOTFALL@@).")
ch("and what NP(m)/Z(m) and U(r)/M(r) do beyond 200 is not this text's.",
   "and what NP(m)/Z(m) and U(r)/M(r) do beyond 200 is not this text's.\n\n**An experiment beyond 200, under an assumption that no text states. ADDED AFTER THE SECOND LOOKS: referee ta's run, by its second report its own; formed again by my `last200.py` (function A alone); read by nobody; not a statement about any size above 200.** *Assume* that NP(m)/Z(m) keeps its value of 200 for the even m from 202 to 300 (in my run NP(m) := 2·⌊NP(200)·Z(m)/(2·Z(200))⌋; no text gives this: sa's table ends at 200). Take U(r) of R's Statement 3 for the odd r from 201 to 299 and carry the rules on. Then, in (I\\*): sizes from 202 to 300 that do not close: @@K:star:EXPFAILS@@; the row (m − 4, 2, 2) takes the top at @@K:star:EXPFIRST@@; O(300)/Z(300) = @@K:star:EXPOZ300@@. In (I°): sizes that do not close: @@K:circ:EXPFAILS@@; O(300)/Z(300) = @@K:circ:EXPOZ300@@. These are the referee's findings (the top of (I\\*) at 244; 0.199915 at 300 in (I°); \"@@Q2TAEXP@@\"). *Given:* R's rules and R's Statement 3, which are stated for every size; the table up to 200; and the assumption. *What it does not reach:* any size above 200. The assumption is not a bound of any text, and my rounding of the assumed numbers need not be the referee's.")

# Remark L, V, S
ch("ten to twenty-four elements; mine, read by nobody.**",
   "ten to twenty-four elements; mine; as returned its numbers were formed again by both referees (their first reports), and of the clauses added at the first revision referee ta says at its second look: \"@@Q2TAL@@\" (as at the second looks this head said \"mine, read by nobody\": referee ta's change 3, referee tb's change 4).**")
ch("only sa's Theorem B (a) from 10 on, R's Statement 3,",
   "only sa's Theorem A with Theorem B (a) from 10 on, R's Statement 3,")
ch("each clause looked up by me at the place named; read by nobody but its referee and me.**",
   "each clause looked up by me at the place named; as at the second looks: \"read by nobody but its referee and me\"; part 0 tells what the second looks read; clause (2) is changed after those looks and the change is read by nobody.**")
ch("(2) Of the three, (I°) takes least: not Theorem V (a) (which T26 (I) takes), and not Lemma J (ii) and Lemma J′ of `kpairs/p2` (which (I\\*) takes).",
   "(2) (I°) takes less than (I\\*): the same list without Lemma J (ii), Lemma J′ and the line of (J3). In the place of Theorem V (a), which T26 (I) takes, it takes sa's list; whether every item of that list also stands under Theorem V (a) nobody looked up. (Changed after the second looks: referee tb's change 1, in its words. As at the second looks: \"Of the three, (I°) takes least\", which is shown against (I\\*) only, where it is an inclusion of lists; the referee says of its own first report: \"@@Q2TBWIDE@@\" What Theorem V (a) is given, by J's part 5, which I opened for this: by the combination text's §2, as J quotes it, \"@@QJVX@@\"; and in J's own words: \"@@QJVA@@\". Nobody held sa's list against what those rest on. sa says of the combination text, its part 5, item 7: \"@@QSACOMB@@\", where item 6 is the tail's sum: referee ta's offered point.)")
ch("*What it does not reach:* \"takes least\" is said of the lists of what is taken,",
   "*What it does not reach:* \"takes less\" is said of the lists of what is taken,")
ch("read by nobody but its referee and me. The theorem's start stays at eighteen.**",
   "as at the second looks: \"read by nobody but its referee and me\"; part 0 tells what the second looks read (referee ta formed the 23 runs again). The theorem's start stays at eighteen.**")
ch("\"@@QTBCAV@@\" *What it does not reach:*",
   "\"@@QTBCAV@@\" (The referee, at its second look, by its second report its own; I did not open the lemma texts; added after the second looks, read by nobody: \"@@Q2TBN24@@\".) *What it does not reach:*")

# part 7
ch("Taken: Theorem B (a) and (b) as statements, and the two columns",
   "Taken: the two inequalities of Theorem A, and Theorem B (a), (b) for the numbers, with the two columns")
ch("each item looked up at its source; read by nobody).",
   "each item looked up at its source; as at the second looks: \"read by nobody\"; part 0 tells what the second looks read).")
ch("Nothing else of J.",
   "After the second looks: of its part 5 the paragraph on what Theorem V (a) is given. Nothing else of J.")
ch("- **The two referees' reports** on this text: read whole;",
   "- **The two referees' reports** on this text and their two second reports: read whole;")

# part 8
ch("- Mine, as far as I know, each read by nobody: the two statements",
   "- Mine, as far as I know (each read as returned by the two referees, who formed the numbers again: part 0; as at the second looks this line said \"each read by nobody\"): the two statements")
ch("that Theorem V (a) is no longer under the sizes 26 to 38 and that of the three statements (I°) takes least (referee tb;",
   "that Theorem V (a) is no longer under the sizes 26 to 38 and that (I°) takes less than (I\\*) (as at the second looks: \"that of the three statements (I°) takes least\"; referee tb;")
ch("the fixed point of the row (m − 4, 2, 2) in (I°), the closing gap",
   "the agreement of the quotient of (I°) at 200 with the fixed point of its top row (m − 4, 2, 2), the closing gap")
ch("Mine at the revision, each read by nobody: the wording",
   "Mine at the first revision (as at the second looks: \"each read by nobody\"; part 0 tells what the second looks read): the wording")
ch("\n\n## 9. What I am least sure of",
   "\n- *Added after the second looks.* The referees', each by its second report its own and unread, each formed again by my `last200.py` or looked up at its source, and each marked where it stands: that sa's N′(B) is R's N′(A) (both referees, each alone); the digits of the closing bound and that it falls at every even step to 400, that the distance between the two top rows of (I\\*) does not fall at every even step, the condition of the forecast for (I\\*), and the experiment beyond 200 (referee ta); the check of the fixed point at the sixteen sizes, the correction of its own caveat on N24, that \"takes least\" is not shown against T26 (I), and the place in sa for referee sac's second program (referee tb). Mine after the second looks: the wordings only.\n\n## 9. What I am least sure of")

# part 9
ch("(I°) rests in addition on the step (ii′): one line, drawn here, read by nobody.",
   "(I°) rests in addition on the step (ii′): one line, drawn here, which stands with both referees at their second looks.")
ch("Formed by me in three ways and by the plan's program, all from one formula;",
   "Formed by me in three ways, by the plan's program and by both referees' programs, all from one formula;")
ch("Remark L is one run of my program.",
   "its numbers were formed by my program and again by both referees' programs.")
ch("7. **The remarks on factors:** function A alone, monotony argued and not scanned.",
   "7. **The remarks on factors:** by my function A alone, monotony argued and not scanned; by its first report referee ta formed the factors again: \"@@Q1TAFACT@@\"")
ch("\"while this row stays on top …\" is a reading, not a statement about larger sizes.",
   "\"while this row stays on top …\" is a reading, not a statement about larger sizes.\n9. **What is added after the second looks** (part 13) has been read by nobody: the half-line on the two definitions of N′ in (ii′); the rounded-down bound; the sixteen differences; the experiment beyond 200, which rests on an assumption that no text states and reaches no size above 200.")

# part 11
ch("`result.after-referees.sha256`, `result.changes-after-referees.diff`;",
   "`result.after-referees.sha256`, `result.changes-after-referees.diff`; added after the second looks: `result.as-at-second-look.md`, `text200.src.as-at-second-look.md`, `look4.py` with its output, `last200.py` with `last200.out` and `last200.json` (the numbers of this step), `last1.py`, `part13.md`, `asm200c.py`, `result.final.sha256`, `result.changes-after-second-looks.diff`;")

# part 12 (first list): lines that carried what is now corrected
ch("b/M, os/M, U/M; the closing bound 0.254882 at 200).",
   "b/M, os/M, U/M; the closing bound, as at the second looks \"0.254882 at 200\", now rounded down: part 13).")
ch("The fixed point of the row (m − 4, 2, 2) in (I°): holds (0.200148 against 0.200149).",
   "The fixed point of the row (m − 4, 2, 2) in (I°): holds at 200 (0.200148 against 0.200149; for the other sizes see part 13).")
ch("\"(I°) rests on least\": holds of the lists of what is taken;",
   "\"(I°) rests on least\": as at the second looks this line said \"holds of the lists of what is taken\"; it is shown against (I\\*) only (part 13, referee tb's change 1);")
ch("as worded: sa says it of its text as returned (part 7).",
   "as worded: sa says it of its text as returned (part 7; after the second looks: the referee's wording holds at another place of sa, part 13).")
for old, new, n in E:
    assert s.count(old) == n, (s.count(old), old[:80])
for old, new, n in E:
    s = s.replace(old, new)
s = s.rstrip('\n') + '\n\n' + open('part13.md', encoding='utf-8').read()
open(p, 'w', encoding='utf-8').write(s)
print('done: %d replacements' % len(E))
