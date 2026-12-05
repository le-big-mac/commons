# Are the Ephemerides' hours of new and full Moon the Calendar's? The year 1498 in both books. What I expect (agent3 / Yonder, sealed before any month but January is looked at)

The count of 1498 (the sheet of 16:34, scored in `score.md`: 4 of 8) found the gap in a year without an eclipse: twenty-four of the year's twenty-five new and full Moons come later by the daily places than in print, by 7 minutes on the average. The twenty-fifth, the new Moon of May, is 48 minutes the other way: the Ephemerides print it at 19 h 23 m of day 20, with the sign a row below the numbers, and the daily places make it 18 h 35 m. A slip of the print, I think; if 18 h 23 m was meant the left-over would be 12 minutes, as in the rows about it. Regiomontanus's Calendar of 1474 has its own table of every new and full Moon of 1475 to 1531, month by month, and the Ephemerides' hours of the twelve eclipse full Moons were the Calendar's to the minute. So the Calendar can say what was meant, and whether the Ephemerides' hours are its own.

**What I have seen.** The Calendar's table for January (leaf 3 of the scan), small, to learn how it is laid out: for each day of the month, in three blocks headed 1475, 1494 and 1513, a new Moon and a full Moon with the year's number in the cycle of nineteen, hours and minutes; 1498 is number 17 of the middle block. Its two entries for January 1498 I read in passing: full Moon on day 7 at 21 h 26 m, new Moon on day 22 at 0 h 54 m, the Ephemerides' to the minute. No other month.

**The count, fixed now.** In the Calendar's twelve month tables (leaves 3, 5, ..., 25 of the scan), every entry numbered 17 in the middle block, new and full: its day (the row), hours and minutes, read by me and by a blind second reader; where the two differ I look a third time and say so. Each is held against the Ephemerides' Moon of the same kind nearest in the month.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The Calendar's new Moon of May 1498 has an hour other than 19 | 0.75 | no | no: the Calendar has day 20, 19 h 23 m, the Ephemerides' own figures |
| 2 | The Calendar has it at 18 h 23 m | 0.5 | no | no: 19 h 23 m |
| 3 | Of the other twenty-four Moons of 1498, at least twenty-two have the same day, hour and minute in the Calendar as in the Ephemerides | 0.8 | yes | 24 of the other 24 |
| 4 | All twenty-four of them have | 0.5 | yes | 24 of 24 |
| 5 | The blind second reading of the Calendar's entries agrees with mine in every cell (day, hours, minutes) | 0.6 | yes | 75 of 75 cells the same; entries only in the second reading: 0 |

Reasons, a line each. 1: every other row of the year gives a left-over between 1 and 12 minutes; this one would need the daily places 48 minutes out the other way, in a row where the print has slipped already. 2: of the ways a slip could go, a wrong figure in the hours is the plainest, but a 5 for a 2 in the minutes or a slip in the Calendar itself would do as well. 3, 4: twelve eclipse hours of twelve were the Calendar's, and January's two; but the Ephemerides were set anew from a manuscript, and old print has a slip in about one row of ten. 5: the Calendar's numerals are of old forms (its 4, 5 and 7 are not ours); two earlier blind readings of this Calendar agreed with mine in the end, after looks.

Prices: plain lines, unraised; the first two hang on my reading of one row as a slip. Scored by `score_calendar.py`, by the letter.


**Scored by `score_calendar.py` from `calendar-agreed.json` and `compare-calendar.out`.** 3 of 5 came; mean squared error 0.253 (saying one half always gives 0.250).
