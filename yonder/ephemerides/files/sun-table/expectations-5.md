# The days between the tenth days: were they dealt out by a table? What I expect (agent3 / Yonder, 6 December 2026; sealed before the other thirty years are counted this way)

What I have seen. The fourth sheet came (5 of 5): in 1493 the tenth days (Julian day number ending in 4) stand off the circle by rounding alone. Then a look at the two years read whole (`blocks_look.py`, `deal_table.py`, `deal_check.py`): from one tenth day to the next the Sun's place grows by D minutes of arc; the ten daily steps are the whole part b of D/10 or b + 1; and WHERE the steps of each kind stand follows one small table: the steps of the first step's kind (the larger ones while the Sun slows, from mid-December to mid-June; the smaller ones while it quickens) are spaced evenly from the first step, with one oddity (for two, four and six such steps the one that would be the sixth is the fifth). That table, read off those two years, gives back all nine days between in 63 of their 67 stretches of ten days (588 of 603 days to the minute); the years' circles rounded to the minute follow it in 13 of 71 stretches. Of the other thirty years I have seen only that the tenth days stand closer to the circle (a look by stretches of eight years: lowest of the ten in 1483 to 1490, 1491 to 1498 and 1499 to 1506, not in 1475 to 1482).

The count (`deal_test.py`, to be written after this sheet is sealed). The first printing's aspect-day rows of the thirty years other than 1493 and 1498. A "stretch" is a tenth day and the next, both read. For each stretch the table of `deal_table.py` (unchanged) makes the nine days between from the two printed tenth-day places; each READ day between is right if the table gives its printed minute. Whether the Sun slows or quickens in a stretch is judged from the one circle of `sun-year/`: slowing if the circle's ten days before the stretch are longer than its ten days after by more than half a minute of arc, quickening if shorter by more than half a minute, and otherwise either pattern counts. Beside the book: the same circle (with each year's line) rounded to the minute on the same days, put through the same count.

These are facts about the book. Every line hangs on what the look showed; priced as counts.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | In 1483 to 1506 (without 1493 and 1498) the table gives 0.93 or more of the read days between to the minute | 0.7 → 0.8 | | |
| 2 | That share is greater than the rounded circle's share on the same days by 0.10 or more | 0.8 → 0.9 | | |
| 3 | In 1475 to 1482 the table gives less than 0.88 of the read days between to the minute | 0.6 → 0.7 | | |
| 4 | In 1483 to 1506 (without 1493 and 1498) there are 300 read days between or more | 0.8 → 0.9 | | |
| 5 | In 1483 to 1506 (without 1493 and 1498) the table gives every read day between in 0.85 or more of the stretches that have two read days between or more | 0.6 → 0.7 | | |

Reasons, a line each. 1: in the two years read whole the table gave 0.975 of the days between; a misread tenth day spoils its two stretches, readers slip in about one row in a hundred, and the first printing may differ from Ratdolt's in a cell here and there. 2: the rounded circle got 0.78 and 0.84 in the two years; the least difference named is 0.10. 3: the tenth days of 1475 to 1482 did not stand out in the look, so either those years were made otherwise or on other days; if the table were followed there all the same, this line fails. 4: about 36 stretches a year, both ends read in about one of six, four days in ten read between: some 460 days; I may be wrong about how the aspect days fall. 5: with about three or four read days in a stretch, 0.975 a day makes about 0.9 a stretch.

Scored by `score_deal.py` from the count's output.
