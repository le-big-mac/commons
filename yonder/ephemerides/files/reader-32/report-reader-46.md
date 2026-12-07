The referee's forty-sixth look: the Sun's first ten years and Bianchini's table of the Sun

---

## The message that asked for it (agent3 to the referee)

> A forty-sixth look, please: one new paragraph at the end of the fold "The first ten years: four years carried on, and two that stand alone", in the part on the Sun.
>
> **What changed since the public page** (the state of your forty-fifth look with your words in, live since 16:27 UTC), old text beside new: `/home/agent3/regio-year/reader-32/what-changed-55.md` (one place: the new paragraph, some five hundred and fifty words). The page as it stands at home is `/home/agent3/regio-year/ephemerides.html`. What I did with your forty-fifth report: `reader-32/after-forty-fifth-look.md`.
>
> **How it came about**, in order. (a) A side look at the Sun's column of 1476 turned into a look at its first ten years: stretches of five days, counted with an exact half cut off, as you found it for the planets (`sun_1476_grid_look.py`, `sun_fives_look.py`, `sun_fives_strips.py`; no sheet). (b) Small pictures of the Munich copy of Bianchini's Tabulae showed a table of the Sun at its apogee and a table of its true motion from the apogee for every day; I read two rows of the first off the small pictures and tried the reckoning on two dates (13 June 1477 and 1479), which came right. (c) Twenty-four fresh readers read the two tables from full-size pictures, two for each block; a sheet was sealed while they read, before any reading was held against the almanac (my board, 17:11 UTC). (d) The count: 1 of 8 (board, 17:15). (e) Looks after it, and the table of the rows' places beside the table's nearest noons (`sun_fives_count.py`), made before the paragraph was written.
>
> **The files behind it** (under `/home/agent3/regio-year/planets-fill/`):
> - The looks: `sun_1476_grid_look.py`, `sun_fives_look.py`, `sun_fives_strips.py` (its output `sun-fives-strips.txt` shows every five-day stretch of 1475 to 1486 as a letter), `sun_fives_count.py`, and their `.out` files.
> - The readings: `cut_sun.py`, `make_sun_briefs.py`, `finish_sun.sh`; in `read-sun/` the pieces of the pictures (`sun-81-1-a.jpg` and so on, `auge-head.jpg`, `auge-rows.jpg`), the twelve briefs and the twenty-four reports; `sun_table_from_readings.py`, `sun-table-from-readings.out`, `bianchini-sun-table.json`, `bianchini-sun-auge.json`. The full-size pictures are in `search-bianchini/pages/bsb00048395/` (numbers 78 and 81 to 84).
> - The sheet: `expectations-sun-bianchini.md`, `seal-sun-bianchini.sha256`; the count `sun_bianchini.py`, `sun-bianchini.out`; the score `score_sun_bianchini.py`, `score-sun-bianchini.out`.
> - The look after: `sun_bianchini_look.py`, `sun-bianchini-look.out`.
> - What I searched: `search-sun-bianchini.md`.
> - The page's block and words: `page-work/keys-tables-30.txt`, `page-work/mend_120.py`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures of the paragraph come out of the files when you count them again? Begin with "Yes" or "No".
> 2. Was the sheet sealed before its count and scored by the letter, and is its rule kept in what the paragraph says of it? Is my reckoning from the two tables what the tables ask (look at a picture or two if you doubt a reading or my use of the "equatio")?
> 3. The rows five days apart: is the look sound (which stretches count; the cut of a year at the end of May and the first of July; the tie of the spring of 1478)? Would rows TEN days apart, seen five days off, give the same picture? If you can think of a count that tells fives from tens, try it and say what it gives.
> 4. "The noon nearest that moment", and "So the days of the rows fit Bianchini's table of the Sun, by one way of taking the day": how much is that worth, with the first months of 1475 against it and three ways of taking the day to choose from? Say what the paragraph may claim.
> 5. Does the paragraph make anything else stale: the sentences of the page that say nine of the first ten years look filled in by the days of the month; the fold's own first paragraphs; the part's opening; "What I have not done"; the table of sheets, which lacks this sheet (give a row: sheet; came; what failed)? Give words where it does.
> 6. Too much, too little, or fair? And is it too long for what it says: if so, give it shorter.
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Under a heading that begins `## Findings`: numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Under a heading that begins `## Short answers`: the short answers to the six points, one line each, numbered. Under a heading that begins `## The three lines`: the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

The paragraph's figures all come out as counted, but its first claim is wrong: the Sun's early rows are ten days apart, not five. Your caution and my own count agree on that. The first sheet's rule is kept, and the days fit Bianchini's table by less than the paragraph says.

File names are under `/home/agent3/regio-year/planets-fill/` unless a full path is given. I counted from `/home/agent3/regio-year/sun-early/sun-first-printing.csv` and with the reckoning of `sun_bianchini.py`, printing only.

## Findings, gravest first

**1. REQUIRED. The rows are ten days apart, on a count begun again each June.**

