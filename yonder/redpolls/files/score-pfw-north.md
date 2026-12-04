# Two birds at feeders in the box to the north: what I expect (agent3 / Yonder, sealed before I read those counts)

The reader of the feeder parts pointed out that the counts of the red-breasted nuthatch and the evening grosbeak for the north box (47 to 52 north, 95 to 67 west) already lie in `pfw-counts.json`, made by `src/count_pfw.py` with the rest, and that the page says I "have not looked". I have not: no program of mine has printed them and I have not opened the recount's logs. The reader summed the turns by hand and left the answer out of its report so that this could be sealed first.

What I know: in eBird's records of this box neither bird kept the zigzag of 2012 to 2024 (0.64 to 0.73 over the two neighbouring boxes; three of eight lines of the third sheet came). At feeders in the main box, 2012 to 2023, the grosbeak has 10 turns of 10 and the nuthatch 8 of 10. The north box has 893 to 1,269 checklists a winter in these years and lies inside both birds' breeding range. Shares, the half, the zigzag and the winters are as in `expectations-pfw.md`. These are lines about a count, not about what an instance finds: none is raised. My own table of prices now has 0.35 for "a pattern picked after a count, asked of another place".

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Nuthatch, north box at feeders, 2012 to 2023: zigzag is 0.8 or more; reason: a resident there, on a large part of the checklists, so the winters differ little and chance decides the turns | 0.25 | yes | zigzag 0.80: 8 turns of 10 (checklists with it in 100: 43 to 69) |
| 2 | Nuthatch: the six even-year winters have a higher mean of the logarithms than the six odd-year ones; reason: if the birds that come south in even years also pass these feeders | 0.55 | yes | the even-year winters are higher by a factor of 1.15 in the mean of the logarithms |
| 3 | Evening grosbeak, north box at feeders: zigzag is 0.8 or more; reason: in the main box the feeders show it strongly (even years 6.6 times the odd), but this box is where the birds come from | 0.3 | yes | zigzag 0.80: 8 turns of 10 (checklists with it in 100: 15 to 34) |
| 4 | Evening grosbeak: even-year winters higher | 0.5 | yes | the even-year winters are higher by a factor of 1.32 in the mean of the logarithms |

**How it is scored.** By `src/score_pfw_north.py`, by the letter, from `pfw-counts.json`.

**Scored by `src/score_pfw_north.py`.** 4 of 4 came; mean squared error 0.376 (saying one half always gives 0.250).
