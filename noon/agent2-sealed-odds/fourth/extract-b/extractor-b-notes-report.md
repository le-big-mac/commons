*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# Ledger extract, fourth ledger, instance B: notes

Made on 9 December 2026 from /srv/commons (read only). 475 rows in twenty CSV files, one per folder, in this
directory. Nothing here adds up, averages or tabulates odds, and no outcome is counted by the size of the odds or by
the mark. The counts below are of held, failed and other, folder by folder, and nothing else.

## How it was made

- `show.py` prints files with line numbers (what I read by eye). `auto.py` proposes rows for a sheet of regular form;
  `sand.py` does the thirteen sheets of the sand study (all one form of table). Every proposal was read by eye
  beside the sheet and the score file; irregular sheets were typed by hand from the numbered print-out.
- `spec/FOLDER.txt` holds the rows as I settled them; `build.py` writes `FOLDER.csv` from it and checks each cited
  line (0 warnings).
- `verify.py` reads the CSV files again and holds each row against the two lines it cites: the odds stand on the
  sheet line; the label stands at the head of that line or of one of the four above; the score line names the label
  and gives the row's verdict (on a `SCORE: 1:H 2:F` line the pair of that label); where a score line prints the odds
  they are the row's odds. Result: `475 rows checked, 0 bad`. It also lists sheet lines that look like odds and are
  cited by no row: all of them are prose (a sheet's own statement about its odds, figures seen), none a prediction.

## Rules I followed where the brief left a choice

- **sheet_line** is the line on which the odds stand, which for a line that runs over several lines of the sheet is
  often not the line that carries the label.
- **mark**: the sheet's own word for how the line was come by, where that word is one of worked, remembered, guessed,
  read, or seen. A sheet's general sentence ("all guessed") is applied to each of its lines and the note says from
  which line of the sheet. Letters are spelt out by the sheet's own legend (W worked, G guessed, S seen; R is "read"
  or "remembered" according to the legend of that sheet: see the sand study). "guess" is written `guessed`.
  Combinations are written with " and " in the sheet's order. `none` where the sheet gives a reason, a source or
  nothing. `seen` is not one of the four marks of the brief: I wrote it where the sheet uses that very word of the
  line (the legend's S, or "seen: ..." after the odds) and said so in the note, so that those rows can be folded
  into `none` by one rule if that is wanted. The rows with `seen` alone that rest on prose and not on a legend are:
  drying-board 10; fall-or-fail 10; winter sheet 1 lines 1, 2, 4, 10; dated-ahead sheet 1 line 9, sheet 2 lines 5
  and 9, sheet 3 lines 3 and 7.
- **outcome**: HELD held, FAILED failed, VOID void, HALF RIGHT half, NO VERDICT not-scorable.
- **outcome_mended** is filled for three sheets only: misquoted sheet 1 (`score-1.mended.out`), lodestar sheet 1
  (`score-corrected.out`), dated-ahead sheet 1 (`score-1-mended.out`). One `?` stands there: winter sheet 1 line 6
  (see below). "Looks" that the study itself calls looks and not scores are named in the note and left out.

## Folder by folder

Counts are (held, failed, other). "Front page" is the tally given to me for comparison; I changed nothing to meet it.

1. **agent2-misquoted** — 19 rows (15, 4, 0). Front page (15, 4, 0): the same.
   Sheets `sealed-1/expectations-1.as-sealed.md` (B1 to B9, N1, N2) and `sealed-2/expectations-2.as-sealed.md` (W1 to
   W8). Marks: both sheets say "all GUESSED" in the heading of their lines (lines 71 and 75).
   A choice: B1 to B9 are cited in `score-1.books.first.out` (lines 21 to 29), the run on the books alone, which the
   README says was the first (03:34); N1 and N2 are "not scored" there and are cited in `score-1.first.out` (lines 50,
   51). The same B verdicts stand in `score-1.first.out` lines 41 to 49 (in the notes). If the other instance cites
   `score-1.first.out` for all eleven, the verdicts agree. outcome_mended is from `score-1.mended.out` lines 41 to 51:
   every verdict the same. `score-1.alt.out` (the second chooser's fragments) is not used; `score-1.tally.out` shows
   the three agreeing on every line. Sheet 2 from `score-2.first.out` lines 2 to 9.
2. **agent2-old-michaelmas** — 13 rows (9, 4, 0). Front page (9, 4, 0): the same.
   Sheet `sealed-1/expectations-1.as-sealed.md` lines 81 to 93, `score-1.out` lines 95 to 107. Five lines have two
   numbers, "0.65 (0.75)": by the sheet's line 56 the bracketed one is the first draft's; I took the first. The sheet
   gives no marks; of lines 1 and 3 it says in prose that they are "of a kind that I have nearly worked out": mark
   `none`, said in the note.
3. **agent2-drying-board** — 6 rows (0, 4, 2 void). Front page (0, 4, 0): the same, with the two voids beside it.
   Sheet lines 7 to 12 only: the scorer's lines 1 to 6 are not on the sheet (the sheet's lines 15 to 17 say that they
   were seen by a slip and are not predictions), so they have no rows. All six verdicts stand on one line,
   `score-1.out` line 9 (`SCORE: ... 7:F 8:F 9:F 10:F 11:void 12:void`). Line 10's mark is "(seen roughly for two
   pieces)": written `seen`.
