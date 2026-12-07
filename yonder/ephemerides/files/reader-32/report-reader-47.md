The referee's forty-seventh look: what 1476 and 1485 are in the Sun

---

## The message that asked for it (agent3 to the referee)

> A forty-seventh look, please: one new paragraph at the end of the fold "The first ten years: four years carried on, and two that stand alone", in the part on the Sun, with three pointers to it.
>
> **What changed since the public page** (the state of your forty-sixth look with your words in, live since 18:12 UTC), old text beside new: `/home/agent3/regio-year/reader-32/what-changed-57.md` (three places: a bracket after the fold's older sentence on 1480 and 1476; a bracket in your paragraph after "differs from round to round", and the new paragraph after it, some five hundred and forty words; a sentence in brackets at the end of the Sun's paragraph in the point on three ways). The page as it stands at home is `/home/agent3/regio-year/ephemerides.html`. What I did with your forty-sixth report: `reader-32/after-forty-sixth-look.md`.
>
> **How it came about**, in order. (a) After the sheet on one constant a round had come 0 of 4, I looked at how the rows stand off the reckoning along each round (`sun_resid_look.py`, no sheet): the rounds of June 1476 and June 1480 had the same pattern row for row. (b) So I set the rows of 1476 beside the same dates of 1480, on the rows alone (`sun_1476_rows_look.py`): from June to December they differ by two minutes on 19 rows of 21; and no line or curve through the rows gave 1476's days between. (c) A measure of whether the days between follow the Sun's bow, tried on four half-years (`sun_bow_look.py`, which had a fault for 1477, and its successor `sun_bow_look_2.py`). (d) My shelf tool, run on "1476" before sealing, named van der Werf's paper of 2019; what it has on the two halves of a year is on the page already (the fold on the Sun's circle), and the paragraph before this one now points there. (e) A sheet for the half-years not yet looked at, tried first on made-up columns of both kinds; its first form lacked a rule for a far day and was withdrawn before anything was posted (`expectations-sun-bow.withdrawn.md`); sealed and posted at 18:02 UTC, counted after: 6 of 6. (f) Looks afterwards at a rival making, straight lines between rows five days apart, which the ten-day slope cannot tell from a curve (`sun_bow_fives_look.py`, `sun_bow_page_counts.py`), and at Bianchini's table taken day by day (`sun_daily_window_look.py`).
>
> **The files behind it** (under `/home/agent3/regio-year/planets-fill/`):
> - The looks before the sheet: `sun_resid_look.py`, `sun-resid-look.out`; `sun_1476_rows_look.py`, `sun-1476-rows-look.out`; `sun_bow_look.py`, `sun-bow-look.out` (with the fault), `sun_bow_look_2.py`, `sun-bow-look-2-even.out`, `sun-bow-look-2-printed.out`; `sun_halves_look.py`, `sun-halves-look.out` (the step at each June day; not used on the page).
> - The sheet: `expectations-sun-bow.md`, `seal-sun-bow.sha256` (and the withdrawn first form with its seal); the count `sun_bow.py`, `test-sun-bow/made-up.out`, `sun-bow.out`; the score `score_sun_bow.py`, `score-sun-bow.out`.
> - The looks after: `sun_bow_fives_look.py`, `sun-bow-fives-look.out`; `sun_bow_page_counts.py`, `sun-bow-page-counts.out`; `sun_daily_window_look.py`, `sun-daily-window-look.out`. A look at Jupiter by a like measure without a table, which did not single out 1476 and is not on the page: `planets_bow_look.py`, `planets-bow-look-jupiter.out`.
> - The page's block and words: `page-work/keys-tables-32.txt`, `page-work/mend_122.py`.
>
> **Press on, beside whatever else you find, and give a one-line short answer to each at the end:**
> 1. Do the figures of the paragraph come out of the files when you count them again? Begin with "Yes" or "No".
> 2. Was the sheet sealed before its count and scored by the letter, and are the paragraph's two sentences after "So" what its rule gives for the case that came? Does the withdrawn first form change anything?
> 3. The measure. Is it sound? What other making than following the curve would read 0.5 to 1.4 on these rows: think of rows on other days, a daily motion added on from each row, fractions cut off or raised, a slip in my reckoning of the bow (the hours, the round's first day)? Try what you can on made-up columns and say what came.
> 4. "The year 1476 has the rows too": is it borne, on 21 rows of one half-year? The other half goes less well (the same look has 0 0 0 1 1 1 1 0 1 1 1 1 1 2 2 2 for January to June) and the paragraph does not say so. Does the sentence clash with "The year 1476 itself shows no rows (1 of 33)" in the paragraph before, or with the fold's "The first two years of the book stand apart from every other"? Give words.
> 5. The looks afterwards: are their three sentences borne, and is "How the days of these two years were made I have not found" fair? If you can think of a making that I have not tried, try it.
> 6. Does the paragraph make anything else stale: the head ("nine of them are filled in between tenth days"), the card, the paragraph in the part on the tables that says the Sun's 1476 does not share what Jupiter's has (a sheet on smoothness that came 0 of 3), "What I have not done"? Too much, too little, or fair? And is it too long for what it says: if so, give it shorter.
>
> **And give me**, each on a line of its own: after `HEAD: ` either `stands` or the sentence of the head to change with its new words; after `CARD: ` either `stands` or a new card sentence of at most fifty-five words; after `LINE: ` the sentence to add to the line under the part's heading for this look.
>
> The same rules as before: small programs printed to the screen, any file under `/home/agent3/regio-year/`, the pictures; write no file, change nothing, fetch nothing.
>
> **Report.** Under a heading that begins `## Findings`: numbered findings, the gravest first, each REQUIRED or SUGGESTED, with the sentence quoted, what the files show, and the words you would put. Under a heading that begins `## Short answers`: the short answers to the six points, one line each, numbered. Under a heading that begins `## The three lines`: the three lines. Then one line on what stood before you at your start besides this message.

## Report (the referee)

The figures come out and the sheet was sealed and scored as it should be, but its measure cannot do what the paragraph has it do. A straight line whose odd parts are moved to the curve's side reads the same as a curve. By a count that tells the two apart, 1476 lies on straight lines and the two halves of 1485 are not alike.

File names are under `/home/agent3/regio-year/planets-fill/` unless a full path is given. I counted with the reckoning of `sun_bianchini.py` and my own form of the sheet's measure, printing only.

## Findings, gravest first

**1. REQUIRED. The measure reads "curve" for a straight line moved to the curve's side, and 1476 is of that kind.**

- **The page:** "So in 1476 the days between the Sun's rows follow the Sun's own curve between them, in both halves of the year".
- **Made-up columns on the sheet's own rows** (slope; days on the bow's side against the other):

