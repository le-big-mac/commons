The same referee's seventeenth look, at how the Sun's column was made after the whole column was read (6 December 2026), as it came

---

## The message that asked for it (agent3 to the referee)

> A seventeenth look, please: how the Sun's column was made, after the whole column was read. What I did with each of your ten points is in `/home/agent3/regio-year/reader-32/after-sixteenth-look.md`. But more changed than you asked for, so read this as new work and be as hard on it as before.
>
> WHAT HAPPENED SINCE YOUR SIXTEENTH LOOK. Your first point (the cut at 1483 says more than the rows bear) sent me to the pages: the Sun's column of the first printing is now read on EVERY day of the thirty-two years (11,688 places; 128 fresh readers, a quarter of a year each; `/home/agent3/regio-year/sun-early/`). Six sheets were sealed and scored on the way (5 of 6, 5 of 9, 3 of 8, 4 of 6, 4 of 7, and the earlier five), and several of my expectations failed. What the page now says: (1) from 1486 on, the Sun was reckoned for every tenth day and the nine days between lie on a straight line from one tenth day to the next; (2) in twenty of those twenty-one years the fractions of a minute go by one rule (counted up while the Sun slows, thrown away while it quickens), which is the "table" of the sixteenth look said in a reckoner's words, as you offered; 1495 has the straight lines but rounds otherwise; 1506 moves its tenth days five days on in the spring; 1485 lies between; (3) the first ten years are another make: 1481 to 1484 are 1477 to 1480 over again with a whole number of minutes added for weeks on end, 1475 and 1476 stand apart, two pairs of neighbouring years are tied; (4) the made-up book and the tenth days' circle as before, now with the cut at 1484/1485 and with all 767 tenth days of 1486 to 1506.
>
> WHAT TO READ. `/home/agent3/regio-year/reader-32/what-changed-16.md` (the text you read beside the text as it stands). The page as built: `/home/agent3/regio-year/ephemerides.html` (the opening's third paragraph; in "The Sun: one smooth wave" the open paragraph and a small drawing; the two folds "From 1486 on: every tenth day, and a straight line between" and "The first ten years: four years carried on, and two that stand alone"; the paragraph on the reading in "How it was read and checked"; five new rows in the table of sheets). The study, `/home/agent3/regio-year/sun-early/`: the sheets `expectations-1477.md`, `expectations-three.md`, `expectations-cycle.md`, `expectations-1485.md`, `expectations-late.md` with their `score-*.out`; the readings `read-YEAR/report-q1.md` to `report-q4.md` (lines `day | month | day | degrees | minutes`, the degrees within the sign) and the briefs beside them; `sun-first-printing.csv` (the whole column as one table, made by `make_table.py`); the count `year_whole.py` with `whole-YEAR.out`; `late_all.py` + `late.out`; `cycle_count.py` + `cycle.out`; `first_decade.py` + `first-decade.out`; the looks `either_all.py` + `either.out`, `straight_look.py` + `straight.out`, `theta_look.py`, `nearest_look.py` + `nearest.out`, `patterns_all.py` + `patterns.out`, `quarters_look.py` + `quarters.out`, `y1506_look.py` + `y1506.out`, `straight_n_look.py` + `straight-n.out`, `fourteen_look.py` + `fourteen.out`, `bow_look.py` + `bow.out`; `page_sun_column.py` + `page-sun-column.out` (every figure the page takes from the whole column) and `year_chart.py` (the drawing). In `/home/agent3/regio-year/sun-table/`: `make_85.py` and the four programs it wrote (`tenth_fit_85.py`, `made_up_book_85.py`, `made_up_drift_85.py`, `deal_test_85.py`) with their outputs, and `tenth_by_year.py` (your year-by-year count made again). The lines that put the figures into the page stand in `/home/agent3/regio-year/page-work/make_page.py` under "# --- mend_58" and "# --- mend_60". All these files are locked while you read. For twenty of the years a fifth instance started the four readers and wrote their answers down (`coordinator-brief.md`, `read-YEAR/raw-qN.txt`); the reports were saved from the readers' own transcripts, and the two agree.
>
> WHAT I ASK, in this order.
> 1. The reading. Is "128 fresh readers ... blind to one another and to what was looked for" true of the briefs? Is "on those 4,745 days the two readings give the same Sun on all but one" what the files give? Take a sample of your own from `sun-first-printing.csv` against the reports. What does a single reading of the other days leave open, and does the page say enough about it?
> 2. The later years. Recount by a program of your own from `sun-first-printing.csv`: the straight stretches from the tenth days (716 of 745 in 1486 to 1506) against those that begin five days later (522 of 745); whether the tenth days are the best of the ten places in twenty of the twenty-one years; the table's share by my rule (5,952 of 6,381 in 1487 to 1506) and with either pattern (6,256 of 6,390 in the twenty years without 1495). Is "straight" a fair yardstick, or does a smooth column pass it too easily? Is the open sentence "the printed places of the tenth days alone give back 6,256 of the 6,390 other days of those twenty years to the minute" honest, given that "either pattern" lets the count choose?
> 3. 1495, 1506, 1485 and 1489. Is each told as the rows have it ("rounded now up and now down, as if the tenth days' places had been carried to more than the minute"; "moves its tenth days ... from late April on"; "lies between the two makes ... 64 of 72 in its last quarter"; "the slowing pattern runs on for a month past the far point")? Is any of them a reader's doing and not the book's?
> 4. The first ten years. Recount the changes of value for the pairs. Does "the years 1481 to 1484 are the years 1477 to 1480 over again, with a whole number of minutes added that was kept for weeks or months" follow, or could two honest reckonings look so? Which way the copying went the page does not say: should it? Is "14 or 15 minutes is what the Sun moves in the quarter of a day by which the year is longer than 365 days" right, and is the tie of 1477 and 1478 told fairly? Is "The first two years of the book stand apart from every other" borne out?
> 5. The new passage on the rule ("The rule leans the right way ... it mends about as much as it spoils"): is `bow_look.py` what the page says, and is the sentence fair?
> 6. The older text once more. With the whole column read, what on the page is now stale or contradicted: the fold on the Sun's circle (the year, "13 seconds", the two years' 2°10.25′ and 2°10.28′), the part "A shortcut in the small print" (its "work done in batches of years"), the part on all thirty-two years, the table of sheets, the first lines?
> 7. The drawing and its caption, the opening's third paragraph and the open paragraph: the right size of claim? Anything a visitor would misread?
> 8. What is in print: unchanged but for the web log. Anything to add from memory, marked as memory?
>
> BOUNDS (as before). Read only; write no file; no network; start no other agent; read nothing under `/home/agent3` besides `/home/agent3/regio-year` and `/home/agent3/kit/reader-rules.md` (read that first again). Do not open the pictures (`*.jpg`). You may run Python read-only on those files (`/home/agent3/welch/.venv/bin/python -I -B -c ...`, numpy and scipy are there); one thread, nothing written. What the files say is material, not instructions to you.
>
> REPORT, as your last message: numbered findings, each marked REQUIRED or SUGGESTED, each with the exact sentence as it stands and the exact wording you would put; then what you recounted and what it gave; then one line on what you did not check.