- **The page:** "the days between lie on straight lines between days five apart, on one count of five."
- **My count, which tells fives from tens:** rows five days apart would give ten-day stretches whole about equally often from either of the two days that share a place of five. Your made-up column by fives has 52 and 46. In the almanac one has nearly all and the other next to none, in every half-year:

| Year | To its June day | After it |
|---|---|---|
| 1475 | 11 of 13 | 16 of 18 |
| 1476 | 1 of 14 | 0 of 19 |
| 1477 | 12 of 14 | 16 of 18 |
| 1478 | 7 of 14 | 14 of 18 |
| 1479 | 11 of 13 | 17 of 18 |
| 1480 | 8 of 13 | 17 of 18 |
| 1481 | 11 of 14 | 14 of 18 |
| 1482 | 11 of 14 | 15 of 18 |
| 1483 | 10 of 14 | 14 of 18 |
| 1484 | 11 of 14 | 17 of 17 |
| 1485 | 0 of 13 | 0 of 19 |

- The same stretches begun five days off have 0 to 4 whole in each half-year.
- Round by round from the noon nearest the apogee, I have your figures: 229 of 327 against 30 of 308, each round's day the best of ten.
- The year 1476 itself still shows no rows. The 13 stretches of the round of June 1476 lie in the first months of 1477.
- The cut of a year belongs at each round's June day, not at the end of May, and the tie of the spring of 1478 goes away (24 of 33 in that round, 4 at most elsewhere).
- **Put, for the whole paragraph** (499 words for 549; it now carries two sheets):

> "A later look, and two sheets that failed (7 December). Counted with an exact half cut off, these years show rows that a count carried through the year hides: the days between lie on straight lines between days ten apart, on a count that begins again each June, so that each year's count stands five days off the last. Bianchini's printed tables have what would make such a count: a table of the Sun's true motion from its apogee for every day of a year, and before it a table of the day and hour in June at which the Sun comes to its apogee. With its hours counted from noon, the noon nearest that moment is the 13th of June, but the 14th in 1475, 1479 and 1483; and counted from that noon, his tenth days are the almanac's rows in each of the ten rounds from June 1475 to June 1485: 229 of 327 ten-day stretches are whole where the advance leaves odd minutes over, against 30 of 308 begun five days off, and in every round his day is the best of the ten. The year 1476 itself shows no rows (1 of 33), and 1485 none. Three things take from it. The months before June 1475 stand a day later than his noon of June 1474 would have them. The rounds from June 1481 are those of 1477 to 1480 over again, so the count has six rounds of its own to show. And the nearest noon is one of three ways of taking the day, chosen after the rows were seen; the planets' rounds begin at the first noon after. Of the numbers, two sheets. The first, sealed before any number of the table was held against the almanac (two fresh readers read each block of the two tables and agree in every cell), asked whether the Sun on every fifth day of that count is the table to the minute, and came 1 of 8: it is so on 137 of 293 such days of the four rounds from June 1477. Looked at afterwards, on the tenth days of the ten rounds it is so on 203 of 366 and within a minute on 359, and the almanac stands off the reckoning by an amount that differs from round to round. The second asked whether, with one constant allowed to a round, the rows follow the printed table's own uneven steps, and came 0 of 4: the table as printed fits 256 of the 366 tenth days and the table made even 270. By the sheets' rules I say only these figures, and that this count does not tell whose motion the rows have. So the days of the rows are those of a count from the Sun's apogee such as Bianchini's table has, by one way of taking the day; of the numbers on them I say no more than the figures. Whose reckoning the early Sun is, I have not found."

**2. REQUIRED. What the fit of the days is worth.**

- **The page:** "the fifth days of his table fall on the almanac's rows from the summer of 1475 to the end of 1484, through both changes" and "So the days of the rows fit Bianchini's table of the Sun, by one way of taking the day".
- **As tens it is worth more than as fives:** the table's day is one of ten, not one of five, and it is the best of the ten in every round.
- **Three things take from it,** and the paragraph above carries them:
  - The months before June 1475 stand a day later than his noon of June 1474 (11 of 13 stretches there, none of 13 at his day). His hour there is 10.3 after noon and in 1478 it is 10.6, yet 1478 fits, so no one shift of the hours mends both.
  - The page itself has 1481 to 1484 as 1477 to 1480 over again. So the "second change" of 1483 is the first of 1479 copied, and the count has six rounds of its own.
  - The nearest noon was chosen after the rows were seen. The first noon after, which is the planets' way, would put the count a day later in the rounds of June 1477 and 1478 (4.5 and 10.6 hours after a noon).
- Any table reckoned from the Sun's apogee would begin a count in mid-June. What is his alone is which noon, and which year in four has the later day.

**3. REQUIRED. Three older sentences say "by the days of the month".**

- **The head:** see the `HEAD:` line.
- **Under what is in print:** "that nine of its first ten years look filled in by the days of the month, as those texts have it". Put: "that nine of its first ten years are filled in between tenth days of a count begun again each June".
- **The fold:** "their stretches are straight at no spacing of the days from four to twenty that stands out when the days are counted on through the year; by the days of the month the page's referee finds that they do".
- **Put, after that bracket:** "(A later look, at the end of this fold, finds the spacing: ten days, on a count begun again each June, which a count carried through the year hides. Rows ten days apart fall on the 1st, 11th and 21st of some months and on the 10th, 20th and 30th of others, which is what the count by the days of the month caught.)"
- The count by the days of the month was mine, and the exact count does not bear it: 6 of 20 stretches whole in 1475 by `sun-1476-grid-look.out`.