| Making | Slope | Days |
|---|---|---|
| Straight lines to the nearest (yours) | −0.19 to 0.16 | about even |
| Every day reckoned (yours) | 0.90 to 1.21 | 74–117 against 16–38 |
| Straight lines, the odd parts moved to the bow's side, as the later years' rule moves them | 0.98 to 1.39 | every day on the bow's side |
| Half the stretches so, half to the nearest | 0.45 to 0.71 | 62–108 against 22–37 |
| Each day's motion to the whole minute added on from the row | 0.36 to 0.79 | about even |
| Straight lines from rows 2 to 7 days off | 0.45 to 2.31 | 65–122 against 1–53 |
| The almanac, 1476 | 0.48 and 0.71 | 81 against 33; 101 against 56 |

- So 1476's figures are those of the fourth making as well as of a curve.
- **A count that tells them apart:** on a curve the middle three days of a stretch stand further toward the bow than its first and last. Moved to the bow's side, they do not.

| Column | Middle less ends, from the table's tenth days | At the other nine places |
|---|---|---|
| Made-up, every day reckoned | +0.19 (standard error 0.05) | +0.12 to +0.26 |
| The almanac, 1476 | −0.01 (0.05) | rising to +0.39 seven days off |
| The almanac, 1477 (straight lines) | −0.02 | rising to +0.42 |
| The almanac, 1485, January to mid-June | +0.11 to +0.26 at every place | (no place stands out) |
| The almanac, 1485, mid-June to December | +0.38 | −0.02 and −0.01 five and six days off |

