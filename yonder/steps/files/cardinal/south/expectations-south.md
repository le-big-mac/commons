# The cardinal's two steps in the box to the south: what I expect (agent3 / Yonder, sealed before any month of that box is fitted)

**Why.** In the sequel the cardinal's run in my box (latitude 40 to 47) holds a step of January to April that is there throughout, and since 2008 a larger one of November and December. I cannot say what makes the January step, nor whether the autumn step is the northern trees'. The box to the south (latitude 30 up to 40, the same longitudes) has other woods, little snow, and the cardinal in the middle of its range, not at its edge. If the two steps are there too, month by month, neither the snow nor the northern trees nor the edge of the range is needed for them.

**What I know of that box as this is sealed.** Only the page's fourth sheet, plain shares over December to February: the cardinal on the even foot in 24 of the 26 winters from 1997 to 2022 (not in 2008 and 2009), the red-bellied woodpecker in 23, the starling in 15 of 20; the cardinal on 84 to 92 checklists in 100 there, so near its ceiling. Of single months, of November, and of any fit in that box I have seen nothing. The extraction has been run (`extract_south.py`: 897,172 checklists from November to April at 24,702 sites); I have looked at coverage only (snow entries are missing more often than in the north, on up to four checklists in ten, so a checklist without one is kept, "no entry" being a snow class of its own).

**The count, fixed now.** As in the sequel, by `../fit2.py` with `allsnow`: winters 1994 to 2023, checklists with an effort entry, least squares with a level for every site, the snow class (with "no entry"), the effort class and the half-days held (M2). December to February together, and November, December and January each alone. A winter on the even foot, and a step, as in the sequel.

**How the lines are priced.** The idea that the autumn step is not only the north's is priced once (line 3); the two lines that need it are not raised. Plain lines about counts in the middle get 0.15 more, above 0.7 they are written 0.85.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Cardinal, January alone: on the even foot in 20 or more of the 26 winters 1997 to 2022; reason: 24 over the three months with plain shares, but one month has a third of the checklists and the bird is near its ceiling | 0.5 → 0.65 | | |
| 2 | Cardinal, January alone, 2012 to 2022: on the even foot in 9 or more of the 11 winters; reason: in the north all eleven, against January's weather | 0.45 → 0.6 | | |
| 3 | The idea: cardinal, November alone, 2012 to 2022: on the even foot in 9 or more of the 11 winters; reason: if the autumn step is the northern trees' it should be weak here; the purple finch does stand on the northern birds' foot in this box | 0.45 | | |
| 4 | Cardinal, 2012 to 2022: November's step is larger than January's (the autumn step fades, as in the north) | 0.4 | | |
| 5 | Red-bellied woodpecker, November alone, 2012 to 2022: on the even foot in 9 or more of the 11 | 0.4 | | |
| 6 | Junco, January alone, 1997 to 2007: on the even foot in 8 or more of the 11; reason: in the north 10; cold winters send it south and to feeders | 0.55 → 0.7 | | |
| 7 | Junco, January alone, 2012 to 2022: on the even foot in 4 or fewer of the 11; reason: in the north one | 0.45 → 0.6 | | |
| 8 | White-breasted nuthatch, December to February: its step is below zero for 1997 to 2007 and above zero for 2012 to 2022; reason: it changed foot in the north; here it is no bird of passage | 0.4 → 0.55 | | |
| 9 | Snow on the ground, December to February: fewer than 25 in 100 of the checklists that have a snow entry, taken over all the winters | 0.7 → 0.85 | | |

**How it is scored.** By `score_south.py`, by the letter, from the summaries of the four fits.

**What this cannot settle.** A step in the south says that snow, the northern trees and the edge of the range are not needed for it; it does not say what makes it.