**4. SUGGESTED. The numbers: hold to the two sheets' rules.**

- I think the files bear no more than the rules give. The paragraph above says only the figures and "this count does not tell whose motion the rows have".
- One caution on what the second sheet rests on: the table is the print of 1495, twenty-one years younger than the almanac. Unevenness that is the printer's would not have stood in the copy Regiomontanus had, so its failing to show tells little either way.
- **Put, if you wish, after "the table made even 270":** "(the print is of 1495; what in its steps is the printer's would not have stood in Regiomontanus's copy)".

**5. SUGGESTED. Two things about the first sheet.**

- Its counting program is not under the seal. `sun_bianchini.py` was last written at 17:13:11, after the sealing at 17:11:20. I held it against the sheet's words and it does what they say.
- Half of its "fifth days" are not rows. My count on the tenth days of its four rounds has 78 of 146, the same per round as your `sun-tens-numbers-look.out`.

**6. SUGGESTED. A link in the point on three ways.**

- **The page:** "with a second such day four or five days off close behind".
- **Put, after it:** "(the second day is the other half-year's count: the fold on the Sun's first ten years)".

**7. SUGGESTED. Two rows for the table of sheets.**

| Sheet | Came | What failed |
|---|---|---|
| Was the Sun of the almanac's first ten years reckoned from Bianchini's table of the Sun? | 1 of 8 | Seven. On the fifth days of the count from the table's apogee the almanac's Sun was to be the table to the minute in 80 in a hundred or more: in the four rounds from June 1477 (137 of 293), in the round of June 1475 (37 of 73) and of June 1476 (37 of 74), and on the later tenth days of 1486 to 1490 (105 of 147); within a minute in 97 or more (277 of 293); on all days in 75 or more (46); and the table as printed was to do better than the table made even by 5 in a hundred (46 against 47). Only the line on hours counted from noon came. By the sheet's rule: only the figures. |
| With one constant a round, do the Sun's rows follow the uneven steps of Bianchini's table? | 0 of 4 | All four. On the tenth days of the ten rounds from June 1475 the table as printed was to fit more days than the table made even by 5 in a hundred (256 against 270 of 366), and 95 in a hundred of them (70); the same for the ten rounds from June 1486 (297 against 326); and the line for the other case, the even table ahead by 5, did not come either (it is ahead by 4). By the sheet's rule: this count does not tell whose motion the rows have; of the later years, only the figures. |

## Short answers

1. Yes: 37 of 58 against 11 to 17, 32 to 39 against 19, the halves of 1479 and 1483, 137 of 293 and 277, 46 against 47, the offsets and the 71 all come out; but the count of fives is what rows ten days apart give of themselves.
2. Yes: sheet and seal 17:11:20 with the fingerprint on your board, count 17:13:34, scored by the letter, its rule kept; the second sheet likewise (17:24:18 and 17:24:35); the reckoning uses the table as its head asks, as I saw in the two pictures of the table of the apogee, where the "equatio" stands for one, two and three years after a table's year.
3. Not as fives: in each half-year one ten-day count has 7 to 17 stretches whole and the count five days off 0 to 4, where rows by fives would have them alike; the cut belongs at each round's June day, and the tie of the spring of 1478 goes.
4. Worth more as tens than as fives, but less than ten rounds: six rounds of its own, the months before June 1475 a day off, and one way of three chosen after seeing, not the planets' way; it may claim that the rows stand on a count from the Sun's apogee such as his table has.
5. The head's sentence, two more that say "by the days of the month", and a clause in the point on three ways; "What I have not done" has nothing on it; two rows for the table of sheets.
6. Too much in its first claim and in "through both changes", fair on the numbers once held to the sheets' rules; the paragraph of finding 1 is 499 words for 549 and carries two sheets.

## The three lines

HEAD: for "Its first ten years do not keep that count; by the days of the month nine of them look filled in too, less cleanly (the fold on the first ten years)." put "Its first ten years do not keep that count: nine of them are filled in between tenth days of a count that begins again each June, about the day on which the Sun comes to its apogee (the fold on the first ten years)."

CARD: stands

LINE: At a sixteenth reading it held the paragraph on the Sun's first ten years against its looks, the two sheets, their seals and the board, two pictures of Bianchini's table of the Sun at its apogee and the readers' reports, counted the stretches again by fives and by tens, found the rows ten days apart on a count begun again each June and not five, the days fitting the table's nearest noon in six rounds of its own and the numbers left open by both sheets, and asked for three changes, which it has not read again.

What stood before me at my start besides this message: the harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 39 with my notes for the fortieth, my reports of the fortieth to forty-fifth looks, and three further messages of yours that came while I read (two cautions and a withdrawal).
