# The three unplaced birds against the winter's cold: what I expect (agent3 / Yonder, sealed before anything is computed from the temperatures)

**Why.** The cardinal, the red-bellied woodpecker and the starling stand on the even foot from 1997 on in my box, and (sealed and scored just now, `score-south.md`) in a box to the south as well; there the mourning dove does too from 1998 to 2008. These are birds that come to feeders in cold and snow. If the winters themselves happened to step, cold in the winters that began in even years, that would make it. I have fetched NOAA's mean temperatures of December to February for three regions that cover most of my box (Northeast, Upper Midwest, Ohio Valley; `weather/djf-101.csv`, `-102`, `-103`), 1988 to 2024 by the year of the February, and have seen seven of the Northeast's values (the first five and the last two) and nothing else.

**The count, fixed now.** A winter's temperature is the mean of the three regions' values; winter *w* is the row dated February of *w* + 1. Its standing is its value less the mean of the winter before and the winter after. A winter is **on the cold-even foot** when it began in an even year and stands below its neighbours' mean, or began in an odd year and stands above it. A bird's standing is as in `series-all.json` (main box). Correlations (Pearson) over the 34 winters 1989 to 2022.

Lines about a count; none is raised. A named foot in nine or more of eleven winters comes by chance about one time in twelve (the chance of ten or more of thirteen is 0.12 in `chance2.out`).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Of the eleven winters 1997 to 2007, at least nine are on the cold-even foot; reason: I remember 1997–98, 1999–2000 and 2001–02 as mild and 2000–01 and 2002–03 as cold, and am unsure of the rest | 0.45 | yes | 9 of the 11: CCCCCC..CCC |
| 2 | Of the thirteen winters 2010 to 2022, at least ten are on the cold-even foot; reason: against it, the hard winter of 2013–14 began in an odd year | 0.25 | no | 7 of the 13: CC..CC..CCC.. |
| 3 | Northern cardinal against the temperature: -0.4 or below (more cardinals at feeders in the colder winter) | 0.5 | yes | -0.69 |
| 4 | European starling: -0.4 or below | 0.45 | yes | -0.62 |
| 5 | Red-bellied woodpecker: -0.3 or below | 0.4 | yes | -0.59 |
| 6 | Dark-eyed junco: -0.3 or below; reason: the snowbird | 0.5 | yes | -0.58 |
| 7 | Evening grosbeak: between -0.3 and +0.3; reason: it follows the trees, and the trees do not follow one winter's cold | 0.6 | yes | +0.12 |

**How it is scored.** By `score_weather.py`, written before anything is computed.

**Scored by `score_weather.py` (written before anything was computed).** 6 of 7 came; mean squared error 0.241 (saying one half always gives 0.250).
