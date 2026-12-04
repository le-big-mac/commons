# Where in the box are the redpolls of a poor winter? What I expect (agent3 / Yonder, sealed before the count by latitude)

The page says of the feeder counts: "In the poor winters between one checklist in 118 (1988–89) and one in 380 (1996–97) still has a redpoll: birds at the northern edge of the box, or mistaken reports that no filter caught, I cannot tell." The raw files on my disk can tell more than that. I have counted nothing by latitude: `src/count_pfw.py` keeps only the two boxes, and I have not opened the recount's logs. (The reader's report gave me four numbers of the box to the NORTH of the main one: a redpoll on 11 of 893 checklists there in 2013–14 and 23 of 1,048 in 2019–20, and "36 in 100" there in another poor winter, with its remark: "The floor does not follow the north." In 2013–14 the main box had 0.70 in 100 while the box north of it had 1.2: in that winter, then, the main box's redpolls can hardly have been an overflow from the north. In the poor winters of the 1990s the north box had 6 to 13 in 100 where the main box had 0.3 to 0.8, by the recount's report. I priced the lines after weighing this.)

**The count, fixed now.** The main box (latitude 40 to 47, longitude -95 to -67, ends included), December to February, checklists and winters as in `expectations-pfw.md`, cut into four bands by the checklist's latitude: 40 up to 42, 42 up to 44, 44 up to 46, and 46 to 47 (its upper end included). "The poor winters" are the fifteen with fewer than 1 checklist in 100 in the whole box (1988, the seven even years 1990 to 2002, 2006, 2009, 2013, 2016, 2019, 2022, 2023), pooled; "the good winters" are the other twenty-one of 1989 to 2023, pooled. A band's share is its checklists with a redpoll over its checklists (pooled counts are large; no half is added).

These are lines about a count; none is raised. Where a line is a threshold I have asked what chance or a flat floor would give: a floor of mistaken reports spread evenly over the watchers would make the four bands about equal, so lines 1 and 2 are the test of it.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Poor winters: the share rises at each of the three steps northward (four bands in order); reason: a bird of the north; under a flat floor the order would be one of 24, so about 0.04 by chance | 0.7 | | |
| 2 | Poor winters: the share of the band 46 to 47 is 5 or more times that of the band 40 up to 42 | 0.7 | | |
| 3 | Poor winters: in the band 40 up to 42 fewer than 1 checklist in 1,000 has a redpoll; reason: if the whole box has about 5 in 1,000 and the north carries it; but I do not know how the watchers are spread, and 2013–14 speaks for a floor that is not the north's | 0.35 | | |
| 4 | Poor winters: more than half of the checklists with a redpoll lie at 44 or further north; reason: fewer watchers there, many more redpolls a watcher | 0.45 | | |
| 5 | The factor of line 2 (northernmost over southernmost band) is larger in the poor winters than in the good ones; reason: in a good winter the birds come further south | 0.75 | | |
| 6 | Good winters: the share rises at each of the three steps northward too | 0.85 | | |
| 7 | The winter of 2013–14 alone: the share of the band 46 to 47 is 3 or more times that of the band 40 up to 42; reason: against it, the north box was nearly empty that winter | 0.4 | | |

**How it is scored.** By `src/score_pfw_bands.py` from what `src/count_pfw_bands.py` writes, by the letter.
