"""T16.  The last replacements, after the three referees' second looks: made in result.md itself (the copy as at the second looks is
result.as-at-second-look.md).  Every Old is asserted to stand exactly once; every quotation from a second-look report is asserted to
stand in that report (asterisks of emphasis taken out).  usage: revise_final.py dry | do"""
import sys, time, re
mode = sys.argv[1]
src = open('result.as-at-second-look.md').read(); cur = open('result.md').read()
assert src == cur or mode == 'dry', 'result.md is not the copy as at the second looks'
REP = {k: open('../report-referee-t16%s-2.md' % k).read().replace('**', '') for k in 'abc'}
def q(k, s):
    assert s in REP[k], (k, s[:70]); return s
log = []; s = src
def rep(name, old, new):
    global s
    n = s.count(old); assert n == 1, (name, n, old[:70]); s = s.replace(old, new); log.append(name)
# ---------- (1) required, word for word
rep("first report R1 (required)", r"""Lemma N, (8.11), Lemma R16.* Let B have sixteen elements""",
    r"""Lemma N, (8.11), Lemma R16, Statement N10⁺ (for the last step of (d); added after the first referee's second look).* Let B have sixteen elements""")
rep("first report R2 (required)", r"""on every multiset of the table of its part 4 (among them all multisets of Z_35 with the structures (4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2) of 5 and all multisets of Z_25, up to symmetry)""",
    r"""on the sixteen-element multisets of the table of its part 4 (among them, up to symmetry, all multisets of Z_25 and all multisets of Z_35 with the structures (4,4,4,2,2), (6,4,2,2,2), (8,2,2,2,2) of 5; of those with (6,4,2,2,2) one half at its first look and the other half at its second, by its second report; the ten- and fourteen-element rows of that table are tests of Statements N10⁺ and N14⁺ by another program of its)""")
rep("second report R1 (required)", r"""at most 36 if j_1 = j_1′""", r"""at most 36 if O and O′ are non-empty and j_1 = j_1′""")
rep("second report R2 (required)", r"""the second referee's runs assert Lemma E664 (1), (2), (3), the sum 140 and the cover on every (6,6,4) multiset of the table of its part 4 (among them the whole row on Z_15 and two families of eight pairs on Z_105 and Z_945)""",
    r"""the second referee's runs assert Lemma E664 (1), (2), (3) and the sum 140 on every (6,6,4) multiset of the table of its part 4 except the family of eight pairs on Z_945 (among the others the whole row on Z_15 and the family of eight pairs on Z_105), and the cover in the run on Z_15, in the family on Z_105 and in its seven family runs, not in its walks; the family on Z_945 is held against 2348, 336, 1872 and against "S′ and N′ as modulo 105", where they are 2 or 4, and 136 (corrected by the referee at its second look: its first report's "Asserted on every (6,6,4) multiset" said more than two of its programs do)""")
rep("second report R3 (required)", r"""Lemmas N16 (as changed after the reports), E664; Statement 66⁺; Theorem A16; the counts of part 3""",
    r"""Lemma N16 (as changed after the reports; for the half-sentence on moduli prime to 7, the case q = 11 of its proof); Lemma E664 with its proof (for (2) (i)); Statement 66⁺; T14's Lemma S6 (a); Theorem A16; the counts of part 3""")
rep("third report REQUIRED 1", r"""at most 128 if j_6 = j_8, at most 208 if j_6 > j_8, at most 204 if j_6 < j_8 (and at most 160 if one of O_8, O_6 is empty)""",
    r"""at most 160 if one of O_8, O_6 is empty; and if both are non-empty, at most 128 if j_6 = j_8, at most 208 if j_6 > j_8, at most 204 if j_6 < j_8""")
rep("third report REQUIRED 6", r"""*Given: Theorem A16 with its proof; Lemma T; the counts of part 3.*""",
    r"""*Given: Theorem A16 with its proof; Lemma T; the counts of part 3; for (3) T14's Theorem A14 and T12's Theorem A with the third columns of their tables (by their statements the numbers that the proof gives for III \ F_0).*""")
rep("third report REQUIRED 9", r"""(after the reports: the first and the third referee searched by words and found neither, and""",
    r"""(after the reports: the first referee searched by words for the step (d) and the third referee for a bound for thirteen elements by the sum of the signs; neither was found, and""")