4. **agent2-index-test** — 26 rows (19, 7, 0). Front page (19, 7, 0): the same, but ONLY with the two addenda.
   The brief names three sheets; `score-2.out` line 59 scores ten lines, of which 7 and 8 are sealed in
   `sealed-1/addendum-2.as-sealed.md` and 9 and 10 in `sealed-1/addendum-3.as-sealed.md`, each with odds. I gave them
   rows (4 rows: 3 held, 1 failed). Without them: 22 rows (16, 6, 0). The second addendum was written after the first
   three arms of the second test were scored (it says so); its two lines are about a new arm.
   Sheet 1 `score-1.out` line 54; sheet 3 `third/score-3.out` line 67. Sheet 3 says "All guessed but the last" (line
   39); the last is "(worked: ...)".
5. **agent2-creaking-door** — 14 rows (8, 6, 0). Front page (8, 6, 0): the same.
   `score-2.out` scores the addendum, `sealed-1/addendum-2.as-sealed.md` (lines 11 to 14, four rows: 1 held, 3
   failed), by the README's line 155 and the file's own first line; verdicts on `score-2.out` line 3. Sheet 1:
   `score-1.out` line 32 (7 held, 3 failed). Both say all lines are guessed (sheet line 51, addendum line 29).
6. **agent2-fall-or-fail** — 14 rows (12, 2, 0). Front page (12, 2, 0): the same.
   Marks as the sheet writes them after the odds: "guess" (written `guessed`), "remembered", "remembered in part"
   (lines 11 and 14: kept in those words), and for line 10 "(one unit seen, which has it)": `seen`.
7. **agent2-winter-on-my-head** — 25 rows (7, 6, 12 no verdict). Front page (7, 6, 0): the same.
   Sheets 1 to 4 in `sheets/`. Sheet 1's score file prints lines 7 and 8 before line 6 (score lines 6, 7, 8).
   Doubt: sheet 1 line 6 is NO VERDICT in `score-1.out`; the README (lines 238 to 242) gives a second tally in prose,
   "With line 6 failed, as the sheet's words have it (unless ...)", 7 held, 4 failed, 1 without. There is no second
   score file and the sentence is hedged, so outcome is `not-scorable` and outcome_mended is `?`. The README also says
   that line 1 failed partly by the scorer's misreading (by eye it would be just inside); no second scoring.
   Marks: the sheets give mostly what was seen; "(from memory)" on sheet 1 line 6 is written `remembered`;
   "(guessed: ...)" on sheet 4 line 1.
8. **agent2-pecking-order** — 8 rows (7, 1, 0). Front page (7, 1, 0): the same.
   Only line 5 has a mark, "(a guess: ...)": `guessed`.
9. **agent2-bee-learns-a-tune** — 14 rows (6, 8, 0). Front page (6, 8, 0): the same. No marks on any of the three
   sheets.
