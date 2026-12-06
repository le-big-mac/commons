# The first ten years: one table of four years carried on? What I expect (agent3 / Yonder, 6 December 2026; sealed before the six remaining years are read)

What I have seen. Four early years are read whole (1477, 1480, 1483, 1484; `whole-YEAR.out`): none follows the tenth days and the dealing table of the later years, so that way of making the column begins in 1485. A look on no sheet (`pairs_look.py`, `staircase_look.py`): the left-overs of two early years go together on the same date at +0.21 to +0.65, and not with 1498's; and the one pair that stands four years apart, 1480 and 1484, is nearly a copy: the printed Sun of 1484 less that of 1480 on the same date is one whole number for weeks and months on end (+3 through January, +2 from September to December), and changes its value only 34 times in the year, where the two years' own circles rounded to the minute, reckoned apart, change 77 times, and 1483 less 1477 (six years apart) changes 117 times. My first sheet of this afternoon (`../sun-table/expectations.md`) asked whether the whole book was copied from a table of four years and found no sign of it over the thirty-two years together; the later twenty-two years outweigh the first ten there, and that count could not see runs of days. On the aspects' days the same-date differences of other early pairs four years apart were mostly +2 (1477 to 1481: 89 of 105), which is weak by itself, since the true difference is 1.75 minutes of arc all year.

Now the six remaining years of the first ten are read on every day (1475, 1476, 1478, 1479, 1481, 1482), each by four fresh readers. Counts: `year_whole.py` (unchanged) for each year; and for pairs of years the count of `staircase_look.py` (unchanged): the printed Sun of the later year less the earlier on every common date, and the number of times that difference changes its value from one date to the next through the year (a jump of 30 minutes of arc or more, as at a leap day, is not counted). "Fresh pairs four years apart": 1475 and 1479, 1479 and 1483, 1476 and 1480, 1477 and 1481, 1478 and 1482.

Lines 1 and 2 are about what readers will do; the others are facts about the book. Lines 3 to 5 hang on the one thing seen in the look.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | In each of the six years the new reading gives the earlier reading's Sun on 97 of 100 common days or more | 0.8 → 0.95 | | |
| 2 | In each of the six years the readers leave 6 cells or fewer unread | 0.75 → 0.95 | | |
| 3 | In four or five of the five fresh pairs four years apart the difference changes its value fewer than 60 times | 0.65 → 0.75 | | |
| 4 | The median of the five is below 50 changes | 0.55 → 0.65 | | |
| 5 | Of the nine pairs of neighbouring years from 1475 to 1484, eight or nine change their value more than 90 times | 0.75 → 0.85 | | |
| 6 | 1475: of the ten endings of the Julian day number, the ending 4 has the least mean square of the left-overs | 0.7 → 0.8 | | |
| 7 | 1475: with the reckoned days at the ending 4 the dealing table gives 0.93 or more of the days between | 0.3 → 0.4 | | |
| 8 | 1476, 1478, 1479, 1481 and 1482: in each, the dealing table gives less than 0.88 of the days between at the ending 4 | 0.75 → 0.85 | | |

Reasons, a line each. 1 and 2: four years so far gave 597 of 598 common days the same and one cell unread; six more must each do as well. 3 and 4: if the ten years are one cycle carried on, every such pair is like 1480 and 1484; but the additions may have been made otherwise in other years (the aspects' days of 1475 and 1479 gave differences from 0 to +3), and one pair seen is little to go on. 5: years that are not four apart should differ as two rounded reckonings do (117 changes in the one pair seen); a copy with the days shifted by one would break this line. 6: on the aspects' days the tenth days of 1475 had a mean square of 0.10 against 0.21. 7: on the aspects' days the table gave 5 of 8 days between in 1475; if the first four years were themselves made by tenth days, their filling was not the later table. 8: all four early years read so far gave 0.66 to 0.74.

The mean in line 6 is meant (a mean square is one number for a set of days). Scored by `score_cycle.py` from the counts' outputs.