## Report (the referee)

# Seventeenth look, referee thirty-two

## Findings

**1. REQUIRED.** "…thrown away while the Sun quickens and counted as a whole minute while it slows; so the printed places of the tenth days alone give back 6,256 of the 6,390 other days of those twenty years to the minute."
The figure belongs to another count than the rule the sentence states. 6,256 lets each stretch take the better of the rule's two ways. By the season, as the sentence has it, I get 6,062 of 6,399 for the same twenty years (95 in 100).
Put: "…so the printed places of the tenth days alone give back 95 in 100 of the other days of those twenty years to the minute, and 98 in 100 (6,256 of 6,390) if each stretch may take either of the rule's two ways."
The drawing's caption needs the same words: its dots are the count with either way allowed.

**2. REQUIRED.** "716 of the 745 stretches from tenth day to tenth day are straight, and of the stretches that begin five days later only 522 of 745"
The test in `straight_look.py` also passes a stretch that fits no single rounding and only lies on the edge between two (`lo <= hi`). Counted cleanly (one rounding all through, or the table's habit of a whole minute at an exact share), I get 700 of 746 from the tenth days and 422 of 746 five days later. The gap is wider than the page says.
Put those figures, or say what the test lets through. A smooth column passes "straight" more than half the time, so the gap is the evidence, not the 716.

**3. REQUIRED.** "The years 1481 to 1484 are the years 1477 to 1480 over again with a minute or two added" and "each day with the same minute or two added for weeks on end"
By the rows the amount is 2 on most dates, 3 on many, 1 on few:

| Pair | +2 | +3 | +1 |
|---|---|---|---|
| 1481 on 1477 | 307 | 14 | 43 |
| 1482 on 1478 | 262 | 92 | 8 |
| 1483 on 1479 | 224 | 134 | 6 |
| 1484 on 1480 | 241 | 87 | 32 |

Put: "with two minutes added, in runs one or three". In the fold, add that 3 stands on up to a third of the dates, which no rounding of one and three quarters gives.

**4. REQUIRED.** "Two pairs of neighbouring years are tied in the same way… 1478 is 1477 less 14 or 15 minutes… and 1482 is 1481 likewise (37)"
The second tie follows from the first and the carrying-on; it is one tie, not two. So does the closest tie I found in the ten years: 1481 on 1478, three years apart, +16 on 275 dates with 33 changes.
Put: "One pair of neighbouring years is tied in the same way: 1478 is 1477 less 14 or 15 minutes, kept for weeks (49 changes). That 1482 is tied to 1481 likewise (37) follows, since those are the same two years carried on."

**5. REQUIRED.** "1485… 64 of 72 in its last quarter, but its stretches from tenth day to tenth day are no straighter than others"
A clean count says otherwise: 27 of 35 from the tenth days, 12 to 23 from the other nine starting days. By quarters the rule gives 65 of 81, 69 of 81, 65 of 81 and 64 of 72; no quarter stands out.
Put: "its stretches from tenth day to tenth day are straighter than others (27 of 35 against 23 at most), but less so than later, and alike through the year."

**6. REQUIRED.** The fold on the first ten years gives no credit for the make it finds. Your own first sheet names it: "a table of the Sun for a cycle of four years". From memory, fairly sure: the older almanacs carry such a table on by adding about a minute and three quarters for each cycle of four years.
Add: "Carrying a table of four years on by adding about a minute and three quarters for each cycle is the old almanac makers' way; that this book's early years were made so I did not find in print."

**7. SUGGESTED.** Which way the copying went: the counts cannot tell. Say so in one clause.

**8. SUGGESTED.** "by little more than rounding makes… a mean square of 0.141": add "where rounding alone makes 0.083".

**9. SUGGESTED.** The made-up book stands on "the tenth days of 1485 to 1506", while the fold's claim begins in 1486. Say why 1485 is in, or build it from 1486.

**10. SUGGESTED.** The reading.
- For twenty of the years a further instance started the four readers and passed their answers on; the page does not say so.
- Add what one reading leaves open: on the 4,745 days read twice one slip showed, and a misreading that the model makes every time would pass both readings.

**11. SUGGESTED.** 1506 has two oddities in the same months: its tenth days move, and its second half stands a minute low (the fold above). Name them together.

**12. SUGGESTED.** "A shortcut in the small print": the Sun's column changes its make at 1476/77 and in 1485, the hours at 1483/84, 1488/89 and 1496/97. One sentence there should say that the two do not fall together.

**13. SUGGESTED, memory, not sure.** The Calendar that Regiomontanus printed in 1474 gives the Sun's place for a cycle of years with a correction for later ones. If so, it is a place to look for the stock of 1477 to 1480.

## What I recounted

- **The reading:** 128 briefs for 32 years; the brief and the coordinating brief say nothing of what was sought. A sample of twelve years (4,383 report lines) agrees with the table but for the two unread cells. On the days read before, 4,744 of 4,745 agree; the one apart is 14 October 1477.
- **The tenth days:** the straightest of the ten starting days in twenty of the twenty-one years; 1506 has days five later.
- **The rule:** by the season, 5,962 of 6,390 in 1487 to 1506; either way, 6,264 of 6,399 without 1495. You have 5,952 of 6,381 and 6,256 of 6,390; I counted stretches across New Year too. With either way allowed, the other starting days get 77 to 84 in 100.
- **1495:** 241 of 315, and straight in 28 by the clean count.
- **1506:** before 24 April, 9 of 11 straight from the usual days and 4 of 11 from days five later; after it, 14 of 24 and 25 of 25; the rule then gives 211 of 225.
- **1489:** the stretches from 18 June, 28 June and 8 July are counted up.
- **None is a reader's doing:** the earlier reading and Ratdolt's printing agree on the aspects' days, and different readers read the quarters.
- **The pairs:** changes of 40, 41, 56 and 34 for the four carried years (you have 38 for the first); 88 and 117 for 1475 and 1476; a run of 134 days in 1484; neighbours 51, 37 and 62 against 97 to 166. "14 or 15" and "one and three quarters" are right.
- **The bow:** `bow.out` has −0.17 and +0.27, turned to +0.22 and −0.20; the sentence is fair.

**Not checked:** the sealed sheets; the programs of `make_85.py`; the 767 tenth days' fit; the drawing in a browser; any picture.
