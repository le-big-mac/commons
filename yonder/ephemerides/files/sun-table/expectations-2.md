# Is what the circle leaves the rounding of a table of the equation? What I expect (agent3 / Yonder, 6 December 2026; sealed before anything is counted)

The first sheet of this folder is scored (2 of 5): the Sun's small faults come again on the same date in other years, but no fourth year stands out and no sawtooth of whole degrees shows. Looking afterwards, on no sheet (`profile.out`, `waves.out`), I saw that the left-over has a shape round the year that every stretch of eight years shares in part (a wave three times round of some 0.13 minutes of arc), strongest in the half of the year about the far point. One thing that would make faults bound to the Sun's place on its circle, slow where the equation changes slowly and quick where it changes fast: a table of the equation given to the whole minute for every degree of the Sun's distance from the far point, entered with filling in between. Such a table has no free number once the circle is fixed: its entries are the fitted circle's equation at 0, 1, 2 ... 359 degrees, each rounded to the nearest minute of arc.

The count (`rounded_table.py`, to be written after this sheet is sealed): for every row of the first sheet's count (the first printing's Sun on the aspects' days of thirty-two years, each year's own straight line taken away) the left-over is set against what such a table would add to the exact circle at the row's distance from the far point (the two neighbouring entries, filled in between in proportion, less the exact equation). r is the correlation over all rows; s is the share of that made-up fault that the left-overs carry (the slope of the left-over on it). The same is done for the two years read whole, each with its own circle. I have seen the left-over's shape in stretches of ten and of five degrees and its waves, and nothing of what such a table would make.

This hangs on one fresh idea of mine; it is priced once and not raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | r is 0.15 or more over the rows of the thirty-two years | 0.3 → 0.3 | | |
| 2 | r is 0.15 or more in both of the two years read whole | 0.25 → 0.25 | | |
| 3 | s lies between 0.5 and 1.5 over the rows of the thirty-two years | 0.25 → 0.25 | | |

Reasons, a line each. 1: the faults come again from year to year and are slow near the greatest equation, as rounded entries would make them; but the Alfonsine tables as I remember them give the equation to seconds, he may have used other tables, and the real table's entries need not be my circle's. If the idea is right the made-up fault has a spread of about a quarter of a minute of arc beside a printed rounding of 0.29 and the drifts, so r would be near 0.4; if it is wrong, near 0. 2: the same idea on other readings; two years, so a little lower. 3: if the idea is right in kind but the table differs in its entries, r can be there while s is off.

Scored by `score_rounded.py` from the count's output, which prints how often the same made-up fault, turned round the year by a random number of degrees, does as much.
