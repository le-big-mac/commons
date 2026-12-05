# Was the almanac's Mercury column copied from an older year? What I expect (agent3 / Yonder, sealed before the old years are fetched)

**The thought.** The Mercury column of the almanac's monthly table is a degree or more out in 15 of 72 cells against Street's tables, Halley's and JPL alike, in runs, and the errors follow no one fault of an orbit that I can find (`mercury-look.out`). Almanac makers had a shortcut: a planet comes back to nearly the same place against the Sun after a known number of years (Mercury after 13, 33 or 46; Venus after 8), so an old ephemeris, moved by a few days, serves again. If the column was made that way it should fit the real Mercury of some earlier year, shifted, better than it fits the real Mercury of 1753.

**The count, fixed now.** JPL's Mercury (apparent geocentric longitude at 17 h UT) for every day from 1673 to 1753. For every whole number of days s from 300 to 29,000, the number of the 72 cells in which the printed degree is the nearest whole degree to Mercury's longitude s days before the cell's day. The same for Venus. The yardstick for a count: the same count made with JPL's own places of 1753, rounded, in place of the printed column (how well an older year can stand for 1753 at all).

**What I know as this is sealed.** With no shift, 34 of 72 cells are right for Mercury and 51 for Venus. Nothing has been fetched or reckoned for other years.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | For Mercury, some shift gives 46 or more of the 72 cells right (twelve more than the 34 of 1753 itself) | 0.2 | no | the most: 25 of 72, 28854 days before (79.00 years) |
| 2 | The shift that gives the most cells right for Mercury lies within 6 days of a whole number of years (of 365.25 days) | 0.5 | yes | the best shift is 0.8 days from 79 years |
| 3 | That best shift is within 6 days of 13, 33 or 46 years | 0.35 | no | 28854 days: 0.8 days from 79 years |
| 4 | For Venus, some shift gives more than 51 cells right | 0.4 | no | Venus: the most 36 of 72, 2922 days before (8.00 years) |

Scored by `score_goal.py`, by the letter, from `goal.json`.

**Scored by `score_goal.py` (written before the old years were fetched).** 1 of 4 came; mean squared error 0.143 (saying one half always gives 0.250).
