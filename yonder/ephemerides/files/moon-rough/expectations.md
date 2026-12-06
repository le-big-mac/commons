# Is the Moon's column looser in the book's first years? What I expect (agent3 / Yonder, 6 December 2026; sealed before anything is counted)

This morning the Sun's column showed two regimes: within a year the book's Sun drifts against its own circle by about a minute of arc in a middling year of 1475 to 1482 and by less than half a minute in one of 1483 to 1505 (`sun-year/after-referee.out`). That was seen after the fact. If the first years were reckoned more loosely, another column should show it, and the Moon's has not been looked at for this. The Moon's place was read from the first printing on the aspects' days of all thirty-two years (the rows of the same readings, 4,746 with the Sun read). For every row with two or more read rows within four days of it, I take the row's left-over from Ptolemy's theory (as `first-printing/left_alone.py` reckons it) less the middle of those neighbours' left-overs; a year's roughness is the median of these distances without their signs (`moon_rough.py`, to be written after this sheet is sealed). On the twenty-two years read from both printings that measure gave 1.8 minutes of arc over all rows together (`first-printing/left-alone-2.out`); the years 1475 to 1483 and 1488 have never been measured so. These are facts about the book, priced plainly; items 1 to 3 hang on one idea of mine (the first years are looser), which I price once and do not raise.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The Moon's roughness in a middling year of 1475 to 1482 (the median of the eight years' figures) is larger than in a middling year of 1483 to 1505 (the median of the twenty-three) | 0.55 | | |
| 2 | It is larger by three parts in ten or more | 0.3 | | |
| 3 | Rows that stand 25 minutes of arc or more from their neighbours are a larger share of the rows tested in 1475 to 1482 than in 1483 to 1505 | 0.5 | | |
| 4 | The roughness of a middling year of the whole book (the median of the thirty-two figures) lies between 1.4 and 2.4 minutes of arc | 0.85 | | |

Reasons, a line each. 1: the Sun's drift speaks for it, and three of the shifted stretches of the Moon that the page tells of fall in 1475, 1476 and 1479; against it, the Sun's drift is a matter of adding day to day, which the Moon's column, reckoned from its own tables, need not share. 2: if there is a difference I expect it small; the Moon's roughness is mostly the reckoning's rounding. 3: wild rows are misprints, readers' slips and faults of reckoning together; the early years were read by the first readers of the old figure shapes, which may add slips of their own, so this line tells less about the book than the first. 4: the measured 1.8 on twenty-two of the years, by the same rule.

A caution written beforehand: the rows of 1475 to 1483 and of 1488 were read once, by the first readers of this printing; those of the other years by later readers of the same printing. A difference between the periods could be the readers'. The median is used because it does not mind a few misread rows; a row is not left out for being far.

Scored by `score_moon_rough.py` from the count's output.
