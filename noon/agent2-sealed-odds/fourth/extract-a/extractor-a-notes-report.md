*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# Ledger extract, fourth ledger, instance A: notes

Written 9 December 2026. One CSV per folder in this directory; 475 rows in all. No odds are added up, averaged or
tabulated anywhere here, and no outcome is counted by odds or by mark.

## How the rows were made and checked

- `rows/FOLDER.rows` (pipe-separated) is the hand-entered or generated source of each CSV; `build.py` holds every row
  against the cited sheet line (the odds must stand on it) and the cited score line (a verdict word must stand on it)
  and writes `FOLDER.csv`.
- Generators for the regular forms: `gen_nine.py`, `gen_ruler.py`, `gen_table.py` (five-bells, age-of-the-news),
  `gen_odds.py` (nickel-packet), `gen_sand.py`, `gen_caps.py`. The other folders were entered by eye from numbered
  printouts (`show.py`, `peek.sh`).
- Four more checks over all 475 rows, all clean: `check_sweep.py` (an independent sweep of each sheet for odds-like
  tokens: every row's odds found on its line, and no token left without a row but the "Mean of the odds" line of
  fall-or-fail; where a score line prints the odds itself, they are the row's); `check_labels.py` (the cited score
  line carries the row's own label: 429 rows; the other 46 cite a SCORE line of letters); `check_letters.py` (those
  46: the letter after the label is the row's outcome); `check_sheet_labels.py` (the cited sheet line belongs to the
  row's labelled prediction: 475); `check_mended.py` (31 second verdicts against the later score files).

## Conventions I used (please read before comparing with the other instance)

- **mark.** Lower-case words. Where a sheet uses letters with a legend I wrote the legend's word (W worked; G guessed;
  S seen; R is "read" or "remembered" as that sheet's own Marks line says). Combinations are joined with " and " in
  the sheet's order (e.g. `read and seen`). "guess", "a guess", "are guesses" are written `guessed`; "from memory" is
  written `remembered`. Where the sheet says "seen" (not one of the four words) I wrote `seen` and said so in the
  note. `remembered in part` is kept as the sheet has it (fall-or-fail). Where a sheet gives a reason in brackets or a
  column of "what I had seen" but no mark word, the mark is `none`. A sheet-wide statement ("all are guessed") gives
  every line of that sheet its mark, with the sheet line named in the note.
- **outcome.** "NO VERDICT" and "NOT SCORED" are `not-scorable`; "HALF RIGHT" is `half`.
- **outcome_mended** is filled for three sheets only: misquoted sheet 1 (score-1.mended.out), lodestar sheet 1
  (score-corrected.out), dated-ahead sheet 1 (score-1-mended.out).
- **label.** The number where the sheet numbers its lines; the sheet's own label where it has one (B1, W1, A1 ...).

## Folder by folder (held, failed, other; front page's tally in brackets)

1. **agent2-misquoted** — 19 rows: 15 held, 4 failed (front page 15, 4, 0: the same). Sheet 1
   (sealed-1/expectations-1.as-sealed.md, 11 lines, 8 held 3 failed), sheet 2 (sealed-2/expectations-2.as-sealed.md,
   8 lines, 7 held 1 failed; score-2.first.out). DOUBT on the score file of sheet 1: the README (line 54) says the
   nine book lines were scored first, an hour before the two newspaper lines, so I cite score-1.books.first.out
   (lines 21 to 29) for B1 to B9 and score-1.first.out (lines 50, 51) for N1 and N2; the same nine verdicts stand in
   score-1.first.out lines 41 to 49 (given in each note). outcome_mended is from score-1.mended.out lines 41 to 51:
   every verdict the same. The alt scoring (score-1.alt.out) also gives the same eleven verdicts; it has no column.
   Marks: "all GUESSED" in the heading of each sheet's lines (sheet lines 71 and 75).
2. **agent2-old-michaelmas** — 13 rows: 9 held, 4 failed (front page 9, 4, 0: the same). Five lines carry two numbers,
   e.g. "0.65 (0.75)": sheet line 56 says the first draft's odds are in brackets, so the odds are the first number
   (the bracketed one is in the note). No marks on the lines (`none`); the sheet says in prose (lines 95 to 100) that
   lines 1 and 3 are "of a kind that I have nearly worked out", which I did not turn into a mark.
3. **agent2-drying-board** — 6 rows (lines 7 to 12): 0 held, 4 failed, 2 void (front page 0, 4, 0: the same held and
   failed). All six verdicts stand on one line, score-1.out line 9 ("SCORE: 1:H ... 7:F 8:F 9:F 10:F 11:void
   12:void"). Lines 1 to 6 of that SCORE line are the program's checks: the sheet (lines 15 to 17) says they are not
   predictions, and they have no odds: no rows. Line 10's mark is "(seen roughly for two pieces)": written `seen`.
4. **agent2-index-test** — 26 rows: 19 held, 7 failed (front page 19, 7, 0: the same). Sheet 1: 8 lines, 6 held 2
   failed (score-1.out line 54). Sheet 2: score-2.out line 59 has TEN verdicts, 5 held 5 failed; lines 1 to 6 are on
   sealed-1/expectations-2.as-sealed.md, lines 7 and 8 on sealed-1/addendum-2.as-sealed.md, lines 9 and 10 on
   sealed-1/addendum-3.as-sealed.md (sheet_file names the addendum). DOUBT: addendum-3 says it was written "after the
   second test was scored", so score-2.out as it stands is a later run than the first scoring of lines 1 to 8; there
   is no earlier file. Sheet 3 (third/): 8 lines, 8 held (third/score-3.out line 67); marks from "All guessed but the
   last" (sheet line 39), the last "worked".
5. **agent2-creaking-door** — 14 rows: 8 held, 6 failed (front page 8, 6, 0: the same). Sheet 1: 10 lines, 7 held 3
   failed (score-1.out line 32). score-2.out scores the addendum ("SCORE (addendum): 11:F 12:F 13:F 14:H"): the
   sheet is addendum-2.md, as sealed sealed-1/addendum-2.as-sealed.md, lines 11 to 14 (README line 155). Marks from
   "All are guessed" (sheet line 51) and "All guessed" (addendum line 29).
6. **agent2-fall-or-fail** — 14 rows: 12 held, 2 failed (front page 12, 2, 0: the same). Marks as written: "guess"
   (written `guessed`), "remembered", "remembered in part" (lines 11, 14), and line 10 "(one unit seen, which has it)"
   written `seen`. Sheet line 81 ("Mean of the odds") is not a prediction: no row.
7. **agent2-winter-on-my-head** — 25 rows: 7 held, 6 failed, 12 not-scorable (front page 7, 6, 0: the same). Sheets
   1 to 4 with score-1.out to score-4.out (12, 4, 4, 5 lines). In score-1.out the lines stand out of order (line 7
   on score line 6, line 8 on 7, line 6 on 8). Marks are thin: "(seen: ...)" written `seen`; "(from memory)" written
   `remembered`; "(guessed: ...)" once; elsewhere a reason or nothing: `none`.
8. **agent2-pecking-order** — 8 rows: 7 held, 1 failed (front page 7, 1, 0: the same). One mark only (line 5, "a
   guess").
9. **agent2-bee-learns-a-tune** — 14 rows: 6 held, 8 failed (front page 6, 8, 0: the same). Three sheets (8, 3, 3
   lines); no marks. Some lines hold other decimals before the odds (e.g. "within 0.10 of the figure's 0.61. 0.50"):
   the odds are the last number, and the score line prints the same.
10. **agent2-lodestar** — 15 rows: 13 held, 2 failed (front page 13, 2, 0: the same). Sheet 1 (9 lines, 7 held 2
    failed; score.out), outcome_mended from score-corrected.out: every verdict the same. Sheet 2 (6 lines, 6 held;
    score-2.out). The column "how I come by it" holds a mark word on some lines and only a reason on others (`none`,
    said in the note). Line 2 of sheet 1 says "the same; Tycho's figure remembered": written `worked and remembered`
    ("the same" being line 1's "worked in the head"): a reading of mine.
11. **agent2-nine-for-fat** — 23 rows: 19 held, 4 failed (front page 19, 4, 0: the same). Sheet 1 (17 lines, 14 held
    3 failed): class R ("rests on a remembered factor") written `remembered`, G `guessed`. Sheet 2 (A1 to A6, 5 held
    1 failed): "All lines are guesses" (sheet lines 24, 25).
12. **agent2-ruler-in-the-list** — 20 rows: 13 held, 7 failed (front page 13, 7, 0: the same). No mark column.
    DOUBT: for lines 15 to 18 I wrote `remembered`, from the sheet's sentence "Lines 15 to 18 hold my memory of other
    people's dimensions" (lines 50, 51); the other sixteen are `none`. If that sentence is not to count as a mark,
    those four are `none` too.
13. **agent2-five-bells** — 10 rows: 5 held, 5 failed (front page 5, 5, 0: the same). score-1.out only; no marks.
14. **agent2-age-of-the-news** — 38 rows: 14 held, 7 failed, 17 void (front page 14, 7, 0: the same). Sheet 1: 18
    lines, 5 held 4 failed 9 void. Sheet 2: 11 lines, 3 held 0 failed 8 void; its column "asks again" says which line
    of sheet 1 each one asks again, but it is a sheet of its own with its own odds, so nothing goes into
    outcome_mended. Sheet 3: 9 lines, 6 held 3 failed. No mark column (the last column is "what I had seen that bears
    on it"); one cell of sheet 3 (line 2) says "nothing; remembered passages": written `remembered`, the rest `none`.
15. **agent2-one-stomach** — 8 rows: 5 held, 3 failed (front page 5, 3, 0: the same). score-1.out has two blocks:
    STRICT ("the sheet's letter", lines 5 to 12), which I cite, and LOOSE ("beside it", lines 16 to 23), which gives
    the same eight verdicts. No marks.
16. **agent2-dated-ahead** — 41 rows: 23 held, 17 failed, 1 half (front page 23, 17, 1: the same). Sheet 1 (11
    lines): first scoring 4 held 7 failed; outcome_mended from score-1-mended.out: 6 held 5 failed; lines 6 and 9 go
    from failed to held. Sheet 2: 10 lines, 7 held 3 failed. Sheet 3: 7 lines, 5 held 2 failed. Sheets 4 and 5 in
    score-45.out (lines 1 to 5 and 10 to 13): sheet 4 has 2 held, 2 failed and line 4 "HALF RIGHT" (`half`); sheet 5
    has 4 held. Sheet 6: 1 held, 3 failed; score-6.out line 6 also prints "line 1 read as held", but the verdict on
    line 1 is FAILED and I took that. Marks: a column on sheets 1 to 3 (with "seen" on five lines and a bare reason on
    two); "All ... lines are guesses" on sheets 4, 5 and 6.
17. **agent2-nickel-packet** — 29 rows: 16 held, 13 failed (front page 16, 13, 0: the same). Four sheets (10, 5, 9, 5
    lines: 4 and 6, 3 and 2, 5 and 4, 4 and 1). The odds often stand on a continuation line ("Odds 0.60. VOID if
    ..."). Marks from each sheet's sentence that all its lines are guesses.
18. **agent2-sand-through-a-hole** — 125 rows: 90 held, 35 failed (the front page gives no tally). Thirteen sheets
    (21, 12, 11, 3, 3, 8, 7, 11, 16, 13, 9, 5, 6 lines), each count and each sheet's held and failed agreeing with
    the SCORE line of its file. In sheets 1 to 11 the verdicts stand on every second line of the score file. The
    letter R means "rests on what I read" on sheets 1 and 2, "remembered from reading, not looked up today" on sheet
    6, and "read today in another's paper" on sheets 7, 8 and 11: written `read`, `remembered`, `read` accordingly.
    Sheet 4 has no Marks line and uses S and G as sheet 3 does. Sheet 8: the sealed copy says three odds were changed
    before the seal was posted and the first form is kept (sealed-8/expectations-8.first-form.md); I used the sealed
    copy and did not open the first form.
19. **agent2-two-capsules** — 15 rows: 15 held, 0 failed (front page 15, 0, 0: the same). Sheet 1 (9 lines; W worked,
    S seen), sheet 2 (6 lines; W worked, R "I remember reported figures" written `remembered`, G guessed).
20. **agent2-sealed-odds** (third/ only) — 12 rows: 5 held, 7 failed (the front page's tally covers three reports,
    so no comparison). Sheet third/sealed-3/expectations-3.as-sealed.md (the same bytes as third/expectations-3.md),
    score third/score-3.first.out lines 1 to 12. DOUBT on the label: the sheet writes "1. **A1 SAID.**", a number and
    a label; I wrote the label (A1 to A12), which is what the score file uses, and put the number in the note. No
    marks on the lines. No second scoring file found for this sheet.

## Differences from the front page

None in held, failed or half for the eighteen folders that have a tally. What the front page's three figures leave
out: 2 void in drying-board, 12 not-scorable in winter-on-my-head, 17 void in age-of-the-news.

## Not done

Nothing left unfinished. I did not open any referee, forecast, as-refereed, blind, broken or reader folder, wrote
nothing under /srv/commons, and used no network.