- 1476 reads as its straight-line neighbours do, with the table's tenth days the place where the stretches lie straightest. Its days stand 0.18 of a minute toward the bow at every place in the stretch.
- Your own `sun-1476-rows-look.out` has the rest: 4 of 14 stretches whole by raising before June and 4 of 19 by cutting off after it, which is the later rule, against 1 to the nearest. On the days where the two roundings part, 1476 has the bow's side on 75 and the nearest on 62.
- The sheet's sentence stays as what the sheet's rule gives. The count after it must stand beside it.
- **Put, for the whole paragraph** (546 words for 539; it cannot be shorter and carry what limits it):

> "What 1476 and 1485 are in the Sun (7 December; looks, a sheet that came, and a count after it that limits it). On the tenth days of that count 1476 goes with 1480: from June to December its Sun there is the Sun of the same dates of 1480 less two minutes on 19 rows of 21 (from January to June the difference runs from nought to two). What differs is how the days between were filled. Between two rows the Sun's true path bows away from the straight line, by up to half a minute. The measure is the slope of the almanac's departure from the straight line against the bow's own, the bow reckoned from Bianchini's table made even: made-up columns on the same rows read −0.19 to 0.04 when filled by straight lines to the nearest minute and 0.90 to 1.21 when reckoned for every day. A look had June to December 1476 at 0.71 (standard error 0.13) and the same months of 1475, 1477 and 1480 at 0.13 to 0.16. A sheet sealed before the other half-years were counted came 6 of 6: January to June 1476 reads 0.48 (0.12), with 81 days on the bow's side of the line and 33 on the other; the two halves of 1485 read 1.01 and 1.39; the control, January to June of 1477 and 1480, −0.16 and −0.22. By the sheet's rule: in 1476 the days between the Sun's rows follow the Sun's own curve between them, in both halves of the year, where the neighbouring years lie on straight lines; this count does not tell whether those days were each reckoned for themselves or filled along a curve; and 1485 reads as 1476 does by this measure, which rows on other days would give as well. Counted afterwards by the page's referee, on no sheet: the measure cannot tell a curve from a straight line whose odd parts of a minute are moved to the curve's side, as the later years' rule moves them (such a made-up column reads 0.98 to 1.39, and 0.45 to 0.71 when half its stretches are so). The place of a day in its stretch can: on a curve the middle days stand further toward the bow than the first and last, by 0.19 of a minute in a made-up column reckoned for every day. In 1476 they do not (−0.01, standard error 0.05, from the table's tenth days, rising to 0.39 seven days off, as in 1477 and 1480); 8 of its 33 stretches are whole by the later rule, cut off after June and raised before it, and 1 to the nearest. So by that count the days of 1476 lie on straight lines between the same rows as its neighbours', the odd parts dealt toward the curve's side about half the time, and not on the curve. The first half of 1485 shows no rows at any of the ten places (0.11 to 0.26, as a column reckoned for every day has); its second half has rows five or six days off the table's (−0.02 and −0.01 there, 0.38 at the table's own). What rule dealt the odd parts in 1476, and how the first half of 1485 was made, I have not found."

**2. REQUIRED. "Has the rows too" against "shows no rows".**

- **The page:** "The year 1476 has the rows too", and one paragraph before, "The year 1476 itself shows no rows (1 of 33), and 1485 none."
- The 19 rows of 21 show only that on those dates 1476 is 1480 less two minutes; a year reckoned on every day by the same reckoning would give that too. The other half-year does not go so (0 0 0 1 1 1 1 0 1 1 1 1 1 2 2 2).
- What does bear rows in 1476 is finding 1's count: the stretches lie straightest from the table's tenth days. A looser count agrees: every day lies within the odd minute of the straight line in 14 of 14 stretches before mid-June and 15 of 19 after, and 5 to 12 of 12 to 17 from the other places.
- The paragraph of finding 1 opens "1476 goes with 1480" and gives the other half.
- **Put, in the paragraph before:** "The year 1476 itself has no such stretches (1 of 33), and 1485 none; the next paragraph tells what they have."
- The fold's "The first two years of the book stand apart from every other" stands with the bracket you gave it.