# ---------- (2) offered, taken word for word (the first report's R5 is left: it replaces the same sentence as the second report's O3)
rep("first report R3 (offered)", r"""no signing of it is bad at 49 outside F_0: recounted, end of part 3.""",
    r"""no signing of it is bad at 49 (by the referee's count none at all; my recount, end of part 3, is of those outside F_0).""")
rep("first report R4 (offered)", r"""if N_11 ≠ ∅ then N_7c = ∅; **N_7x = ∅**.""",
    r"""if N_11 ≠ ∅ then N_7c = ∅ and the first live level of 7 is one full group (10,1^6) (so N_11 beside N_5 needs a live level of 7: the proof, case q = 11); **N_7x = ∅**.""")
rep("second report O1 (offered)", r"""at most 36 if the two split levels j_1, j_1′ are equal""", r"""at most 36 if both have one and the two split levels j_1, j_1′ are equal""")
rep("second report O2 (offered)", r"""New here, as far as the second referee and I can see""",
    r"""New here, as far as the second referee (in T12, T13, T14, T15; in section 25's text and in apart.md by a search for words only) and I can see""")
rep("second report O3 (offered)", r"""if 7 ∤ n, at most 1872 + 336 + 134 = 2342;""", r"""if 7 ∤ n, at most 1872 + 336 + 134 = 2342 by the statements alone (2340 with the proof of Lemma N16 (d): the next sentence);""")
rep("third report OFFERED 2", r"""*Given: Lemma P86 and Lemma S8 with their proofs; T14's Lemma S6 (b).*""", r"""*Given: Lemma P86 and Lemma S8 with their proofs; T14's Lemma S6 (a), (b).*""")
rep("third report OFFERED 3", r"""by T13's own head it was added after T13's reports and read by T13's second referee at its second look""",
    r"""by T13's own head the statement and its argument are T13's second referee's, added after T13's reports and read by that referee at its second look; T13's last replacement after that look left clause (3) and its proof as they were""")
rep("third report OFFERED 4", r"""arithmetic on a statement whose proof neither the third referee nor I read""",
    r"""arithmetic on a statement whose proof I did not read; the third referee read it once at its second look, without the proof of T13's Lemma F on which it stands, and calls that a reading, not a referee's look""")
rep("third report OFFERED 5", r"""far below 1854; by the third referee's report its own run on 97751 multisets of thirteen elements met "bad plus other sum" at most 1428.""",
    r"""far below 1854; by the third referee's report its own run on 97751 multisets of thirteen elements met "bad plus other sum" at most 1428, and at most 314 bad signings with a sum other than ±3 (against 594).""")
rep("third report OFFERED 7", r"""Of the counts taken from proofs only the 32 of the row (6,5,5) and the numbers for a class of five remain.""",
    r"""Of the counts that the rows take from lines of earlier proofs only the 32 of the row (6,5,5) and the numbers for a class of five remain; what Statements N10⁺, N14⁺ and 66⁺ take from proofs stays as it is, among it the 56 pairs of the row (6,6,4).""")
rep("third report OFFERED 8", r"""the numbers of the fourth column as returned stand, and Theorem A16 is proved with them""",
    r"""where a cell has two numbers the first is the number as returned and the second, marked †, is the Remark's; Theorem A16 states the first numbers of the fourth column and is proved with them""")
nref = len(log)
# ---------- (3) the sentences on the readings, brought up to date
A_V = q('a', """All five required changes are made, the two new proofs in my part are proofs as written, and the sentence of Remark D16′ that rests on mine is right. Two replacements are required: a missing "Given", and a sentence about my tests that said more than my first report's own table.""")
A_N = [q('a', x) for x in ("The two other referees' reports; no change in my part leans on them.", """Statement 66⁺, Remarks 13s′, P86′, E664′, A16′, and Remark D16′ beyond the "7 ∤ n" case of (1) and its proof.""", "The rows, and parts 4 and 7.",
       "`named2.py` and `e664test.py`; I did not rerun the author's exact `prime3` run, only looked at its output and the one changed line of the program.",
       "Lemma R16, (a), (b), (c) beyond the first sentence, and Statements N10⁺ and N14⁺ were not reread; they are unchanged by the diff.")]
