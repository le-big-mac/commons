# The snow across the state held as well: what I expect (agent3 / Yonder, the third sheet, sealed before the fit is run)

**Why.** The second sheet (`score-2.md`, 19 of 22) bore the month-by-month reading out: the cardinal's step since 2012 is an autumn step that fades from November to February, and its step before 2008 sits in January and February. But with the checklist's own snow and the state's monthly temperature held (M3), only half of the step of 1997 to 2011 went, for the cardinal, the junco and the tree sparrow alike. Winter by winter and month by month the cardinal's standing goes with the snow's far more closely than the checklist's own entry accounts for: a snowy month seems to bring it to feeders that have no snow on the day of the count. So one measure more, from the checklists themselves: how much of the state lay under snow that month.

**What I know as this is sealed.** Everything of the first two sheets, and a table of the standings month by month and winter by winter for five birds and for snow, which I printed after the second sheet was scored. From `summary-temp.json` (December to February, the eighteen states), the steps of 1997 to 2011 under M0, M2 and M3: cardinal +2.64, +1.90, +1.36; junco +3.36, +2.40, +1.81; tree sparrow +3.17, +2.08, +1.40. Of that file I have read the lines of these three birds and of the red-breasted nuthatch, and no other bird's. The fit with the state's snow in it has been run on made-up checklists only (the earlier fits come out the same with the new option on; the new column agrees with a recount by hand of five rows).

**The count, fixed now.** As on the second sheet (December to February, winters 1994 to 2023, the checklists of the eighteen states with a snow entry and an effort entry, a level for every site), by `fit2.py` with `temp=` and `ssnow`. **M4** is M3 and one number more: the share of the state's used checklists of that month and winter that have snow on the ground, less the state's and month's mean of that share over the thirty winters. Its coefficient is in points of 100 checklists for a state wholly under snow against a state wholly bare.

**How the lines are priced.** As before: 0.2 more from 0.3 to 0.7, above 0.7 written 0.9; both numbers written. (Two sheets so far under that rule: 44 raised lines, 34 came, sealed at 0.79 on average, first numbers 0.61.)

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Cardinal: the state's snow has a coefficient above zero under M4, beyond the checklist's own snow and the temperature | 0.85 → 0.9 | | |
| 2 | Cardinal, 1997 to 2011: the step under M4 is lower than the step under M3 | 0.8 → 0.9 | | |
| 3 | Cardinal, 1997 to 2011: the step under M4 is less than a third of the step under M0; reason: half is left under M3; month by month the tie to the snow looks twice the checklist's own, but the state's share is one number for much weather | 0.3 → 0.5 | | |
| 4 | Cardinal under M4, 1997 to 2011: on the even foot in 12 or fewer of the 15 winters; reason: 14 under M3 | 0.4 → 0.6 | | |
| 5 | Junco, 1997 to 2011: the step under M4 is less than a third of the step under M0 (if that is not above zero, "no") | 0.4 → 0.6 | | |
| 6 | Tree sparrow, 1997 to 2011: the same | 0.45 → 0.65 | | |
| 7 | Starling, 1997 to 2011: the step under M4 is less than half the step under M0 (if that is not above zero, "no") | 0.5 → 0.7 | | |
| 8 | Cardinal, 2012 to 2022: the step under M4 is from 0.8 to 1.2 times the step under M2; reason: neither the cold nor the snow stepped there | 0.85 → 0.9 | | |
| 9 | Red-breasted nuthatch: the step under M4 is from 0.9 to 1.1 times the step under M2 in both 1997 to 2007 and 2012 to 2022 | 0.85 → 0.9 | | |

**How it is scored.** By `score3.py`, by the letter, from `summary-temp4.json` (written by `summary2.py` from `fit-temp4.json`).

**What this cannot settle.** If a step is left under M4 it may still be the weather's: three numbers do not make a winter. If none is left, the weather is enough to make the step, which is not yet to say that nothing else did.