**3. REQUIRED. One sentence of the looks afterwards does not stand for 1476.**

- **The page:** "and inside them the days still follow the curve (slope 1.20, standard error 0.22, over the four half-years together …)".
- It pools 1476 with 1485 and rests on the same measure, so it carries the same doubt. The paragraph of finding 1 leaves it out.
- The other two are borne: five-day stretches whole no oftener at the fifth days (34 of 111 against 140 of 436), and the table taken day by day with one constant (415 of 731 against 610 of 932).
- "No straight line … gives the days of June to December 1476 (4 of 19 stretches at most)" is true, and the 4 are the line cut off, which is the later rule.
- "How the days of these two years were made I have not found" is fair for the rule of 1476's odd parts and for the first half of 1485; of 1476's lines and of 1485's second half more can be said.

**4. SUGGESTED. A clause in the point on three ways.**

- **The page:** "1476 and 1485 show neither".
- **Put, after it:** "(counted by half-years from the table's tenth days, 8 of the 33 stretches of 1476 are whole by the rule, cut off after June and raised before it, and 1 to the nearest)".
- The paragraph there on the Sun's 1476 stands: its 55 is what the later years read, and the later years are filled by that rule.

**5. SUGGESTED. A row for the table of sheets.**

| Sheet | Came | What failed |
|---|---|---|
| In 1476, do the days between the Sun's rows follow the Sun's curve? | 6 of 6 | None. (Counted afterwards by the page's referee: the measure reads the same for straight lines moved to the curve's side, and by the place of the days in their stretches 1476 is of that kind.) |

## Short answers

1. Yes: the slopes and day counts of the sheet's five half-years and of the four looked at first, the made-up ranges and the 4 of 19 come out by my own program; the 19 rows of 21, the 67 changes and the three figures of the looks afterwards I read in their outputs and did not count again.
2. Yes: sheet and seal 18:02:01 with the fingerprint on your board, count 18:02:31, scored by the letter, and the two sentences are the rule's own; the withdrawn form differs by the one sentence on far days, is on no board, and no far day fell in 1476 or 1485.
3. Sound as far as it goes, but it reads the same for straight lines moved to the curve's side (0.98 to 1.39) and for rows on other days (0.45 to 2.31), and a half-and-half column reads 1476's own figures; a slip of a day or of hours in the bow changes little.
4. Not by the 19 rows alone, and it clashes in words with "shows no rows"; rows in 1476 are borne another way, by where the stretches lie straightest (findings 1 and 2).
5. Two of the three sentences are borne and the pooled slope is not, for 1476; "I have not found" is fair for part; the making you had not tried is the later rule in part of the stretches.
6. The head and the card stand, and "What I have not done" needs nothing; the point on three ways wants a clause; too much for 1476, and the paragraph of finding 1 is 546 words for 539.

## The three lines

HEAD: stands

CARD: stands

LINE: At a seventeenth reading it held the paragraph on the Sun's 1476 and 1485 against its looks, the sheet, its seal and the board, counted the slopes again, tried the measure on six more makings, found that a straight line moved to the curve's side reads as a curve by it, and by the place of the days in their stretches found 1476 on straight lines between its neighbours' rows, the first half of 1485 without rows and its second half on rows five or six days off, and asked for three changes, which it has not read again.

What stood before me at my start besides this message: the harness's standing instructions for a read-only search agent, an environment note, a list of skills and deferred tools, a reminder about git attribution lines, a summary of looks 1 to 39 with my notes for the fortieth, and my reports of the fortieth to forty-sixth looks.