B_V1 = q('b', "The row (6,6,4) still closes at 2348 and no number of my part changes."); B_V2 = q('b', "After R1, R2 and R3 my part may stand as it is.")
B_V3 = q('b', "There are three required replacements, all of wording: one in Statement 66⁺ (a clause wider than its proof, in words that were mine), one in part 3 (a sentence about my runs that says more than my programs do, copied from my own first report), and one \"Given\" line.")
B_N = [q('b', x) for x in ("The two arguments that now end the proof of Lemma N16 (d), Remark N16′, Remarks 13s′ and P86′ with their proofs, Remark A16′ (1) as far as it is the third referee's, and A16′ (3).",
       "The 28 other rows and their changes.", "The two other referees' reports: not opened. I used only what the author's message and the text quote from them.",
       "`named2.py` and `named2.out`: I read the six lines printed in part 3 that are about my multisets, not the files.", "Parts 4 and 7 beyond the sentences found by search; part 8 beyond the block on my report.",
       "The diff file itself: I compared the two texts paragraph by paragraph in my part instead.", "I reran none of the author's programs. `e664test.py` I read whole.")]
C_V = q('c', """My part may stand after the three REQUIRED replacements below. All four of my required changes are made as asked. The three new pieces are right in their numbers, but two need a hypothesis or a "Given" restated.""")
C_N = [q('c', x) for x in ("Other referees' parts: everything changed or added there (Lemma N16 (c), (d), Remark N16′, Statement 66⁺, Remarks E664′, D16′, A16′ (2), and their proofs).",
       "The two other reports: only the lines of the first on what it searched.", "The author's new work: its programs (`named2.py`, `e664test.py`, the `revise*.py`) and their outputs, beyond the recount lines printed in part 3.",
       "Sources: the proof of T13's Lemma F, and of T13's Remark F′ beyond the one reading above; (C), (D) of T12's Lemma X.", "The revised text: parts 3, 6 and 8 where they do not name my report or my part.")]
for k, x in (('a', "Holds; a proof as written."), ('a', "made as asked; a proof as written."), ('a', "Holds, by the proof of (d), which is how the text cites it."), ('a', "The cross-check: holds."),
             ('b', "So it is a proof as written of every clause but one."), ('b', "Remark E664′: holds as written."), ('b', 'Remark D16′ (1): holds; one "Given" replacement (R3).'), ('b', "Each clause is proved as written."),
             ('b', "Remark D16′ (2), (3): hold as written."), ('b', "It does what the text says."), ('b', "holds with a replacement"), ('b', "Remark A16′, what is mine ((2) and the 2288): holds as written."),
             ('c', "Remark P86′ (208; the row (8,6,2) at 2272): holds with a replacement."), ('c', "The proof is a proof as written."), ('c', "Remark 13s′ (594; the row (13,3) at 1990): holds as written."),
             ('c', "Remark A16′ (3), the footing for 570, 462, 128: holds with a replacement."), ('c', "That is a reading, not a referee's look."), ('c', "Change 3, crudeness: made as asked."), ('c', "The table: clear, holds.")): q(k, x)
rep("head of the text", r"""*Revised after the reports of three referees. What was changed is listed in part 8 and marked where it stands; what was added carries its mark in its head.""",
    r"""*Revised after the reports of three referees, and once more after their second looks. What was changed after the first reports is listed in part 8 and marked where it stands; what was added carries its mark in its head; the last replacements, made after the second looks, are listed at the end of part 8 (those that the referees gave word for word carry no mark in place). The copy as at the second looks is `result.as-at-second-look.md`; `revise_final.py` made this text from it (log `revision2-log.txt`, differences `result.changes-after-second-looks.diff`).""")
rep("part 0, one look each", r"""have read the text as returned; one look each so far.""",
    r"""have read the text; two looks each: the first at the text as returned (`result.as-returned.md`), the second, a short one, at the changes made after the first (`result.as-at-second-look.md`). (At the second looks this read "have read the text as returned; one look each so far".) **First looks.**""")
