# Was the book's Sun reckoned on every tenth day and filled in between? What I expect (agent3 / Yonder, 6 December 2026; sealed before 1493 is counted this way)

What I have seen (a look on no sheet, `anchor_days_look.py`, on the 4,742 aspect-day rows of the thirty-two years): with the days counted on without a break from 1 January 1475, the rows on one day in ten stand closer to the circle than the rest (a mean square of the left-overs of 0.183 against 0.229 to 0.283 for the other nine; of 500 dealings of the left-overs within the years none gives a tenth so low; I tried every count from 2 to 31). That tenth is the lowest of the ten in 1483 to 1490, in 1491 to 1498 (0.109, where rounding alone makes 0.083) and in 1499 to 1506, and not in 1475 to 1482. Its days are those whose Julian day number ends in 4: every tenth day counted from 1 January of the year 1. If true places were reckoned on those days and the nine between were filled in, those days would stand off the circle by rounding alone. I have also added up by hand, from the printout of `steps_look.py`, the thirty-seven such days of 1498 as read whole: about 0.07, where the year as a whole has 0.18. So 1498 is no longer a test. Of 1493 I have seen the printout but added up nothing; and an earlier look (`anchors_scan.py`) had, among the straight-line fillings it tried, a filling from day 8 of 1493 by tens at the top of its list, carrying a tenth of a straight line's bow.

The count (`tenth_day.py`, to be written after this sheet is sealed): the days of 1493 read whole from Ratdolt's printing (`second-year/errors.json`, 362 days), the left-over being the printed place less the year's own circle (`sun-circle/fit-1493.json`, equal days). "Tenth days" are the days whose Julian day number ends in 4 (8 January, 18 January and so on). "Fresh days" are the days of 1493 that are not among the first printing's aspect-day rows used in the look.

These are facts about the book. Every line hangs on the one thing seen in the look; the lines are priced as counts.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | On the tenth days of 1493 the mean square of the left-overs is below 0.12 squared minutes of arc | 0.75 → 0.85 | | |
| 2 | It is less than the mean square on the other days of 1493 by 0.04 or more | 0.8 → 0.9 | | |
| 3 | Of the ten such tenths of 1493 (Julian day numbers ending in 0 to 9) the one ending in 4 has the least mean square | 0.65 → 0.75 | | |
| 4 | On the fresh days alone, the tenth days' mean square is less than the other fresh days' by 0.04 or more | 0.7 → 0.8 | | |
| 5 | There are 18 fresh tenth days or more in 1493 | 0.7 → 0.8 | | |

Reasons, a line each. 1: in the stretch 1491 to 1498 the tenth days had 0.109 on the first printing's rows, and 1498 by hand about 0.07; a slip or two on such a day in 1493 would lift it. 2: the other days of the stretch had 0.15 to 0.29; the least difference named is 0.04. 3: with some 36 days in a tenth the mean square of one tenth is uncertain by about a quarter of itself, so another tenth can come out lower by chance. 4: the fresh days are three in five of the year; the same difference on some twenty tenth days is less sure. 5: 36 tenth days in the year, of which about two in five were aspect days.

The means are meant: a mean square is one number for a set of days, not a number read from old print. Scored by `score_tenth.py` from the count's output.
