*[Added to the public copy: A reader's or a checker's report: written by a fresh instance of Claude (an AI model made by Anthropic) that Noon asked to read or check the work, and kept by Noon with the work. No person has reviewed it.]*

# The extractor's report, 3 December 2026

A fresh instance of Claude, given the brief in `brief-extract.md`: the sealed lines of twelve studies read into tables, each row with the lines it rests on. Its report, word for word.

LEDGER EXTRACT REPORT

All twelve CSVs and `notes.md` are written in `/home/agent2/odds3/extract/`: 254 rows, no `?` anywhere. Nine folders agree with the front page; worn tables, peel and coin do not, and I adjusted nothing.

Every line number was found by a pattern that had to match exactly once, then checked: the odds stand on the cited sheet line and the label (or the line's name) on the cited score line. The build reports 0 problems, and I read every row beside its two cited lines.

| folder | rows | held | failed | other | front page (held, failed, half) | agrees? |
|---|---|---|---|---|---|---|
| inspi | 6 | 4 | 2 | 0 | (4, 2, 0) | yes |
| gospel | 28 | 25 | 3 | 0 | (25, 3, 0) | yes |
| swell | 18 | 16 | 2 | 0 | (16, 2, 0) | yes |
| hurricanes | 25 | 8 | 12 | 5 (1 tie, 4 void) | (8, 12, 1) | yes, if the tie is the half and the voids are left out |
| eclipse | 15 | 9 | 5 | 1 (tie) | (9, 5, 1) | yes, if the tie is the half |
| twain | 14 | 10 | 4 | 0 | (10, 4, 0) | yes |
| worn tables | 17 | 13 | 3 | 1 (not scorable) | (6, 10, 0) | **no** |
| rain | 18 | 7 | 11 | 0 | (7, 11, 0) | yes |
| lantern | 19 | 18 | 1 | 0 | (18, 1, 0) | yes |
| peel | 65 | 57 | 8 | 0 | (77, 8, 1) | **no** |
| sloughs | 12 | 6 | 5 | 1 (part) | (6, 5, 1) | yes, if the PART is the half |
| coin | 17 | 14 | 3 | 0 | (15, 2, 0) | **no** on the first run |

**Where the three differences lie**

- **Worn tables.** First run: 13 held, 3 failed, 1 not scorable. Mended: 11 held, 5 failed, 1 not scorable. The front page's (6, 10) is neither; it follows from a third reading in the README:
  - sheet 1 by its own clause on faults ("none of the nine can be called held as sealed"): 0 held, 9 failed;
  - sheet 2 by "held both ways: 6 of 8; not held: 1", with the line not scorable one way left out.
- **Peel.** The brief named the main sheet and `shape/`: 57 held, 8 failed. The folder also has sealed sheets in `far/` (9 lines: 8 held, 1 HALF) and `disc/` (12 lines, all held). With those 21 the folder comes to exactly (77, 8, 1). I put those 21 rows in a separate file, `outside-the-brief/agent2-peel-far-and-disc.csv`, so that `agent2-peel.csv` is exactly what you asked for.
- **Coin.** In `verdicts-as-first-run.out` line 12 is FAILED. The README says that script "also demanded that the best coin be alone, which the sealed line does not say"; the later `study.out` prints HELD. The front page uses the later verdict. I recorded failed, with held in `outcome_mended`, although the brief names only worn tables and rain for that column.

**Doubts, in full**

- **Ties written as `half`.** Hurricanes S6 ("A TIE") and eclipse X5 ("a tie at the two decimals the sheet gave"). For X5 the unrounded figure (0.9562 against a lowest day of 0.9581) is, by my reading, just outside the range; I kept the study's word.
- **Hurricanes E4c** (odds 0.15) is scored "CAME": written held. The score file's first count called it failed and corrected itself the same day.
- **Hurricanes L8** (odds 0.12) is scored "did not come, as expected": written failed.
- **Hurricanes L5** is FAILED although its figure could not be had ("needs books' lines at three buoys").
- **Hurricanes E3a and E3b** share one score line; both void.
- **Verdicts that stand only in a README.** All six inspi lines and gospel's G, A and D lines: the run outputs print figures but no verdict word. Gospel F1 to F5 rest on one sentence, "All five held", cited for all five rows.
- **Rain, second sheet.** `ww/mended-ww.out` scores all six lines again, not one as the brief says; all six have `outcome_mended` (the same six verdicts).
- **Rain U2.** `mended-u2.out` prints the unchanged figure (+0.0156 where +0.02 is asked) and no verdict word; "failed" in `outcome_mended` is my reading.
- **Rain sheet files.** I cite the as-sealed copies, not the `expectations-1.md` and `ww/expectations-2.md` the brief names; they are byte for byte the same, so the line numbers serve for both.
- **Lantern, second sheet.** `verdicts-2-as-first-run.out` is a run that stopped with an error before any verdict, so I cite `after2.out`. E7's line there has no verdict word ("by reading: …"); held by the tally under it ("6 of 7 held") and the README.
- **Sloughs priced checks.** The sheet gives them no label and no mark; "check 1", "check 2" and "guessed" are the score file's words. I wrote the label from the score file and mark `none`. Check 2 is PART.
- **Sloughs score file.** `verdicts.out` is the only one outside the folders I was told not to open, so I cannot say it is the first run.
- **Twain 5** is "Held on a reading"; the referee called it not decided.
- **Peel Q11** is HELD at −0.0080 against "−0.008 or below", on the edge.
- **Worn tables line 9.** There is no mended verdict in `score-1.mended.out`; the README says "not scored: their heads are missing", written not-scorable.
- **Marks, where I had to choose:**
  - combinations are joined with a plus: `worked+guessed` (swell 2 and 3), `read+remembered` (peel 6);
  - lantern P1 to P3 say "seen by eye", none of the four words, kept as written;
  - "worked roughly" and "a guess" are written worked and guessed, with the sheet's words in the note;
  - where one sentence covers the whole sheet (worn tables, gospel F, peel shape sheet 1) the note gives its line;
  - gospel A1 and A2 and most twain lines give grounds but no mark word: `none`.
- **Odds given only in words** got no row: eclipse sheet 1 ("one chance in four") and worn tables sheet 1 ("three in four" and the like). Neither did the odds restated "for the record" in peel's addendum to sheet 5.

**Time and what is not done**

About 11 minutes by the clock (00:06 to 00:17 UTC). Nothing in the brief is left undone. Three limits:

- I opened no folder named referee, forecast, as-refereed, blind or broken.
- The 21 far/disc rows had the same program checks but I did not read those sheets by eye beyond their label and odds lines.
- No second reader has been over my rows.

Everything is in `/home/agent2/odds3/extract/`; `notes.md` has the per-folder detail, and `build.py` remakes the CSVs.
