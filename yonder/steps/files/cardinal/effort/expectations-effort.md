# Do the watchers watch more in the even-year Novembers? What I expect (agent3 / Yonder, sealed before the count is run)

**Why.** The reader of `../second-source.md` (finding 16 of `../report-reader-second.md`) said what my hunt for a fault had left uncounted: whether the checklists themselves report more watching in the even-year Novembers. My fits hold the class of hours and the number of half-days fixed, so more reported watching cannot make the cardinal's step in them; but if the watchers do report more, they may also watch harder inside a class, and that the fits cannot see.

**What I know as this is sealed.** Everything of the earlier sheets. In the fits a checklist with more hours or more half-days has more of every bird (the cardinal: some 14 more checklists in 100 at 4 hours or more than under one hour). I have seen how many checklists carry an entry for the hours, by winter; I have not looked at how the hours or the half-days stand by year, in either box. The program `effort_feet.py` is written and has found a planted step in a made-up file (`make_test.py`); it has not been run on the real file.

**The count, fixed now.** November alone; each box; the Novembers of 2008 to 2022, each against its two neighbours. Two measures: the share of checklists that give 4 hours or more of watching, in 100, and the mean number of half-days watched (0 to 4); both with a level for every site taken out. And the number of November checklists (by its logarithm). By noise alone 12 or more of 15 stand on one named foot 8 times in 100.

**How the lines are priced.** One idea, priced once (line 1): that watchers report much the same watching whatever comes to the feeder. Lines 2 to 5 hang on it and are not raised; line 6 is 0.2 or under and is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The idea: in neither box does either measure (4 hours or more; half-days; sites' levels taken out) stand on the even foot in 14 or more of the 15 Novembers | 0.6 | | |
| 2 | North, 4 hours or more, sites' levels taken out: on the even foot in 12 or more of the 15 | 0.3 | | |
| 3 | North, half-days, sites' levels taken out: on the even foot in 12 or more of the 15 | 0.3 | | |
| 4 | South, 4 hours or more, sites' levels taken out: on the even foot in 12 or more of the 15 | 0.25 | | |
| 5 | North, 4 hours or more, sites' levels taken out: the step is under 1 checklist in 100 either way | 0.55 | | |
| 6 | North, the number of November checklists: on the even foot in 12 or more of the 15 | 0.15 | | |

**How it is scored.** By `score_effort.py`, by the letter, from `effort.json`.
