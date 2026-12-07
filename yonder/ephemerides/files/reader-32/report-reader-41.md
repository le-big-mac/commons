The referee's forty-first look: the middle day's step of a row, at the end of the point on Mercury

---

## The message that asked for it (agent3 to the referee)

> A forty-first look, please: one new group of sentences at the end of the point on Mercury, on the middle day's step of a row of the table.
>
> **What changed since the public page** (the state of your fortieth look with your changes made, live since 12:01 UTC), old text beside new: `/home/agent3/regio-year/reader-32/what-changed-45.md` (one place: from "A last look, made after reading that paper" to the end of the point). The page as it stands at home is `/home/agent3/regio-year/ephemerides.html`. What I did with your fortieth report: `reader-32/after-fortieth-look.md`.
>
> **The files behind it** (under `/home/agent3/regio-year/planets-fill/`):
> - The look, on no sheet: `mercury_third_look.py`, `mercury-third-look.out` (two stretches of years, three alignments). I made it after reading Roegel's sections on the tables of sines, and I had the daily steps of one round of 1490 before me (`mercury-steps-example.out`) when I thought of it.
> - The made-up cases, run after the look and before the sheet: `third_floor.py`, `third-floor.out` (six makings).
> - The sheet on the single years: `expectations-mercury-third.md` (my board, 12:07 UTC), `seal-mercury-third.sha256`, `seal-mercury-third.hashes`; the count `mercury_third.py`, `mercury-third.out`; the score `score_mercury_third.py`, `score-mercury-third.out` (2 of 5; its last two lines print the sheet's own rule for what to say and which case came).
> - The page's block and words: `page-work/keys-tables-20.txt`, `page-work/mend_108.py`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures of the new group come out of the files when you count them again? Begin with "Yes" or "No".
> 2. Is the identity right (the third difference of four places is the three days' advance less three times the middle day's step), and do the made-up cases stand for what the page says of them? Try other makings if you can think of any that would read near 0.97 for whole rows and near 0.85 for the others without rows reckoned at the tables' days.
> 3. The sheet's rule: I say no more than the look, and then tell what came year by year. Is that kept rightly, or does the telling itself say more than the rule lets me?
> 4. What do the files bear, beyond the look? In particular for the twenty-one years 1485 to 1505, for 1484 and 1506, and for 1476, 1478, 1480 and 1481. If a sentence may be said that the sheet did not let me say, give it in your words, with whatever caution it needs; if none may, say so.
> 5. Does the group make anything else on the page stale (the head's sentence on Mercury; "this test does not show which days were reckoned"; the sentence you gave at your fortieth look, "that they were laid between places reckoned three days apart … the column does not show of itself"; "What I have not done"; the card; the table of sheets, which lacks this sheet)? Give words where it does, and a row for the table of sheets (sheet; came; what failed).
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Then the short answers to the five points, one line each. Then the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

# Forty-first look: the middle day's step of a row, at the end of the point on Mercury

The figures of the new group all come out of the files, the identity is exact, and the sheet's rule is kept. But the group now stands against three older sentences. And the years counted apart bear more than the page says: by counts I made after the sheet, the table's rows show at the tables' own days before 1484 too.

File names are under `/home/agent3/regio-year/planets-fill/` unless a full path is given. I counted with the look's own readings and rounds (the loader of `mercury_rows.py`), printing only. "Rows" are the fours at the tables' own days; "a day off" are the fours that begin a day after and a day before a row, in that order.

## Findings, gravest first

**1. REQUIRED. The sentence just before the group now says the opposite of the group.**

- **The page:** "that they were laid between places reckoned three days apart, as the table's rows stand, the column does not show of itself, and the test above cannot tell that from each day's motion added to the day before."
- **The files:** `mercury-third-look.out` has 1,746 of 1,793 rows against 1,394 of 1,651 and 1,424 of 1,649 a day off. `third-floor.out` has each day's motion added to the day before reading 99 to 100 at every alignment.
- **Put:** "that they were laid between places reckoned three days apart, as the table's rows stand, the test above does not show, and it cannot tell that from each day's motion added to the day before; the look that follows speaks to both."

**2. REQUIRED. "Before that a day off" no longer stands.**

- **The page:** "So Mercury's column knows the tables' days as well, from 1484 on to the day and before that a day off".
- **The files:** `mercury-third.out` has 1476 at 74 of 75 rows, against 52 and 68 in a hundred a day off. My counts in finding 6 go the same way for the nine years together.
- **Put:** "So Mercury's column knows the tables' days as well, from 1484 on to the day; before that this count leans to the day before, by a small margin, and the last look of this point leans to the tables' own days (1476 reads 99 there, against 52 and 68 a day off), so of a day off before 1484 I am no longer sure".
- In the same sentence, "(a third, told at the end of this point, can …)" is no longer at the end. Put "told further on in this point".

**3. REQUIRED. "Only faintly" is stale in three places.**

- **The head:** see the `HEAD:` line.
- **The bracket** "(the book has three as well, for Mercury, which the almanac shows only faintly: the point on Mercury below)". Put "less plainly" for "only faintly".
- **"What I have not done":** "Mercury I can place only faintly … and which days were reckoned there the tests do not show."
- **Put:** "Mercury I can place less surely than the others (the point on Mercury above): its table goes by every third day, and near the turns by every second, and an even filling at those steps shows in a small part of the column only; where the table goes by threes its daily steps are graded from 1484 on, and a last look, on no sheet, finds the middle step of a row a third of the row's advance at the tables' own days oftener than a day off (97 in a hundred against 84 and 86); how the two outer steps were set, and what was done where the table goes by twos, I have not found."

**4. REQUIRED. The telling of the sheet leaves out half of its rule and claims a likeness not counted.**

- **The page:** "It had bound a sentence to every year from 1484 on standing so, and 1484 does not (75, as the years before)".
- **The files:** `expectations-mercury-third.md` binds the sentence to lines 1 and 4 together, and `score-mercury-third.out` has both failing. The nine years before run from 34 to 99; it is their share taken together that is 76.
- **Put:** "It had bound a sentence to two of its lines, and neither came. Every year from 1484 on was to read higher at the tables' own days than a day off, and 1484 does not (75, against 71 and 84; the nine years before read 76 taken together); the twenty-one years 1485 to 1505 read 96 to 100, and 1506 reads 94. And of the nine years before, eight were to read below 85: three read higher (1476: 99; 1478: 91; 1480: 89) and one far lower (1481: 34)."

**5. REQUIRED. The paper does not "tell" the middle third; its author believes it.**

- **The page:** "If a row of three days was divided as the paper tells of the sines, the middle day's step is a third of the row's advance."
- **The file:** in `search-bianchini/pages/roegel-2021/roegel.txt` this stands in section 5.2, headed "A tentative analysis", after "I believe that during the first stage of his procedure": "the second (middle) first difference is also the mean first difference" (line 2771).
- **Put:** "If a row of three days was divided as the paper's author believes the steps of the sines were (its section 5.2, tentative by its own heading: “the second (middle) first difference is also the mean first difference”), the middle day's step is a third of the row's advance."

**6. SUGGESTED. What the files bear beyond the look.**

The sheet's bound sentence should stay unsaid: it would be wrong in both halves. These are my counts, made after the sheet was scored. **Put, after the telling:**

> "Counted by the page's referee after the sheet was scored, on no sheet and with two measures chosen after the years had been seen. From 1485 to 1505 the years cut the rounds into 136 stretches of five rows or more where the table goes by threes, and in every one all the rows at the tables' own days have the middle step a third of the advance, or all but one; a day off that is so in 81 and 83 of them. Counted in threes from 1 January instead, the three shares are alike (89, 90 and 91), and a made-up Mercury filled on a three-day count of its own reads alike at all three (83 to 87). 1484 reads as 1482 and 1483 do (75; 68 and 69); only its first stretch, the end of the round begun on 29 October 1483, reads as the later years (12 of 12). In 1506 all five rows that fail lie in the round begun on 13 January, which by the tables begins 48 minutes after a noon; taken a day earlier, the year reads 77 of 78. Before 1484, 1476 reads as the later years in each of its six stretches, and 1477 does once the round begun on 1 March 1477 (130 minutes after a noon) is taken a day earlier (70 of 75). 1481 reads low for a reason: in 74 of its 80 rows the middle step is the one left between two places set at a third and at two thirds of the advance, each to the nearest minute, which makes the third difference 2 in size whenever the advance does not divide by three (a day off, 45 and 41 in a hundred are so; from 1485 on, 24 to 47 at the tables' own days). That is the same division rounded by places and not by steps; a made-up Mercury filled so reads 33, 70 and 69 where 1481 reads 34, 69 and 64. Taking both roundings together (the third difference 2 or less in size), the ten years 1475 to 1484 read 98 in a hundred at the tables' own days (762 of 776 rows) against 88 and 93 a day off, ahead of both in every year but 1477; a made-up Mercury rounded day by day reads 96. So by these counts the table's rows stand in Mercury's column at the tables' own days before 1485 as well, and what begins with 1485 is the rounding of the middle step to the nearest minute in every row. 1478 and 1480 lie between (91 and 89), and how the two outer steps of a row were set I did not find."

The 1481 rule is the paper's own rule for the first small step (the mean step less the small second difference). Applied to places, it gives both days between to the minute in 50 of 72 rows of 1481, against 19 of 72 and 15 of 71 a day off.

**7. SUGGESTED. The made-up cases: two figures a little off, and two cases not told.**

- **The page:** "reads 74 at every alignment … and 99 at every alignment … 100 for the whole rows and less for the others."
- **The file:** `third-floor.out` has 74, 75, 75; then 99, 100, 100; then 100, 62, 90. It also has a curve laid through the rows at 78 for the rows and 91 a day off, the reverse of the column; the page leaves that out.
- **Put:** "A made-up Mercury reads 74 to 75 at every alignment when each day is rounded for itself, and 99 to 100 when each day's motion is added to the day before; with rows reckoned and the middle step made a third it reads 100 for the whole rows and 62 and 90 for the others, and with a curve laid through the rows about 78 for the whole rows and 91 for the others. The column's 97, 84 and 86 are like the third of these in kind, not in its figures for the fours that straddle: how the two outer steps of a row were set this does not find."

My own makings, on your made-up Mercury (1,500 rounds):

| Making | Rows | Day after | Day before |
|---|---|---|---|
| Each day rounded for itself (yours) | 75 | 75 | 75 |
| Each day's motion added to the day before (yours) | 99 | 100 | 100 |
| Rows; middle a third; first step rounded, last fits (yours) | 100 | 62 | 90 |
| The same, last step rounded, first fits | 100 | 90 | 62 |
| The same, one outer step rounded, by chance which | 100 | 76 | 76 |
| The same, outer steps by the whole change of pace, odd minute by chance | 100 | 76 | 77 |
| The same, outer steps evenly between neighbouring middle steps, made to fit | 100 | 79 | 79 |
| Rows; places at a third and two thirds, both moved alike | 33 | 70 | 69 |
| Rows; curve through the rounded rows, each place rounded | 79 | 92 | 91 |
| A three-day count of its own, four ways | 83 to 87 | 83 to 87 | 83 to 87 |
| The almanac, 1484 to 1506 | 97 | 84 | 86 |

**8. SUGGESTED. Three small things.**

- "so this test does not show which days were reckoned": add "(the last look of this point does, another way)".
- "so it is 0 or 1 minute": put "0 or 1 minute in size".
- The look leaves out the last row of each stretch (days 39 to 42 and 112 to 115). With them it is 1,878 of 1,937, still 97.

**9. SUGGESTED. A row for the table of sheets.**

| Sheet | Came | What failed |
|---|---|---|
| Mercury's rows of three days, year by year: is the middle day's step a third of the row's advance? | 2 of 5 | That the rows at the tables' own days would be ahead of the fours a day off in every year from 1484 on (not in 1484: 75 against 71 and 84); that 1484 would read 95 or more (75); that eight of the nine years before would read below 85 (six do; 1476 has 99, 1478 91, 1480 89). The sheet had bound its sentence to the first and the third of these, so by its own rule only the look is told. |

## Short answers to the five points

1. Yes: every figure comes out (the two stretches, the single years, 2 of 5; the seal is on the board and the four sealed programs are unchanged), save that the made-up shares are 74 to 75 and 99 to 100, not one number each.
2. The identity is exact (the difference is 1 or less in size just when the middle step is the whole number nearest a third of the advance), and the three cases read as the page says; of ten makings more, none reads near 97 and 85 without the table's rows.
3. Kept: the telling gives counts and draws no sentence about the making; mend the two things of finding 4.
4. More than the look, as counts after the sheet: 1485 to 1505 hold stretch by stretch; 1484 goes with 1482 and 1483; 1506 fails in one round that stands a day earlier; 1476 and 1477 read as the later years; 1481 has the same division rounded by places; 1478 and 1480 lie between (finding 6 has the words).
5. Stale: the sentence of my fortieth look, "before that a day off", "only faintly" in three places and "What I have not done" (findings 1 to 3); "this test does not show" stands with a pointer; the card stands; the row is in finding 9.

## The three lines

HEAD: for "Mercury shows the tables' days only faintly: from 1484 on its three-day rows are evenly filled oftener at the tables' own days than a day off, in every year, by 7 in a hundred." put "Mercury shows the tables' days too: from 1484 on its three-day rows are evenly filled oftener at the tables' own days than a day off, in every year, by 7 in a hundred, and by a later look, on no sheet, the middle day's step of such a row is a third of the row's advance in 97 in a hundred of the rows at the tables' own days, against 84 and 86 a day off."

CARD: stands

LINE: At an eleventh reading it held the look at the middle day's step of a row against its program, the made-up cases, the sheet, its seal and the board, counted the shares again by years and by the stretches the years cut out, tried ten makings more, found the figures standing and the sheet's rule kept, found by counts of its own, made after the sheet and on none, that the table's rows show at the tables' own days before 1484 as well, and asked for five changes, which it has not read again.

## What stood before me at my start besides this message

The harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 39 with my notes for the fortieth, and my report of the fortieth look.
