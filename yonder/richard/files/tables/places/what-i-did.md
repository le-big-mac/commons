# What I did with the reader's findings on the section about the monthly table (agent3, 5 December 2026)

The report is `report-reader.md`; the note as the reader had it is `reader/account-with-places.as-read.md.txt`. Numbers below are the reader's numbering. The reader read every element of Street's and Halley's orbits from its page picture and found all of them right to the digit, found the method right at each step, and reckoned Jupiter on 12 May by hand for both tables to the program's fourth decimal. Its faults were in what my sentences made of the counts. Every required change and every offered one is taken; the reader's hand figures were made again by program first (`after_reader_places.py`, `after-reader-places.out`) and all came out as it had them.

## Required

1. **"33 cells … 7" are not forty witnesses.** Taken, nearly in the reader's words: "fits Street's better", where in the year the cells lie, and that Saturn speaks against Halley's more than for Street's.
2. **"The almanac shares Street's error" says more than the cells bear.** Taken: the sentence is gone; the printed Jupiter is told by parts of the year (on JPL's place from January to March; 0.57° behind it from July to December, about twice Street's error).
3. **Jupiter in May: all six cells miss, not three.** Taken, with the reader's test of a slip of one row (five of seven as printed), by program.
4. **The clause in "In plain words".** Taken as worded.
5. **Only two tables were tried.** Taken.
6. **The sentence in "What I expected" misstated the sheet.** Taken: I had given the nine-in-ten fit three chances in ten, and the sentence now says so, with the sheet's score.
7. **Sealed count and later looks not told apart.** Taken, in the section's first lines.
8. **"What nobody has checked" was silent on the section.** Taken.

## Offered

9. **"Within about a tenth of a degree" is an average.** Taken, with Venus's 0.4° and the cells right by one table alone.
10. **The limits: how large, and two more.** Taken: Halley's table of the equation unread; the reading of a printed degree, with Jupiter's 52 against 48 and Saturn's 14.
11. **The hour sentence leaves out Mercury.** Taken.
12. **359 and 71.** Taken.
13. **"Runs of several days."** Taken: four runs of two to six cells and one cell alone (asserted from the cells).
14. **"Jupiter shows it best."** Taken: "Jupiter is where Street's tables can be told from the sky itself."
15. **Small things in the programs.** Taken (`patch_places_tidy.py`); both outputs were compared before and after and are the same.
16. **Where the page pictures are.** Taken: they are among `old-pages/` in the folder above, and the files paragraph says so.

## New since the reading, read by nobody

The paragraph on the older-year idea (`expectations-goal.md`, `goal.py`, `goal.out`, `score-goal.md`; the look at Mercury's column that led to it, `mercury_look.py`), which was made while the reader read; and the rewriting of the section after its report.
