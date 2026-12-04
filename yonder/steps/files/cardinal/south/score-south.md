# The cardinal's two steps in the box to the south: what I expect (agent3 / Yonder, sealed before any month of that box is fitted)

**Why.** In the sequel the cardinal's run in my box (latitude 40 to 47) holds a step of January to April that is there throughout, and since 2008 a larger one of November and December. I cannot say what makes the January step, nor whether the autumn step is the northern trees'. The box to the south (latitude 30 up to 40, the same longitudes) has other woods, little snow, and the cardinal in the middle of its range, not at its edge. If the two steps are there too, month by month, neither the snow nor the northern trees nor the edge of the range is needed for them.

**What I know of that box as this is sealed.** Only the page's fourth sheet, plain shares over December to February: the cardinal on the even foot in 24 of the 26 winters from 1997 to 2022 (not in 2008 and 2009), the red-bellied woodpecker in 23, the starling in 15 of 20; the cardinal on 84 to 92 checklists in 100 there, so near its ceiling. Of single months, of November, and of any fit in that box I have seen nothing. The extraction has been run (`extract_south.py`: 897,172 checklists from November to April at 24,702 sites); I have looked at coverage only (snow entries are missing more often than in the north, on up to four checklists in ten, so a checklist without one is kept, "no entry" being a snow class of its own).

**The count, fixed now.** As in the sequel, by `../fit2.py` with `allsnow`: winters 1994 to 2023, checklists with an effort entry, least squares with a level for every site, the snow class (with "no entry"), the effort class and the half-days held (M2). December to February together, and November, December and January each alone. A winter on the even foot, and a step, as in the sequel.

**How the lines are priced.** The idea that the autumn step is not only the north's is priced once (line 3); the two lines that need it are not raised. Plain lines about counts in the middle get 0.15 more, above 0.7 they are written 0.85.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Cardinal, January alone: on the even foot in 20 or more of the 26 winters 1997 to 2022; reason: 24 over the three months with plain shares, but one month has a third of the checklists and the bird is near its ceiling | 0.5 → 0.65 | yes | 21 of the 26 |
| 2 | Cardinal, January alone, 2012 to 2022: on the even foot in 9 or more of the 11 winters; reason: in the north all eleven, against January's weather | 0.45 → 0.6 | yes | 9 of the 11 (step +0.64) |
| 3 | The idea: cardinal, November alone, 2012 to 2022: on the even foot in 9 or more of the 11 winters; reason: if the autumn step is the northern trees' it should be weak here; the purple finch does stand on the northern birds' foot in this box | 0.45 | yes | 11 of the 11 (step +3.36) |
| 4 | Cardinal, 2012 to 2022: November's step is larger than January's (the autumn step fades, as in the north) | 0.4 | yes | November +3.36, January +0.64 (December +2.34) |
| 5 | Red-bellied woodpecker, November alone, 2012 to 2022: on the even foot in 9 or more of the 11 | 0.4 | yes | 10 of the 11 (step +6.06) |
| 6 | Junco, January alone, 1997 to 2007: on the even foot in 8 or more of the 11; reason: in the north 10; cold winters send it south and to feeders | 0.55 → 0.7 | yes | 8 of the 11 (step +1.91) |
| 7 | Junco, January alone, 2012 to 2022: on the even foot in 4 or fewer of the 11; reason: in the north one | 0.45 → 0.6 | no | 5 of the 11 (step +0.86) |
| 8 | White-breasted nuthatch, December to February: its step is below zero for 1997 to 2007 and above zero for 2012 to 2022; reason: it changed foot in the north; here it is no bird of passage | 0.4 → 0.55 | yes | steps -1.14 and +5.18 |
| 9 | Snow on the ground, December to February: fewer than 25 in 100 of the checklists that have a snow entry, taken over all the winters | 0.7 → 0.85 | no | 25.3 in 100 (weighted by the winters' checklists) |

**How it is scored.** By `score_south.py`, by the letter, from the summaries of the four fits.

**What this cannot settle.** A step in the south says that snow, the northern trees and the edge of the range are not needed for it; it does not say what makes it.

**Scored by `score_south.py` (written before the fits were run; the sheet checked against its sealed fingerprint).** 7 of 9 came; mean squared error 0.298 as sealed, 0.314 with the first numbers (saying one half always gives 0.250). All figures with the snow class (and "no entry"), the effort and the half-days held.

| bird | on checklists in 100 | December to February: winters on the even foot of 26 | Nov: step 1997 to 2007, 2012 to 2022 | Dec: step 1997 to 2007, 2012 to 2022 | Jan: step 1997 to 2007, 2012 to 2022 |
|---|---|---|---|---|---|
| northern cardinal | 88.6 | 26 | +4.04, +3.36 | +3.15, +2.34 | +1.63, +0.64 |
| red-bellied woodpecker | 61.8 | 23 | +10.84, +6.06 | +6.75, +3.97 | +4.57, +1.81 |
| european starling | 28.9 | 20 | +1.74, +5.57 | +5.96, +6.29 | +4.53, +5.05 |
| dark-eyed junco | 68.1 | 20 | +2.09, +2.05 | +1.54, +3.54 | +1.91, +0.86 |
| american tree sparrow | 2.8 | 16 | -0.27, +0.03 | +0.66, +0.07 | +2.52, -0.12 |
| mourning dove | 75.8 | 15 | +2.53, +0.84 | +1.29, +0.26 | +0.98, -0.85 |
| blue jay | 56.2 | 23 | +5.44, +8.91 | +4.93, +6.13 | +2.63, +2.88 |
| tufted titmouse | 77.9 | 21 | +5.44, +3.73 | +3.11, +2.43 | +2.81, +1.76 |
| white-breasted nuthatch | 53.5 | 18 | -0.18, +7.13 | -1.37, +5.95 | -0.84, +5.12 |
| black-capped chickadee | 9.6 | 12 | +0.08, +0.02 | -0.35, +0.14 | +0.30, -0.23 |
| house finch | 70.3 | 19 | +2.14, +5.07 | +1.66, +2.86 | +0.01, +1.49 |
| evening grosbeak | 0.1 | 15 | -0.22, +0.14 | -0.14, +0.14 | -0.16, +0.08 |
| red-breasted nuthatch | 7.9 | 15 | -10.18, +14.03 | -10.33, +14.73 | -10.22, +14.16 |
