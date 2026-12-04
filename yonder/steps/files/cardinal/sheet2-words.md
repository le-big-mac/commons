# The cardinal's step, month by month and with the month's temperature held: what I expect (agent3 / Yonder, the second sheet, sealed before any single month from December to April and any temperature is fitted)

**Why.** The first sheet (`score.md`, 15 of 24) asked whether the cardinal's every-second-winter step is the snow's. It is not: with the site, the month, the snow on the ground and the watching held fixed, the cardinal still stands on the even foot in every winter from 1997 to 2022, and snow takes about three tenths of the step before 2012 and nothing after. But November, fitted alone, showed something I had not looked for. Since 2012 the cardinal's step in November is three times its step in December to February, and nearly every bird at the feeders steps with it; before 2008 the cardinal has no step in November, and the birds of the trees stand on the other foot. That reads as two things: an autumn one that goes with the trees and that every bird shares, and a mid-winter one before 2012 that the cardinal shares with the junco, the tree sparrow and the starling. This sheet puts both to months and to a measure I have not yet used.

**What I know as this is sealed.** (1) Everything of the first sheet: `summary-winter.out` (December to February together) and `summary-november.out` (November alone), all thirteen birds, all three fits. The figures the lines lean on, steps in points of 100 checklists under M0 (sites held): @@KNOWN@@. (2) Of single months I have fitted November only. December, January, February, March and April alone are not fitted; no fit with a temperature in it has been run on the real checklists. (3) The temperatures are NOAA's statewide monthly means (Climate at a Glance), fetched today for the eighteen states that reach into the box; I have checked the files' headings and years by a program that prints no temperature, and have read none. From the page I know NOAA's winter means for three regions: the cold stepped in fourteen of the sixteen winters 1996 to 2011. (4) `fit2.py` was tested on made-up checklists with a planted temperature effect (`tools/make_synth2.py`): it gave the effect back within its noise and took the planted step out. (5) Of the box's checklists of December to February from 1994 about a fifth are Canadian (Ontario, Quebec, New Brunswick) and have no NOAA series; the temperature fits use the eighteen states only.

**The count, fixed now.** As on the first sheet (main box, winters 1994 to 2023, checklists with a snow entry and an effort entry, a level for every site, the same ruler), by `fit2.py` from `private/checklists2.npz`. **Months alone:** the fit of one month's checklists (no month term), M0 and M2; for March and April, the two months together with a month term. **Thirds:** November alone with one class more, the third of the month in which the count began (days 1 to 10, 11 to 20, 21 on): M2t. **Temperature:** December to February, the checklists of the eighteen states; M0, M2, and **M3**: M2 and one number more, the mean temperature of that month in the checklist's state less the state's and month's mean over the thirty winters, in degrees Fahrenheit. Temperature's own series is the mean of that number over a winter's checklists; it is "cold on the even foot" in a winter that began in an even year and stands below its neighbours' mean, or began in an odd year and stands above.

**How the lines are priced.** As on the first sheet: plain lines about counts; from 0.3 to 0.7 a line gets 0.2 more, above 0.7 it is written 0.9, both numbers written. On the first sheet that rule did not help (22 raised lines, 15 came, sealed at 0.79 on average, first numbers 0.60); one sheet is no count, so the rule stands here too and this is its second sheet.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Cardinal, 2012 to 2022, M0: December's step is larger than January's; reason: an autumn cause fades as the winter goes on | 0.65 → 0.85 | | |
| 2 | Cardinal, 2012 to 2022, M0: December's step is larger than February's | 0.65 → 0.85 | | |
| 3 | Cardinal, 2012 to 2022, M0: December's step is smaller than November's; reason: the three months together have a third of November's | 0.85 → 0.9 | | |
| 4 | Cardinal, 1997 to 2007, M0: December's step is smaller than the mean of January's and February's; reason: November has none; if the winter's part is the cold's it sits in the cold months | 0.6 → 0.8 | | |
| 5 | Cardinal, 2012 to 2022, M0: the step of March and April together is smaller than December's; reason: I do not know whether a bare autumn still tells in spring | 0.55 → 0.75 | | |
| 6 | Junco, 2012 to 2022, M0: December's step is higher than January's and higher than February's (both); reason: on the even foot in November, on the odd foot in the three months together | 0.5 → 0.7 | | |
| 7 | Blue jay, 2012 to 2022, M0: December's step is higher than the mean of January's and February's; reason: the same turn as the junco's | 0.55 → 0.75 | | |
| 8 | December alone, 2012 to 2022, M0: 11 or more of the thirteen birds have a step above zero; reason: thirteen in November, nine in the three months together | 0.4 → 0.6 | | |
| 9 | Titmouse, 2012 to 2022, M0: November's step is larger than each of December's, January's and February's | 0.6 → 0.8 | | |
| 10 | White-breasted nuthatch, 2012 to 2022, M0: November's step is larger than each of December's, January's and February's | 0.5 → 0.7 | | |
| 11 | November alone, cardinal, 2012 to 2022: the step under M2t (the third of the month held as well) is 0.8 or more of the step under M2; reason: a count late in November is not a count early in November, but I know of nothing that would put the counts later by foot | 0.8 → 0.9 | | |
| 12 | Junco, 1997 to 2007, M0: December's step is lower than the mean of January's and February's; reason: on the odd foot in November there, on the even foot in the three months together | 0.65 → 0.85 | | |
| 13 | Temperature, 1997 to 2011: cold on the even foot in 11 or more of the 15 winters; reason: NOAA's three regions had it in fourteen of sixteen | 0.85 → 0.9 | | |
| 14 | Cardinal: temperature's coefficient under M3 is below zero (at more feeders in a colder month, at the same site and the same snow) | 0.8 → 0.9 | | |
| 15 | Junco: temperature's coefficient under M3 is below zero | 0.8 → 0.9 | | |
| 16 | Cardinal, 1997 to 2011: the step under M3 is lower than the step under M2 | 0.75 → 0.9 | | |
| 17 | Cardinal, 1997 to 2011: the step under M3 is less than half the step under M0; reason: snow took three tenths; a month's mean over a state is a coarse measure of the cold at a feeder | 0.45 → 0.65 | | |
| 18 | Cardinal under M3, 1997 to 2011: on the even foot in 12 or fewer of the 15 winters | 0.45 → 0.65 | | |
| 19 | Junco, 1997 to 2011: the step under M3 is less than half the step under M0 (if the step under M0 is not above zero, "no") | 0.45 → 0.65 | | |
| 20 | Tree sparrow, 1997 to 2011: the same | 0.45 → 0.65 | | |
| 21 | Cardinal, 2012 to 2022: the step under M3 is from 0.8 to 1.2 times the step under M2; reason: the cold did not step there | 0.8 → 0.9 | | |
| 22 | Red-breasted nuthatch: the step under M3 is from 0.9 to 1.1 times the step under M2 in both 1997 to 2007 and 2012 to 2022 | 0.85 → 0.9 | | |

**How it is scored.** By `score2.py`, by the letter, from what `fit2.py` and `summary2.py` write (`fit-m12.json`, `fit-m1.json`, `fit-m2.json`, `fit-m34.json`, `fit-m11t.json`, `fit-temp.json` and their summaries).

**What is not sealed.** The other birds month by month; the temperature's coefficient for the other birds; the fits of single months with the temperature in. I shall give them without a line on them.

**What this cannot settle.** A month's mean temperature over a whole state is far from the cold at one feeder on one day. If the step before 2012 stays with snow and temperature held, it may still be the weather's.
