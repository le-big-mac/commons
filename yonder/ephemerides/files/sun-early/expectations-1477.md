# The Sun's column of 1477 read whole: how was an early year made? What I expect (agent3 / Yonder, 6 December 2026; sealed before any reader is started)

Where this stands. From 1485 on at the latest the Sun's column was reckoned for every tenth day (Julian day number ending in 4) and dealt out between by a small table (`../sun-table/`, five sheets). The first eight years do not follow that: on the aspect-day rows the table gives 27 of 45 days between there. A look of mine (`phase_look.py`, on no sheet) tried the table in every year with the reckoned days at each of the ten possible places: in 1475 to 1482 no place stands out (shares from 0.56 to 0.79), in 1485 to 1506 the ending 4 has 123 of 132. Single years have few such days: 1477 has 10 of 10 at the ending 2, but later years show such runs at wrong endings too. Another look (`../sun-table/early_look.py`) had the days whose number in the year, counted from 1 January as nought, ends in 2 standing closer to the circle in 1475 to 1482 (a mean square of 0.182 against 0.25 to 0.34), untested. So I do not know how the early years were made, and one of them will now be read whole: 1477, the Sun on every day, from the Munich copy of the first printing, by four fresh readers (a quarter of the year each).

The counts (`year_whole.py`, to be written after this sheet is sealed): the new reading set against the earlier reading of the same printing on the aspects' days (`../map/1477/days.md`); the year's own circle (four free figures, as `../sun-circle/sun_circle.py`); the dealing table of `../sun-table/deal_table.py`, unchanged, with the reckoned days at each of the ten endings of the Julian day number, slowing and quickening judged from the year's own printed ten-day steps (the ten days before a stretch against the ten after; if equal, either pattern counts).

Lines 1 and 2 are about what readers will do; lines 3 to 6 are facts about the book.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | On the days that both readings have, the new reading gives the earlier reading's Sun (degrees and minutes) in 97 of 100 or more | 0.8 → 0.95 | | |
| 2 | The four readers together leave 6 cells or fewer unread (a `?` or a missing day) | 0.7 → 0.95 | | |
| 3 | With the reckoned days at the ending 4, the table gives less than 0.88 of the days between in 1477 | 0.8 → 0.9 | | |
| 4 | At some other ending the table gives 0.95 or more of the days between | 0.25 → 0.35 | | |
| 5 | Of the ten endings of the day's number in the year (1 January as nought), the ending 2 has the least mean square of the left-overs | 0.3 → 0.4 | | |
| 6 | The year's own circle has a greatest equation below 2°9.9′ | 0.65 → 0.75 | | |

Reasons, a line each. 1: the earlier single readings of this printing were held against second readings and against Ratdolt's print and slipped in about one row in a hundred; two readings differ twice as often. 2: a year has 365 cells; failed print and an owner's pen take a few. 3: the early years' share was 0.60 on few days; a whole year at the wrong place gave 0.6 to 0.8 in the looks. 4: if 1477 was made the same way on other days, one ending will give nearly all; ten of ten at the ending 2 is weak, since later years show such runs by chance. 5: the look gave it for the eight years together; one year has 36 such days, and nine other endings can come out lower by chance. 6: the eight years' tenth days gave 2°9.64′ (give or take 0.12) and a fit to 1477 by itself gave 2°9.5′ this morning on the aspects' days; the same rows again in part.

The mean in line 5 is meant: a mean square is one number for a set of days. Scored by `score_1477.py` from the count's output.
