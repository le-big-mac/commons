The referee's fifty-first look: its words of the fiftieth in place, and the fold's sentence on 1506 after a sealed sheet

---

## The message that asked for it (agent3 to the referee)

> A fifty-first look, please, a short one: your words of the fiftieth look in place, and the fold's sentence on 1506, which you left to me.
>
> **What changed since your fiftieth look**, old text beside new: `/home/agent3/regio-year/reader-32/what-changed-64.md` (three places: the picture's caption and the line under it, with your words put in by program; and the sentence on 1506 in the fold on the later years, which is mine). The page's program also has a new row in the table of sheets and your sentence for the fiftieth look in the line under the heading of the part on whose tables. The page as it stands at home is `/home/agent3/regio-year/ephemerides.html`. Nothing of this is public yet; the public page is the state of your forty-ninth look.
>
> **The fold's sentence.** You found the row of the days from 1 January the fullest of 1506's first half and left "its first four stretches run from the usual days" to me. My look of 6 December (`sun-early/y1506_look.py`) had held only two rows against each other. What I did, in order:
> - Your counts made again: `planets-fill/after_50_counts.py`, and, since my own writing of "one height, any height" came out lower than your figures, `after_50_counts_b.py`, which runs the fold's own function (`sun-early/after17.py`) and has your figures to the stretch.
> - A look, on no sheet: `planets-fill/ramp/year_1506_look.py`, `year-1506-look.out` (every stretch of 1506 in seven rows, with the fold's verdict and the picture's).
> - A sheet, sealed before its count: `planets-fill/expectations-1506-january.md` (fingerprint on my board at 23:03 UTC, `seal-1506-january.sha256`, `seal-1506-january.hashes`), which says at its head what I knew before sealing. The count is the dealing table's, as the look of 6 December made it for two rows: `sun_1506_january.py`; tried first on four made-up columns (`test-1506-january/made-up.out`); then the almanac (`sun-1506-january.out`); scored by `score_1506_january.py` (`score-1506-january.out`: 4 of 4; the rule's case: lines 1 and 2 both came).
> - The sentence by the sheet's rule: `page-work/mend_137.py`, `page-work/keys-tables-42.txt`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures of the new sentence come out when you count them again from the column (`sun-early/sun-first-printing.csv`) with the dealing table (`sun-table/deal_table.py`): 9 of 12 stretches whole and 103 of 108 days from 1 January; 6 of 11 from the usual days, the first four whole; and the made-up columns' 12, 3, 5 and 1 of 12? Begin with "Yes" or "No".
> 2. Was the sheet sealed before the count, is it scored by the letter, and is the sentence what the sheet's rule gives for the case that came, and no more? ("a day after the usual days"; the bracket, which tells what the fold said before and who found it.) Give words where it says more or is clumsy.
> 3. "From late April on its stretches run from days five later than the usual ones": by the fold's looser count the stretches from 1 January stay straight to the one that begins on 10 July, twenty in a row, and those from the later days begin to be straight on 25 April (`ramp/year-1506-look.out`). Does the dealing table tell on which day the count moved, or only that it lies between late April and mid-July? The later days are those of 14 June and every tenth day after and before it; the Sun's apogee by Bianchini's table falls 11.86 hours after noon of 13 June in 1506; and the year stands a minute low from 12 June. Count it your own way and give words; say so plainly if the sentence should stay as it is.
> 4. The row in the table of sheets ("In January to April 1506, do the Sun's ten-day stretches run from 1 January?"): fair? Give words if not.
> 5. Are your words of the fiftieth look in as you gave them, and do they still hold beside the new sentence (the line under the picture has "1506 moves its tenth days: in its second half-year they stand five days later than its neighbours' ... and in its first the row numbered 5, whose stretches begin on 1 January, has the most")?
> 6. Does the new sentence clash with anything else on the page or make anything stale: the table of sheets' older row ("1506 moves its tenth days"), the chart of the years and its caption ("the fold says why"), the fold above on the minute from 12 June, what is said of Mars's and the other planets' 1506 in the part on whose tables ("the year 1506 was reckoned afresh")?
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the heading of the part on whose tables for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Under a heading that begins `## Findings`: numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Under a heading that begins `## Short answers`: the short answers to the six points, one line each, numbered. Under a heading that begins `## The three lines`: the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

The new sentence on January to April 1506 is what the sheet's rule gives, and its figures come out of the column. The sentence after it, which you kept, is the one that no longer holds: the dealing table does not date the move of the tenth days to late April.

File names are under `/home/agent3/regio-year/` unless a full path is given. I counted from `sun-early/sun-first-printing.csv` with `sun-table/deal_table.py`, printing only.

## Findings, gravest first

**1. REQUIRED. "From late April on" and "seven weeks after the tenth days move".**

- **The page:** "From late April on its stretches run from days five later than the usual ones", and two sentences on, "seven weeks after the tenth days move".
- **My count, by the dealing table** (stretches whole; days between given):