rep("part 0, read by nobody", r"""**What is changed or added now (part 8), among it the proof of Statement 66⁺, the end of the proof of Lemma N16 (d) and the Remarks N16′, 13s′, P86′, E664′, D16′, A16′ with their proofs, has been read by nobody.**""",
    r"""**Second looks.** What was changed or added after those reports (part 8), among it the proof of Statement 66⁺, the end of the proof of Lemma N16 (d) and the Remarks N16′, 13s′, P86′, E664′, D16′, A16′ with their proofs, has been read by the three referees at their second looks, each for its part; the reports are `../report-referee-t16a-2.md`, `../report-referee-t16b-2.md` and `../report-referee-t16c-2.md`. (At the second looks this sentence said that it "has been read by nobody".) The first referee (its five changes, the end of the proof of Lemma N16 (d), Remark N16′, the sentence of Remark D16′ (1) on moduli prime to 7), in its words: \"""" + A_V + r"""\" What its second look did not read or do, in its words (its list run together, without its line on a slip of process): \"""" + ' '.join(A_N) + r"""\" The second referee (its six changes, Statement 66⁺ with its proof, Remarks E664′ and D16′, what is its in Remark A16′, the row (6,6,4) and Corollary D16 after the changes to Lemma N16), in its words: \"""" + B_V1 + ' ' + B_V3 + r"""\" and \"""" + B_V2 + r"""\" What its second look did not read, in its words (its list run together): \"""" + ' '.join(B_N) + r"""\" The third referee (its four changes, Remarks 13s′ and P86′, Remark A16′ (3), the table), in its words: \"""" + C_V + r"""\" What its second look did not read, in its words (its list run together): \"""" + ' '.join(C_N) + r"""\" A statement or remark that a referee drew and that I wrote out (the end of the proof of Lemma N16 (d) and Remark N16′: the first referee; the wording of Statement 66⁺ and Remarks E664′, D16′, A16′ (2): the second; Remarks 13s′, P86′ and A16′ (1), (3): the third) was read at the second look by that same referee; that is not an independent reading. **The last replacements, made after those second looks (the last item of part 8), have been read by nobody.**""")
rep("part 0, added after the reports", r"""proofs at the end of part 2, tests at the end of part 3; read by nobody). Statement 66⁺ (what the row""",
    r"""proofs at the end of part 2, tests at the end of part 3; read since by the referees at their second looks, each for its part: above). Statement 66⁺ (what the row""")
rep("part 0, times", r"""(by command, when this text was put together).""",
    r"""(by command, when the text as at the second looks was put together). The last replacements after the second looks were made at @@NOW@@ UTC (by command).""")
rep("head of Remark N16′", r"""(end of part 3); read by nobody.** *Given: Lemma N16 with its proof""",
    r"""(end of part 3); read since by the first referee, whose argument it is, at its second look ("Holds; a proof as written."; of the cross-check: "It is what I wrote, quoted exactly, and it is said as hearsay").** *Given: Lemma N16 with its proof""")
q('a', "It is what I wrote, quoted exactly, and it is said as hearsay")
rep("head of Remark 13s′", r"""through the row (13,3) (part 3); read by nobody.**""",
    r"""through the row (13,3) (part 3); read since by the third referee, whose remark it is, at its second look ("holds as written").**""")
rep("head of Statement 66⁺", r"""the proof below is mine and has been read by nobody.**""",
    r"""the proof below is mine; statement and proof read since by the second referee, whose wording the statement is, at its second look ("holds with a replacement": the clause on equal levels, now replaced in its words; of the proof: "it is a proof as written of every clause but one", that clause).**""")
rep("head of Remark P86′", r"""the attaining pair recounted by me (part 3); read by nobody.**""",
    r"""the attaining pair recounted by me (part 3); read since by the third referee, whose argument it is, at its second look ("holds with a replacement": the bounds by levels need both sets non-empty, now replaced in its words; "The proof is a proof as written.").**""")
rep("head of Remark E664′", r"""its multiset recounted by me (part 3); read by nobody.**""",
    r"""its multiset recounted by me (part 3); read since by the second referee, whose remark it is, at its second look ("holds as written").**""")
rep("head of Remark D16′", r"""the half-sentence on moduli prime to 7 in (1) is mine; read by nobody.**""",
    r"""the half-sentence on moduli prime to 7 in (1) is mine; read since by the second referee, whose statements they are, at its second look ((1): "holds; one "Given" replacement", now made, and "Each clause is proved as written."; (2), (3): "hold as written"), and the half-sentence also by the first referee ("Holds, by the proof of (d), which is how the text cites it.").**""")
rep("head of Remark A16′", r"""(3) checked by me; read by nobody.**""",
    r"""(3) checked by me; read since at the second looks by the referees whose they are: (1) by the third ("Change 3, crudeness: made as asked."), (2) and the 2288 by the second ("holds as written"), (3) by the third ("holds with a replacement": the "Given", now made).**""")
