*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# Ledger extract: notes

Made by `build.py` (the rows), `check.py` (every cited line printed beside its row), `complete.py` (rows against
the odds each sheet shows), `later.py` (first-run verdicts against later outputs) and `notes.py` (this file).
Every line number was found by a pattern that had to match exactly once, then checked: the odds stand on the
cited sheet line, the label (or the line's name) on the cited score line. Every count below is printed from the rows.

Conventions I had to choose: a combined mark is written with a plus (`worked+guessed`, `read+remembered`);
a mark the sheet gives in other words is kept if it is none of the four (`seen by eye`) and said in the note;
a tie is written `half` with the score's own words in the note; "came true" / "did not" are held / failed;
`outcome` is always the FIRST scoring run. Notes hold no commas.

## agent2-inspi

6 rows. First run: held 4, failed 2. That is held 4, failed 2, other 0.

  - `expectations.sealed.md` scored in `README.md`: 6 rows (held 4, failed 2)

One sheet. The verdict words stand only in the README's table (section 5); `score.out` and
`inspi.sealed-run.out` print figures for S1 to S6 and no HELD or FAILED, so `score_file` is `README.md`.
S6 is "failed in its figure" (its second half, only for INC 180, held): written failed, as the README has it.

Front page (held, failed, half) = (4, 2, 0): matches.

## agent2-gospel

28 rows. First run: held 25, failed 3. That is held 25, failed 3, other 0.

  - `expectations.sealed.md` scored in `README.md`: 8 rows (held 8)
  - `addendum.sealed.md` scored in `README.md`: 4 rows (held 4)
  - `decades.sealed.md` scored in `README.md`: 3 rows (held 1, failed 2)
  - `families.sealed.md` scored in `README.md`: 5 rows (held 5)
  - `small/nearly.sealed.md` scored in `small/score.out`: 8 rows (held 7, failed 1)

Five sheets with odds (`argument.sealed.md` and `density.sealed.md` are arguments without odds: no rows).
G, A and D lines: verdicts in the README's tables (the sealed-run outputs print figures, no verdict words).
F1 to F5: the verdict is one sentence of prose, "All five held" (README), cited for all five rows; their mark
(guessed) is from the sheet's sentence under the table, not from the rows. N1 to N8: `small/score.out`.
Marks: A1 and A2 give a method and no mark word (none); A3 is "worked from the rule ... the count is a guess";
G7 is "remembered ... and the 9 worked from the same recollection" (written remembered).

Front page (held, failed, half) = (25, 3, 0): matches.

## agent2-swell

18 rows. First run: held 16, failed 2. That is held 16, failed 2, other 0.

  - `expectations.as-sealed.md` scored in `score.first-run.out`: 13 rows (held 13)
  - `expectations-windswell.as-sealed.md` scored in `score-windswell.out`: 5 rows (held 3, failed 2)

Two sheets. Thirteen lines of the first (labels 1, 1b, 2 to 6, 7a to 7d, 8, 9); for 1b, 2, 6, 8 and 9 the odds
stand one line below the label, and `sheet_line` is the line of the odds (the note gives both). Marks: line 2 is
"worked on made-up storms; guessed for real ones", written `worked+guessed`; line 3 says "(the same)", written the
same; 4, 5 and 7a to 7d carry no mark. W1 to W5 carry no marks. No later score file for the first sheet is in the
folder to compare with (`score.first-run.out` only).

Front page (held, failed, half) = (16, 2, 0): matches.

## agent2-hurricanes

25 rows. First run: held 8, failed 12, half 1, void 4. That is held 8, failed 12, other 5.

  - `darby/expectations.as-sealed.md` scored in `darby/score.md`: 10 rows (held 2, failed 4, void 4)
  - `darby/expectations-2.as-sealed.md` scored in `darby/score-2.md`: 7 rows (held 5, failed 1, half 1)
  - `larry/expectations.as-sealed.md` scored in `larry/score.md`: 8 rows (held 1, failed 7)

Three sheets, none with marks. Doubts, all of wording:
E4c (odds 0.15, "there is no books' line") is scored "CAME": written held, since the statement came true; the score's
own first count called it one of four failed and corrected itself the same day ("two did (E6; and E4c ...)").
E2, E3a, E3b, E7 are void (conditional on E1); E3a and E3b share one score line.
S6 is "A TIE": written `half`, there being no word for a tie in the list.
L8 (odds 0.12) is scored "did not come, as expected": written failed, since the statement did not come true.
L5 is scored FAILED though its figure could not be had ("needs books' lines at three buoys").

Front page (held, failed, half) = (8, 12, 1): matches IF the tie (S6) is the half, the four void lines are left out, E4c counts as held and L8 as failed.

## agent2-eclipse

15 rows. First run: held 9, failed 5, half 1. That is held 9, failed 5, other 1.

  - `expectations.as-sealed.md` scored in `score.md`: 8 rows (held 5, failed 3)
  - `expectations-2.as-sealed.md` scored in `score-2.md`: 7 rows (held 4, failed 2, half 1)

Two sheets, no marks. The score files say "came true" and "did not" (written held, failed).
X5 is "a tie at the two decimals the sheet gave; unrounded, 0.9562 against a lowest day of 0.9581": written `half`.
By my reading the unrounded figure is just outside the range (below the lowest day) and so a failure to the letter; the study calls it a tie and I have kept its word.
The first sheet also says "I give that one chance in four" of the record looking otherwise: no number, no label, no row.

Front page (held, failed, half) = (9, 5, 1): matches IF the tie (X5) is the half.

## agent2-twain

14 rows. First run: held 10, failed 4. That is held 10, failed 4, other 0.

  - `expectations-1.as-sealed.md` scored in `score1.md`: 14 rows (held 10, failed 4)

One sheet, one score file (`score1.md`). Marks: 3, 4, 7, 8 "remembered"; 5 "a guess" (written guessed);
the rest give grounds and no mark word (14 says "arithmetic"; 9 "7 and 8 together"): none.
Statement 5 is "Held on a reading"; the referee called it not decided (score1.md and README): written held.

Front page (held, failed, half) = (10, 4, 0): matches.

## agent2-worn-tables

17 rows. First run: held 13, failed 3, not-scorable 1. That is held 13, failed 3, other 1.
Scored again after a mend: 17 rows (held 11, failed 5, not-scorable 1); verdict changed in 4: expectations-1.as-sealed.md 5 (held to failed); expectations-1.as-sealed.md 9 (held to not-scorable); expectations-2.as-sealed.md 4 (held to failed); expectations-2.as-sealed.md 7 (not-scorable to held).

  - `sealed-1/expectations-1.as-sealed.md` scored in `score-1.first.out`: 9 rows (held 6, failed 3)
  - `sealed-2/expectations-2.as-sealed.md` scored in `score-2.first.out`: 8 rows (held 7, not-scorable 1)

Two sheets; the two addenda of the second have no odds (no rows). Mark: "all GUESSED" in each sheet's heading.
`outcome` is the first output of the sealed scorer (`score-1.first.out`, `score-2.first.out`); `outcome_mended` is
`score-1.mended.out` (its ALL LIBRARIES block; lines 12 to 29 of that file score the lines twice more, by library:
not used) and `score-2e.first.out`. Line 9 ANTILOG has no mended verdict in `score-1.mended.out`; the README's
table says "not scored: their heads are missing": written not-scorable.
The README adds a third reading that is in neither column: by the sheet's clause on faults "none of the nine can be
called held as sealed" (sheet 1), and for sheet 2 "held both ways: 6 of 8; not held: 1; ... not scorable one way: 1"
(`score-2.tally.out`).

Front page (held, failed, half) = (6, 10, 0): DIFFERS from both of my columns. The front page's figure follows from a third reading: sheet 1 by its clause (none of the nine held as sealed: 0 held, 9 failed) and sheet 2 by "held both ways" (6 held, 1 not held, the line not scorable one way left out): 6 and 10. I have not adjusted anything.

## agent2-rain-before-seven

18 rows. First run: held 7, failed 11. That is held 7, failed 11, other 0.
Scored again after a mend: 7 rows (held 3, failed 4); verdict changed in 0: none.

  - `sealed-1/expectations-1.as-sealed.md` scored in `score-1.first.out`: 12 rows (held 4, failed 8)
  - `ww/sealed-2/expectations-2.as-sealed.md` scored in `ww/score-2.first.out`: 6 rows (held 3, failed 3)

Two sheets. The brief names `expectations-1.md` and `ww/expectations-2.md`; I cite the as-sealed copies
(`sealed-1/...`, `ww/sealed-2/...`), which are byte for byte the same files (cmp), so the line numbers serve for both.
Labels: the sheet writes "1. **G1 LEVEL.**"; the label is G1 (the number is in the note). No marks.
Mended: U2 was scored again with one hour left out; `mended-u2.out` prints the figure (unchanged, +0.0156 where
+0.02 is asked) and NO verdict word, so `failed` in outcome_mended is my reading of an unchanged figure.
For the second sheet `ww/mended-ww.out` scores ALL SIX lines again (1990 left out), not one line as the brief says:
all six have outcome_mended, the same six verdicts.

Front page (held, failed, half) = (7, 11, 0): matches.

## agent2-lantern

19 rows. First run: held 18, failed 1. That is held 18, failed 1, other 0.

  - `expectations-as-sealed.md` scored in `verdicts-as-first-run.out`: 12 rows (held 12)
  - `expectations-2-as-sealed.md` scored in `after2.out`: 7 rows (held 6, failed 1)

Two sheets. First: `verdicts-as-first-run.out` (its twelve verdicts are the same as `study.out`'s).
Marks: P1 to P3 are "seen by eye", which is none of the four words: written as the sheet says. S1, S2, B1 are
"worked roughly" (written worked).
Second: `verdicts-2-as-first-run.out` is a run that stopped with an error before printing any verdict, so the
verdicts are cited from `after2.out`, the next run. E7's line there has no verdict word ("by reading: the first
volume gives OPTICS to Sir David Brewster twice"); held by the tally under it ("6 of 7 held") and the README.

Front page (held, failed, half) = (18, 1, 0): matches.

## agent2-peel

65 rows. First run: held 57, failed 8. That is held 57, failed 8, other 0.

  - `expectations.md` scored in `verdicts-as-first-run.out`: 13 rows (held 11, failed 2)
  - `shape/expectations.md` scored in `shape/verdicts-as-first-run.out`: 16 rows (held 16)
  - `shape/expectations-2.md` scored in `shape/verdicts-2-as-first-run.out`: 8 rows (held 8)
  - `shape/expectations-3.md` scored in `shape/verdicts-3-as-first-run.out`: 7 rows (held 7)
  - `shape/expectations-4-as-sealed.md` scored in `shape/verdicts-4-as-first-run.out`: 8 rows (held 6, failed 2)
  - `shape/expectations-5-as-sealed.md` scored in `shape/verdicts-5-as-first-run.out`: 9 rows (held 5, failed 4)
  - `shape/expectations-5-addendum-as-sealed.md` scored in `shape/verdicts-5b-as-first-run.out`: 4 rows (held 4)

The main sheet and the six sheets under shape/ (the as-sealed copies of 4, 5 and the addendum to 5; they are
byte for byte the sheets). Each scored in its `verdicts-...-as-first-run.out`; the later outputs (`study*.out`)
give the same verdict for every line (later.py).
Marks: main sheet as written (line 6 "Read and remembered": `read+remembered`; its score file says read);
shape sheet 1 "All sixteen are worked" (one sentence under the table); sheets 2, 3, 5 and the addendum give none;
sheet 4 gives none but for P0 (Sylvester's figure "remembered, and tried with numpy before writing it here").
The addendum to sheet 5 also restates odds "as I would give them now (for the record; the sheet's are the ones
scored)": no rows. Q11 is HELD at -0.0080 against "-0.008 or below" (on the edge; the score says held).

Front page (held, failed, half) = (77, 8, 1): DIFFERS by 21 lines. The front page seems to count the sheets of far/ and disc/ as well, which the brief left out: see below.

Outside the brief, and kept apart in `outside-the-brief/agent2-peel-far-and-disc.csv` (same columns):
the sheets `far/expectations.md` (A1 to A6), `far/expectations-2.md` (A7 to A9) and `disc/expectations.md`
(C1 to C12), scored in `far/verdicts-as-first-run.out` and `disc/verdicts-as-first-run.out`: 21 rows (held 20, half 1).
With them the folder comes to held 77, failed 8, half 1, which is the front page's figure.
These 21 rows had the same checks as the others but I did not read those two sheets by eye beyond their label and odds lines.

## agent2-sloughs

12 rows. First run: held 6, failed 5, part 1. That is held 6, failed 5, other 1.

  - `expectations.md` scored in `verdicts.out`: 12 rows (held 6, failed 5, part 1)

One sheet: M1 to M10 (all "guessed") and two priced checks on one line (line 38; odds 0.75 and 0.65).
The sheet gives the checks no label and no mark ("All ten are guesses"); `verdicts.out` calls them check 1 and
check 2 and prints "guessed": label from the score file, mark none. check 2 is PART: "not run as sealed ... counted
as neither held nor failed". `verdicts.out` is the only score file outside the folders I was told not to open, so I
cannot say whether it is the first run. M8's verdict turns on a reading fixed after sealing (README): failed.

Front page (held, failed, half) = (6, 5, 1): matches IF the PART (check 2) is the half.

## agent2-coin

17 rows. First run: held 14, failed 3. That is held 14, failed 3, other 0.
Scored again after a mend: 1 rows (held 1); verdict changed in 1: expectations.md 12 (failed to held).

  - `expectations.md` scored in `verdicts-as-first-run.out`: 17 rows (held 14, failed 3)

One sheet (seventeen lines; `expectations-first-draft-unposted.md` was never posted: no rows).
First run `verdicts-as-first-run.out`: line 12 FAILED. The README says that script "also demanded that the best
coin be alone, which the sealed line does not say"; the later `study.out` prints HELD for line 12. That is a line
scored again after mending a fault in the study's own program, so I put held in outcome_mended, though the
brief names only worn tables and rain for that column.

Front page (held, failed, half) = (15, 2, 0): DIFFERS in the first run (line 12 FAILED there); matches once line 12 is taken as scored again (HELD in study.out). The front page uses the later verdict.

## All twelve

254 rows in the twelve files: held 187, failed 59, void 4, half 2, not-scorable 1, part 1. Rows with a second verdict: 25.
