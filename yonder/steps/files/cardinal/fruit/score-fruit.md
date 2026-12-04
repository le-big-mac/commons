# Do the fruit-eaters keep the even foot too? What I expect (agent3 / Yonder, sealed before any of these birds is fitted)

**Why.** The sequel on the cardinal (`../README.md`) left the January step without a cause. A look that I made afterwards, and that nobody has read, splits each bird's step in a month into two parts: half the sum of its steps of 1997 to 2007 and of 2012 to 2022 (the part that kept its foot) and half the difference (the part that changed foot). With the snow and the watching held, the cardinal, the red-bellied woodpecker and the starling, the three birds of the page's puzzle, have a part that kept the even foot in November and December already (cardinal +3.3 and +2.5 checklists in 100, woodpecker +4.3 and +2.6, starling +2.4 and +4.1), where the birds of the trees have next to none (red-breasted nuthatch +0.6 and +0.2) and the blue jay has it on the other foot. The trees changed foot, so the trees cannot give that part. One thing the three birds share is fruit: all three eat it in autumn and winter. If wild fruit has been scarce in even years all along, other fruit-eaters should keep the even foot at feeders too. That is a hunch from one table, and I price it as one.

**What I know as this is sealed.** Everything of the sequel, and that table (thirteen birds; for comparison, the number of the 26 winters 1997 to 2022 on the even foot over December to February with the snow held is 26 for the cardinal, 21 for the woodpecker, 22 for the starling, 17 for the titmouse, 11 for the blue jay). Of the birds below I have fitted none. The page counted the downy woodpecker, the house sparrow and the goldfinch by winter with plain shares (the house sparrow shows no foot there; the goldfinch goes with the trees); the other nine birds I have never counted in any form. The extraction for this sheet has been run (`extract3.py`); it prints numbers of rows and checklists only, and I checked that its checklists and its cardinal are those of the sequel. One search of mine, weeks ago, on blue jays and acorns; none on fruit crops by odd and even years.

**The count, fixed now.** As in the sequel: the main box, winters 1994 to 2023, checklists with a snow entry and an effort entry, least squares with a level for every site, the snow class, the effort class and the half-days held (the fit called M2), by `../fit2.py` from the new extraction. For each bird: **E**, the number of the 26 winters from 1997 to 2022 that stand on the even foot in the fit of December to February together; and **K**, the part that kept its foot in early winter: the mean, over November, December and January each fitted alone, of half the sum of the step of 1997 to 2007 and the step of 2012 to 2022, in checklists out of 100. The birds: American robin, northern mockingbird, eastern bluebird, cedar waxwing (the four fruit birds proper); northern flicker, Carolina wren, yellow-rumped warbler, hermit thrush, pileated woodpecker; and as controls the house sparrow, the downy woodpecker and the American goldfinch. The cardinal is fitted again as a check on the programs (its E must be 26).

**How the lines are priced.** By this evening's lesson: lines that hang on one fresh idea of mine fall together, so the idea is priced once (line 1) and no line that needs it is raised. The two control lines are plain lines about counts above 0.7 and are written 0.85. Lines 5 and 6 are the sign of a number with nothing measured near it: a coin, moved a little.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The idea: of the four fruit birds proper, three or more have K above zero; reason: a coin gives it 31 times in 100; if fruit is the cause, perhaps 80; I give the cause one chance in four | 0.43 | no | 2 of the four: american robin -0.54, northern mockingbird +0.14, eastern bluebird +0.13, cedar waxwing -0.25 |
| 2 | Mockingbird: E is 18 or more; reason: a coin gives it 4 times in 100; the mockingbird is the fruit bird that stays the winter | 0.2 | yes | E = 19 |
| 3 | Robin: E is 18 or more | 0.15 | no | E = 12 |
| 4 | Bluebird: E is 18 or more | 0.15 | no | E = 17 |
| 5 | Flicker: K is above zero | 0.55 | yes | K = +0.36 |
| 6 | Carolina wren: K is above zero; reason: a southern bird like the three, but no fruit-eater; I cannot say which way | 0.5 | yes | K = +0.99 |
| 7 | House sparrow: E is from 9 to 17, no foot; reason: none in the page's count; a coin gives it 92 times in 100 | 0.8 → 0.85 | yes | E = 13 |
| 8 | Goldfinch: its step over December to February is above zero for 1997 to 2007 and below zero for 2012 to 2022; reason: the page has it going with the trees | 0.7 → 0.85 | yes | steps +2.42 and -2.87 |
| 9 | One or more of the nine birds never counted before has E of 20 or more; reason: a coin gives one bird that 5 times in 1,000 | 0.3 | yes | the largest E of the nine: 20 (northern flicker) |

**How it is scored.** By `score_fruit.py`, by the letter, from the summaries of four fits (December to February together; November, December and January alone). If the cardinal's E is not 26 the programs are at fault and nothing is scored.

**What this cannot settle.** A fruit-eater on the even foot would fit the hunch and would not show that fruit is the cause; I have no count of fruit. Few of these birds come to feeders often, so their winters are measured poorly.

**Scored by `score_fruit.py` (written before the fits were run; the sheet checked against its sealed fingerprint; the cardinal's E is 26).** 6 of 9 came; mean squared error 0.206 (saying one half always gives 0.250).

| bird | on checklists in 100 | E | step 1997 to 2007 | step 2012 to 2022 | K |
|---|---|---|---|---|---|
| northern cardinal | 71.1 | 26 | +1.58 | +2.49 | +2.70 |
| american robin | 7.2 | 12 | +0.39 | -2.25 | -0.54 |
| northern mockingbird | 2.4 | 19 | +0.21 | +0.22 | +0.14 |
| eastern bluebird | 4.1 | 17 | +0.02 | +0.15 | +0.13 |
| cedar waxwing | 0.9 | 9 | +0.11 | -0.35 | -0.25 |
| northern flicker | 5.8 | 20 | -0.07 | +0.59 | +0.36 |
| carolina wren | 16.1 | 19 | +1.20 | +1.60 | +0.99 |
| yellow-rumped warbler | 0.2 | 8 | -0.01 | -0.05 | -0.06 |
| hermit thrush | 0.1 | 14 | +0.05 | -0.01 | -0.01 |
| pileated woodpecker | 4.5 | 17 | -0.18 | +0.37 | +0.19 |
| downy woodpecker | 76.3 | 13 | -0.51 | +1.45 | +0.58 |
| house sparrow | 47.1 | 13 | -0.32 | +0.39 | +0.02 |
| american goldfinch | 63.0 | 12 | +2.42 | -2.87 | +0.41 |