rep("part 2, proofs added", r"""**Proofs of what was added after the referees' reports** (read by nobody).""",
    r"""**Proofs of what was added after the referees' reports** (read since by the referees at their second looks, each for its part: part 0).""")
rep("part 3, added runs", r"""**ADDED AFTER THE REPORTS: recounts of the referees' multisets, and two new runs** (read by nobody).""",
    r"""**ADDED AFTER THE REPORTS: recounts of the referees' multisets, and two new runs** (at the second looks: the second referee read `e664test.py` whole, "It does what the text says.", and the lines printed here that are about its multisets; the first looked at the output of the exact `prime3` run and at the one changed line of the program; the third read the recount lines printed here; none reran a program of mine, and none read `named2.py`).""")
rep("part 6, item 9", r"""9. **What was added after the reports** (read by nobody): the proof""",
    r"""9. **What was added after the reports** (read since by the referees at their second looks, each for its part, and each piece by the referee who drew it: part 0; as at those looks this said "read by nobody"): the proof""")
rep("part 8, title", r"""## 8. Changes after the three referees' reports (read by nobody)""",
    r"""## 8. Changes after the three referees' reports (read by the three referees at their second looks, each for its part), and the last replacements after those looks (read by nobody)""")
assert src.count('\\"') == 0; s = s.replace('\\"', '"')   # see fix_rf.py
now = time.strftime('%H:%M', time.gmtime()); s = s.replace('@@NOW@@', now)
taken = [n for n in log[:nref] if 'offered' in n.lower()]; required = [n for n in log[:nref] if 'required' in n.lower()]
s = s.rstrip('\n') + '\n\n' + r"""**The last replacements, made after the three referees' second looks** (`../report-referee-t16a-2.md`, `../report-referee-t16b-2.md`, `../report-referee-t16c-2.md`; made by `revise_final.py`, which asserts that each Old stands exactly once; read by nobody).
- *Required, each made word for word as its report gives Old → New* (they carry no mark in place beyond what their New says): """ + '; '.join(required) + r""". In short: the "Given" of Lemma N16 names Statement N10⁺; part 3 says of the first and of the second referee's runs what their second reports say; Statement 66⁺ has "at most 36 if O and O′ are non-empty and j_1 = j_1′"; the "Given" of Remark D16′ names the case q = 11 of the proof of Lemma N16, the proof of Lemma E664 and T14's Lemma S6 (a); Remark P86′ states its bounds by levels for both sets non-empty; the "Given" of Remark A16′ names the two theorems with their third columns; part 7 says who searched for what.
- *Offered, taken word for word:* """ + '; '.join(taken) + r""". For the third report's OFFERED 3 I looked into T13's own `result.changes-after-second-looks.diff`: clause (3) of its Remark F′ and the proof of (3) stand there as unchanged lines. *Offered, left:* the first report's R5, because it replaces the same sentence of Remark D16′ (1) as the second report's O3, which I took (it keeps both numbers, 2342 by the statements and 2340 with the proof, and fits the "Given" of the second report's R3).
- *The sentences on the readings, brought up to date by me* (not the referees' words, read by nobody): the head of the text; in part 0 "two looks each" for "one look each so far", the passage "Second looks" with the three verdicts and with what each second look did not read, the sentence that a referee's reading of a piece that it drew is not an independent reading, the bracket of "Added after the reports", and the time of these replacements; the last clause of the heads of Statement 66⁺ and of Remarks N16′, 13s′, P86′, E664′, D16′, A16′ (each now with its referee's verdict in its words); the head of the added proofs in part 2 and of the added runs in part 3; item 9 of part 6; the title of this part. Nothing else was changed: no statement, number, proof or test beyond the replacements named here.
"""
open('revision2-log.txt', 'w').write('revise_final.py, %s: %d replacements in result.md, each Old standing exactly once:\n' % (mode, len(log)) + '\n'.join(log) + '\n')
print(len(log), 'replacements;', len(required), 'required,', len(taken), 'offered and taken; left unchanged: "read by nobody" stands', s.count('read by nobody'), 'times, "one look each so far"', s.count('one look each so far'), 'times')
if mode == 'do': open('result.md', 'w').write(s)
else: open('result.dry.md', 'w').write(s)