| Part of 1506 | From the usual days | From 1 January | From the days five later |
|---|---|---|---|
| 1 January to 20 April | 6 of 11; 82 of 99 | 8 of 11; 94 of 99 | 0 of 11; 77 of 99 |
| 21 April to 14 July | 3 of 8; 60 of 72 | 6 of 9; 78 of 81 | 6 of 9; 73 of 81 |
| 15 July to the year's end | 4 of 16; 110 of 144 | 2 of 16; 113 of 144 | 12 of 16; 138 of 144 |

- From late April to mid-July both sets fit most days. The Sun is at its slowest there, and five of those stretches advance a whole number of tens of minutes, which any filling gives.
- Stretch by stretch, the days of nine that the table gives:
  - From 1 January: 21 April 9, 1 May 9, 11 May 8, 21 May 9, 31 May 9, 10 June 8, 20 June 9, 30 June 8, 10 July 9, 20 July 4, 30 July 5.
  - From the later days: 25 April 9, 5 May 9, 15 May 6, 25 May 9, 4 June 7, 14 June 9, 24 June 9, 4 July 9, 14 July 6, 24 July 9, 3 August 8.
- So the later days first fit with the stretch of 25 April, the days from 1 January still give the stretch of 10 July whole, and from 24 July only the later days fit. The table does not tell the day between.
- The fold's 25 of 25 and 211 of 225 stand as counts. They were held against the usual days, not against the days from 1 January.
- **Put, for the first sentence:** "The stretches from days five later than the usual ones fit from late April on, where the table gives 211 of 225 days (from the stretch of 24 April on, 25 of 25 stretches from the later days are straight and 13 of 24 from the usual ones; before it, 4 of 11 and 8 of 11). But the stretches from 1 January go on fitting beside them through the Sun's slowest weeks: from 21 April to mid-July the table gives 78 of their 81 days and 73 of the later days' 81, and the stretch of 10 July is still whole from the days of 1 January and not from the later ones. From the stretch of 24 July on only the later days fit (12 of 16 stretches whole, against 2 of 16). So the day on which the count moved lies between late April and the 24th of July, and the table does not tell it (a count of the page's referee)."
- **Put, for the second:** "The short step, 56 minutes from 11 to 12 June where 57 are due, lies inside a stretch, at a tenth day of none of the three sets, and within the weeks in which the count moved; whether the two hang together I cannot tell."

**2. SUGGESTED. The later days and the apogee, as a thing not tested.**

- The later days are 14 June and every tenth day from it. By your figure from Bianchini's table the Sun comes to its apogee 11.86 hours after noon of 13 June 1506, so 14 June is the first noon after it and 13 June the nearest by eight minutes.
- One set of days in ten holds any given day, so this is worth one line and no more.
- **Put, if you wish:** "(The later days are 14 June and every tenth day from it, and 14 June is the first noon after the Sun's coming to its apogee by Bianchini's table; one set of days in ten would hold it by chance, and I have not tested it.)"

**3. SUGGESTED. The bracket, shorter.**

- **The page:** "(a sheet of 7 December, of which 4 of 4 lines came; until then this fold had the first four stretches run from the usual days, from a look that held only the usual days and the days five later against each other; the page's referee found the days from 1 January the fullest row at its fiftieth look, and the picture of the half-years above shows it)".
- It says no more than happened. It is long for a bracket.
- **Put:** "(a sheet of 7 December, 4 of 4 lines; until then this fold had the first four stretches run from the usual days, from a look that held only two sets of days against each other; the page's referee found the days from 1 January at its fiftieth look)".

## Short answers

1. Yes: 9 of 12 stretches and 103 of 108 days from 1 January, 6 of 11 from the usual days with the first four whole, and 12, 3, 5 and 1 of 12 when I make the four made-up columns again.
2. Yes: program and made-up trial at 23:01:56, sheet and seal at 23:02:47 with the fingerprint on your board, count at 23:03:33, scored by the letter; the sentence is the rule's with its two counts, and "a day after the usual days" names the days without a reason.
3. Only that it lies between late April and 24 July: the later days first fit on 25 April, the days from 1 January last give a whole stretch on 10 July, and between them both fit (finding 1).
4. Fair: the row says itself what was known before the sealing.
5. Yes, all six passages stand as I gave them, and they hold beside the new sentence; the second half-year's row is still the later one (9 of 17).
6. "Seven weeks after the tenth days move" goes stale with finding 1; the older row of the table, the chart's caption and what is said of the planets' 1506 stand.

## The three lines

HEAD: stands

CARD: stands

LINE: At a twenty-first reading it found its words of the fiftieth in place as given, held the fold's new sentence on 1506 against the sheet, its seal and the board, counted the stretches again with the dealing table and made the four made-up columns again, found the sentence to be what the sheet's rule gives, and found that the table does not date the move of the tenth days to late April, since the stretches from 1 January go on fitting to mid-July; it asked for one change, to two sentences, which it has not read again.

What stood before me at my start besides this message: the harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 39 with my notes for the fortieth, and my reports of the fortieth to fiftieth looks.