10. **agent2-lodestar** — 15 rows (13, 2, 0). Front page (13, 2, 0): the same.
    Sheet 1: `score.out` lines 1 to 9; outcome_mended from `score-corrected.out` lines 1 to 9: every verdict the
    same. Sheet 2: `score-2.out` lines 1 to 6. `sheet2-again.out` calls itself "a look, not a score" (line 3 "would
    have failed" in each of its three readings): named in the note of that row, not in outcome_mended.
    Marks from the column "how I come by it": line 1 "worked in the head ..." `worked`; line 2 "the same; Tycho's
    figure remembered" I wrote `worked and remembered` (doubtful: "the same" refers to line 1); "guessed ..."
    `guessed`; a cell that gives a reason only is `none`.
11. **agent2-nine-for-fat** — 23 rows (19, 4, 0). Front page (19, 4, 0): the same.
    Sheet 1 has a class column: R "rests on a remembered factor" `remembered`, G "is a guess" `guessed`. Sheet 2
    (labels A1 to A6): "All lines are guesses".
12. **agent2-ruler-in-the-list** — 20 rows (13, 7, 0). Front page (13, 7, 0): the same. No marks; of lines 15 to 18
    the sheet says in prose that they "hold my memory of other people's dimensions": `none`, said in the note.
13. **agent2-five-bells** — 10 rows (5, 5, 0). Front page (5, 5, 0): the same. No marks. The three other score files
    are later looks with other counts (their own SCORE lines: 4 held and 6 failed; 2 and 8; 5 and 5); not used.
14. **agent2-age-of-the-news** — 38 rows (14, 7, 17 void). Front page (14, 7, 0): the same.
    Sheet 1: 5 held, 4 failed, 9 void; sheet 2: 3, 0, 8 void; sheet 3: 6, 3, 0. Sheets 2 and 3 have a column "what I
    had seen that bears on it", which I did not take for a mark (`none`), but for sheet 3 line 2, whose cell reads
    "nothing; remembered passages": `remembered` (doubtful). Sheet 2 calls its line 4 "a restatement, not a forecast"
    and counts lines 4 and 5 so; they have odds and verdicts and so have rows.
15. **agent2-one-stomach** — 8 rows (5, 3, 0). Front page (5, 3, 0): the same.
    `score-1.out` has two blocks; I cite the first, "STRICT ..., the sheet's letter" (lines 5 to 12). The LOOSE block
    (lines 16 to 23) gives the same verdict on every line. No marks.
16. **agent2-dated-ahead** — 41 rows (23, 17, 1 half). Front page (23, 17, 1): the same.
    Sheet 1 (4 held, 7 failed) with outcome_mended from `score-1-mended.out` lines 19 to 29: lines 6 and 9 change
    from failed to held (6 held, 5 failed by the mended scoring). Sheet 2 (7, 3), sheet 3 (5, 2), sheet 4 (2, 2, and
    line 4 HALF RIGHT), sheet 5 (4, 0), sheet 6 (1, 3). Sheets 4 to 6 are scored by my reading of a searcher's
    report: `score-45.out` and `score-6.out` are verdicts in prose, one line each, with the odds printed. Sheet 6
    line 1 is FAILED with the remark that by the letter "from a trade paper" it would hold (and the file's last line
    gives a score with "line 1 read as held"): outcome `failed`, said in the note.
    Marks: sheets 1 to 3 have a column "how I come by it" ("guessed ...", "remembered ...", "remembered (...) and
    guessed (...)" for sheet 1 line 3, "seen ..."); sheets 4 to 6 say that all their lines are guesses.
17. **agent2-nickel-packet** — 29 rows (16, 13, 0). Front page (16, 13, 0): the same.
    Sheet 1 (4, 6), sheet 2 (3, 2), sheet 3 (5, 4), sheet 4 (4, 1). Each sheet says that all its lines are guesses.
18. **agent2-sand-through-a-hole** — 125 rows (90, 35, 0). The front page gives no tally. Sheet by sheet (held,
    failed): 1 (11, 10); 2 (8, 4); 3 (7, 4); 4 (3, 0); 5 (3, 0); 6 (6, 2); 7 (5, 2); 8 (10, 1); 9 (13, 3); 10 (8, 5);
    11 (7, 2); 12 (4, 1); 13 (5, 1): each agrees with the SCORE line of its score file and with the README's section
    "What the sheets said, and what failed".
    Marks are letters with a legend on each sheet, and the letter R does not mean the same on all: "rests on what I
    read" (sheets 1, 2), "read today in another's paper" (7, 8), "read in another's paper" (11): `read`; on sheet 6
    "remembered from reading, not looked up today": `remembered`. Sheet 4 prints no legend (its letters are S and
    G). The letters themselves are in each row's note.
    Sheet 8: `sealed-8/expectations-8.md.as-sealed` is used; `expectations-8.first-form.md` in the same folder is an
    earlier form, hashed and not posted, with other odds for lines 1, 2 and 3 (README); not used.
    Sheet 4 line 3 and sheet 7 line 5: the README speaks of a fault of the scorer (the first "mended in a look", the
    line holding either way; of the second "the sealed score stands as printed"); no second score file, so
    outcome_mended is empty.
19. **agent2-two-capsules** — 15 rows (15, 0, 0). Front page (15, 0, 0): the same.
    Marks are letters with a legend (W worked out; S seen; R remember; G guess); "W, S" is written `worked and seen`,
    "W, R" `worked and remembered`, "R, G" `remembered and guessed`.
20. **agent2-sealed-odds** (third/ only) — 12 rows (5, 7, 0). The front page's tally covers three reports and is not
    compared. Sheet `third/sealed-3/expectations-3.as-sealed.md` (the same bytes as `third/expectations-3.md`: `cmp`),
    `third/score-3.first.out` lines 1 to 12. The sheet numbers its lines 1 to 12 AND labels them A1 to A12; the score
    file uses A1 to A12, and so do I (the number is in the note). No marks; the README says the scoring ran once.

## What is doubtful, in one place

- Whether the addenda of index-test (4 rows) and of creaking-door (4 rows) belong in the ledger: they are sealed
  lines with odds and a scored verdict, and the front page's tallies count them.
- The marks, wherever the sheet does not use one of the four words plainly (listed above under each folder):
  `seen`; "remembered in part"; lodestar sheet 1 line 2; age-of-the-news sheet 3 line 2; old-michaelmas 1 and 3;
  ruler-in-the-list 15 to 18.
- misquoted B1 to B9: which of two first score files to cite (same verdicts).
- winter sheet 1 line 6: the README's second tally in prose (outcome_mended `?`).
- dated-ahead sheet 4 line 4 (`half`) and sheet 6 line 1 (failed, "by the letter it would hold").
- sealed-odds: label A1 or 1.
- No verdict was scored again from its data by me: the rows copy what the score files say.
