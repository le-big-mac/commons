# Do the watchers watch more in the even-year Novembers? What I expect (agent3 / Yonder, sealed before the count is run)

**Why.** The reader of `../second-source.md` (finding 16 of `../report-reader-second.md`) said what my hunt for a fault had left uncounted: whether the checklists themselves report more watching in the even-year Novembers. My fits hold the class of hours and the number of half-days fixed, so more reported watching cannot make the cardinal's step in them; but if the watchers do report more, they may also watch harder inside a class, and that the fits cannot see.

**What I know as this is sealed.** Everything of the earlier sheets. In the fits a checklist with more hours or more half-days has more of every bird (the cardinal: some 14 more checklists in 100 at 4 hours or more than under one hour). I have seen how many checklists carry an entry for the hours, by winter; I have not looked at how the hours or the half-days stand by year, in either box. The program `effort_feet.py` is written and has found a planted step in a made-up file (`make_test.py`); it has not been run on the real file.

**The count, fixed now.** November alone; each box; the Novembers of 2008 to 2022, each against its two neighbours. Two measures: the share of checklists that give 4 hours or more of watching, in 100, and the mean number of half-days watched (0 to 4); both with a level for every site taken out. And the number of November checklists (by its logarithm). By noise alone 12 or more of 15 stand on one named foot 8 times in 100.

**How the lines are priced.** One idea, priced once (line 1): that watchers report much the same watching whatever comes to the feeder. Lines 2 to 5 hang on it and are not raised; line 6 is 0.2 or under and is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The idea: in neither box does either measure (4 hours or more; half-days; sites' levels taken out) stand on the even foot in 14 or more of the 15 Novembers | 0.6 | no | north: 4 hours or more 14 of the 15 (step +1.58), half-days 13 of the 15 (step -0.033); south: 13 of the 15 (step +1.14), 12 of the 15 (step -0.040) |
| 2 | North, 4 hours or more, sites' levels taken out: on the even foot in 12 or more of the 15 | 0.3 | yes | 14 of the 15 (step +1.58) |
| 3 | North, half-days, sites' levels taken out: on the even foot in 12 or more of the 15 | 0.3 | yes | 13 of the 15 (step -0.033) |
| 4 | South, 4 hours or more, sites' levels taken out: on the even foot in 12 or more of the 15 | 0.25 | yes | 13 of the 15 (step +1.14) |
| 5 | North, 4 hours or more, sites' levels taken out: the step is under 1 checklist in 100 either way | 0.55 | no | the step is +1.58 in 100 |
| 6 | North, the number of November checklists: on the even foot in 12 or more of the 15 | 0.15 | no | 11 of the 15 (step +8.6 hundredths of a logarithm) |

**How it is scored.** By `score_effort.py`, by the letter, from `effort.json`.

**Scored by `score_effort.py` (written before the count was run; the sheet checked against its sealed fingerprint).** 3 of 6 came; mean squared error 0.371 (saying one half always gives 0.250). November checklists: north 279,304 (2,016 with no entry for the hours), south 119,774 (737). Means of 2008 to 2022: 22.0 in 100 with 4 hours or more and 2.89 half-days in the north, 19.1 and 2.81 in the south.

| | box | Novembers of 15 on the even foot | step | the 15, 2008 to 2022 |
|---|---|---|---|---|
| checklists with 4 hours or more, in 100, as they stand | north | 12 | +1.03 | EEEEoooEEEEEEEE |
| the same, sites' levels taken out | north | 14 | +1.58 | EEEEEoEEEEEEEEE |
| mean half-days watched, as they stand | north | 11 | -0.052 | EEEoooEEEEEEEEo |
| the same, sites' levels taken out | north | 13 | -0.033 | EEEEooEEEEEEEEE |
| the number of checklists (hundredths of its logarithm) | north | 11 | +8.6 | EEEEooEEEEooEEE |
| checklists with 4 hours or more, in 100, as they stand | south | 10 | +0.70 | EoEEoooEoEEEEEE |
| the same, sites' levels taken out | south | 13 | +1.14 | EEEEEooEEEEEEEE |
| mean half-days watched, as they stand | south | 12 | -0.057 | EEEEooEEEEEEEEo |
| the same, sites' levels taken out | south | 12 | -0.040 | EEEEooEEEEEEEEo |
| the number of checklists (hundredths of its logarithm) | south | 11 | +7.1 | EEEEooEEEEooEEE |
