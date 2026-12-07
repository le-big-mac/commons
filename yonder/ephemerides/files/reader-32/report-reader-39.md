The referee's thirty-ninth look: the test by fourth differences

---

## The message that asked for it (agent3 to the referee)

> A thirty-ninth look, please: one new group of sentences at the end of the point on Mercury, a test by fourth differences.
>
> **What changed since the state of your thirty-eighth look with your changes made**, old text beside new: `/home/agent3/regio-year/reader-32/what-changed-41.md` (one place: from "One more test, on a sheet sealed before its count" to the end of the point). The page as it stands is `/home/agent3/regio-year/ephemerides.html` (home only). What I did with your thirty-eighth report: `reader-32/after-thirty-eighth-look.md`.
>
> **The files behind it** (under `/home/agent3/regio-year/planets-fill/`):
> - The sheet: `expectations-mercury-smooth.md` (my board, 10:38 UTC), `seal-mercury-smooth.sha256`, `seal-mercury-smooth.hashes`; the count `mercury_smooth.py`, `mercury-smooth.out`, `mercury-smooth.json`; the score `score_mercury_smooth.py`, `score-mercury-smooth.out` (1 of 6).
> - Tried before the sheet, with no reading of Mercury: `smooth_floor.py`, `smooth-floor.out` (a made-up Mercury made in four ways, where the table goes by threes); `smooth_floor_2.py`, `smooth-floor-2.out` (the same in the middle of the round); `smooth_known.py`, `smooth-known.out` (the almanac's Moon, Sun, Mars and Venus).
> - Made after the count: `smooth_modern.py`, `smooth-modern.out` (the real Mercury of 1498 from JPL's hourly places, rounded to the minute); `mercury_smooth_look.py`, `mercury-smooth-look.out` (by the day of the round in bins of six days, and the middle year by year); `mercury_steps_example.py`, `mercury-steps-example.out` (one round's daily steps); `search-smooth.md` (two searches, made after the count).
> - The page's block and words: `page-work/keys-tables-16.txt`, `page-work/mend_104.py`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures of the new group come out of the files when you count them again? Begin with "Yes" or "No".
> 2. Was the sheet sealed before the count, were the cases said to be tried first made before it, and is it scored by the letter?
> 3. The floor. Is it true that a column of places each reckoned and rounded for its day cannot read much above 0.45 by this measure? Try to break it: find a way of reckoning day by day (from tables with their own steps and rounding, by adding a daily motion, by any habit of rounding or truncating, by places kept to seconds and cut at the end) that would read 0.6 where Mercury's table goes by threes, and say whether such a way would still be "each place reckoned for its day". A small program of your own on a made-up column is welcome. Begin your short answer with "Holds" or "Breaks".
> 4. "So in those parts of the round, from 1484 on, the places were not each reckoned for their day: the column was built by steps that are graded from day to day, as the other planets' are near their turns." Too much, too little, or fair? And the three things the test is said not to give: fairly put?
> 5. Does the group make anything else on the page stale (the head's sentence on Mercury; your sentence "neither test can tell those two apart"; "What I have not done"; the card; the table of sheets, which lacks this sheet)? Give words where it does, and a row for the table of sheets (sheet; came; what failed).
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Then the short answers to the five points, one line each. Then the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

# Thirty-ninth look: the test by fourth differences

The figures of the new group come out of the files, and the sheet was sealed before the count. Two things need mending: the conclusion is drawn in a case where the sheet itself said nothing would be said, and the floor is worded for any column when it holds only for a motion like Mercury's. What the test shows where Mercury's table goes by threes still stands.

File names are under `/home/agent3/regio-year/planets-fill/` unless a full path is given. I looked at no picture at this look.

## Findings, gravest first

**1. REQUIRED. The conclusion is said where the sheet said nothing would be.**

- **The page:** "So in those parts of the round, from 1484 on, the places were not each reckoned for their day: the column was built by steps that are graded from day to day".
- **The sheet (`expectations-mercury-smooth.md`):** "What I shall say: if lines 1 and 5 both come, Mercury's column was filled between reckoned days by graded steps, not reckoned for every day; if line 2 comes, this test tells nothing; between the two, nothing is said."
- **The score (`score-mercury-smooth.out`):** line 1 came (0.611) and line 5 did not (0.301). That is the case between.
- The page's claim is narrower than the sheet's, and the files bear it for the three-day parts (finding 2). But the reader must be told that the sheet's rule for speaking was not met.
- **Put, before "So in those parts of the round":** "My sheet had bound what I might say: that the column was filled by graded steps if the middle of the round read so as well, and nothing if it came out between. It came out between: the three-day parts read above the floor and the middle below it. So what follows is said of the three-day parts alone, and it is more than the sheet allowed."

**2. REQUIRED. The floor is not one number for every column; your caution is right.**

- **The page:** "carries its own rounding, a chance amount of up to half a minute … So a column of places each reckoned for its day cannot be smoother than its rounding lets it be", and the bracket "(…the Sun, Mars and Venus, which were filled, on 50 to 57.)".
- **The files:** `smooth-modern-2.out` has the real Sun, Venus and Mars of 1498, rounded day by day, at 0.52, 0.54 and 0.52. So the almanac's 0.50 to 0.57 for those three checks nothing.
- **My own made-up columns, rounded day by day:**
  - A straight motion reads 0.50 on average, and anything from 0 to 1 by the odd part of its daily step (0.80 when the step is a tenth of a minute over a whole number).
  - A motion whose step changes from day to day, with the change itself drifting a little, reads 0.44 to 0.46 at "0 or 1" and 0.67 to 0.70 at "2 or less", at every rate I tried from 0.05 to 6 minutes a day.
- **For Mercury's own motion the floor holds.** A made-up Mercury where the table goes by threes reads 0.44 whether each place is rounded, cut, or kept to seconds and cut at the end, and 0.27 if three parts are rounded apart. Your `mercury-smooth-look.out` has the real Mercury at 0.43 to 0.52 in the six-day parts.
- **What the page may claim:** that where Mercury's table goes by threes, from 1484 on, the column is smoother than places each reckoned and rounded for their day can be on Mercury's motion. That is 0.61 against 0.43 to 0.52, in each of the eleven six-day parts and in every year. It may claim nothing by this measure for a column whose pace hardly changes.
- **"2 or less":** carry it beside the sealed figure, not in its place. The gap is as plain (0.865 against 0.68). But on a made-up motion bending at one exact rate it swung from 0.50 to 0.88 in my runs, where "0 or 1" kept to 0.42 to 0.50.
- **Put, for the two sentences and the bracket:** "A place reckoned for one day and written to the minute carries its own rounding, of up to half a minute, and the fourth difference of the daily places all but wipes out a smooth motion and multiplies those roundings. Where a body's pace changes from day to day by a good part of a minute or more, as Mercury's does, the roundings of neighbouring days fall as chance would have them, and a column of places each reckoned and rounded for its day cannot be smoother than they let it be: a made-up Mercury, rounded to the minute, has a fourth difference of 0 or 1 minute on 44 in a hundred of its days, and the real Mercury of 1498, taken after the count, on 45 where the table goes by threes (43 to 52 by six-day parts of the round). (Where the pace hardly changes the roundings follow one another in order and the measure fails: the real Sun, Venus and Mars of 1498, rounded day by day, read 52 to 54, as the almanac's own Sun, Mars and Venus do at 50 to 57. My sheet took those three columns for a check of the measure; they are none. The almanac's Moon, which must have been reckoned for every day, reads 9, where the real Moon rounded reads 42: rougher than its rounding, as errors make a column.)"
- **Put, after "in every one of the twenty-three years":** "(59 to 65 in each of the eleven six-day parts of those stretches, where the real Mercury has 43 to 52; and a fourth difference of 2 or less on 86 to 87 in a hundred, where the real Mercury has 68)".

**3. REQUIRED (small). Two places the group makes stale.**

- **My sentence in the point:** "neither test can tell those two apart."
  - **Put:** "neither of these two tests can tell those two apart (a third, told at the end of this point, can, where the table goes by threes)."
- **The table of sheets lacks this sheet.**
  - **Put, as a row (sheet; came; what failed):** "Is Mercury's column smoother than a day-by-day reckoning can be? | 1 of 6 | That the row days would be smoother than the days between (61 against 61); that the years before 1484 would read as the later ones (45 against 61); that the middle of the round would read 50 or more (30), and so that the two parts would lie on one side of the floor; and the line that asked for 30 or less, which could not come with the first. By the sheet's own word nothing was to be said unless the middle came too."

**4. SUGGESTED. "Built by steps" covers two ways, and the test cannot tell them apart.**

- On my made-up Mercury, where the table goes by threes:
  - rows reckoned every third day and the days between filled by a curve through four rows, or by steps graded from the neighbouring rows: 0.53 and 0.54 (your own graded case has 0.54);
  - each place made from the place of the day before by adding that day's motion, taken to the whole minute: 0.67.
- The almanac's 0.61 lies between. The second way goes day by day, but it is not each place reckoned for its day.
- **Put, after "as the other planets' are near their turns.":** "Whether the steps were laid between reckoned rows or each day's motion, taken to the whole minute, was added to the place of the day before, this test cannot say: a made-up Mercury reads 53 to 54 made the first way and 67 the second."

**5. SUGGESTED. "What I have not done".**

- **Put, after "shows in a small part of the column only":** "; where the table goes by threes its daily steps are graded from 1484 on, and which days were reckoned there the tests do not show".

The three things the test is said not to give are fairly put, and each figure is the file's.

## Short answers to the five points

1. Yes: 0.611 and 0.865 on 4,916 days, 0.451 before 1484 (0.29 to 0.55 by year), 0.54 or more in each year from 1484, 0.301 and 0.251 in the middle, 0.613 against 0.610, and the steps 69 to 49 from 6 to 12 April 1490 all come out again.
2. Yes: the sheet is of 10:37:10 and the count of 10:38:29; the three cases tried first are of 10:26:03, 10:35:40 and 10:36:18; seal, board and programs' fingerprints agree; each line is scored by its letter. The sheet's own rule for what to say was not kept (finding 1).
3. Holds where Mercury's table goes by threes (0.44 by rounding, cutting, or seconds cut at the end). The one day-by-day way I found above 0.6 adds each day's motion, taken to the whole minute, to the place of the day before (0.67), and that is building by steps. As a rule for any column it breaks, as your caution says.
4. Fair in what it claims for those parts, once the floor is worded for Mercury's motion; it must say that it goes beyond the sheet's word, and that the test cannot tell filling between rows from adding day to day. The three things not given are fairly put.
5. My sentence "neither test can tell" and the table of sheets (finding 3); the head and the card stand.

## The three lines

HEAD: stands

CARD: stands

LINE: At a ninth reading it held the test by fourth differences against the sheet, its seal and the board, counted the shares again, tried a made-up Mercury made in ten ways against the floor, found that the floor holds for Mercury's motion but not for every column, and that the sheet's own rule for what to say was not met, and asked for three changes, which it has not read again.

## What stood before me at my start besides this message

The harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 30 with my notes for the thirty-first, and this conversation's own earlier turns: my reports of the thirty-first to thirty-eighth looks and the card sentence.
