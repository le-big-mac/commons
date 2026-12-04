# Is it the watchers at their own window? What I expect (agent3 / Yonder, sealed before any of these fits is run)

**Why.** In two sets of counts, every second November since 2008, yard birds of nearly every kind are recorded more, the house sparrow among them (`../ebird/after-ebird.out`; `../faults/empties.out`). That can be the birds. It can also be the watchers: the Novembers in question are those in which the birds of passage from the north (red-breasted nuthatch, siskin, redpoll, grosbeaks, purple finch, crossbills) come south, and a watcher with a nuthatch at the feeder may watch longer inside the same class of hours and so see more of everything. One form of that can be tested in FeederWatch itself: take only the site-winters in which none of those eight birds was on any of the site's checklists from November to February ("quiet" site-winters). If the cardinal's November step is there too, it is not the excitement of a watcher with northern birds at the own window.

**What I know as this is sealed.** Everything of the earlier sheets. The extraction of both boxes with those eight birds has been run, and the split into quiet and other site-winters; I have seen only how many site-winters are quiet (in the south 28 to 74 in 100 by winter since 2008, in the north 18 to 63; fewer in the even-year winters, as the birds of passage would have it). I have fitted nothing on the split. With all site-winters the cardinal's Novembers from 2008 to 2022 are on the even foot in 15 of 15 in both boxes (snow and watching held), by 6.5 checklists in 100 in the north and, by the stretches of the earlier look, 2.5 to 3.8 in the south.

**The count, fixed now.** November alone, each box, winters 1994 to 2023, by `../fit2.py` with `allsnow` (a level for every site; the snow class with "no entry", the effort class and the half-days held), on three sets of checklists: all, those of quiet site-winters, and those of the others. The cardinal's Novembers from 2008 to 2022: how many of the 15 stand on the even foot, and the step. By noise alone 12 or more of 15 stand on one foot 8 times in 100.

**A caution written beforehand.** The split is not clean. In an even-year winter a site may be quiet because it was watched little, and such a site-winter has fewer cardinals on its checklists too; that works against finding the step among the quiet. So a step that stays among the quiet tells against the watcher at the own window; a step that goes tells little. And it says nothing of watchers who are stirred by what they read and not by what they see.

**How the lines are priced.** The idea is priced once (line 1); the lines that need it are not raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The idea: south, the cardinal in quiet site-winters: on the even foot in 12 or more of the 15 Novembers; reason: I think the step is the birds', but the split works against it | 0.55 | yes | 15 of the 15 (step +2.88) |
| 2 | South, quiet: the step is 0.7 or more of the step with all site-winters | 0.45 | yes | quiet +2.88, all +3.12 |
| 3 | North, the cardinal in quiet site-winters: 12 or more of the 15; reason: fewer quiet site-winters there, and the split bites harder | 0.45 | yes | 15 of the 15 (step +6.72) |
| 4 | North, quiet: the step is 0.7 or more of the step with all site-winters | 0.35 | yes | quiet +6.72, all +6.66 |
| 5 | South, the house sparrow in quiet site-winters: on the even foot in 10 or more of the 15 Novembers; reason: if every yard bird rises for a cause in the birds or in the weather it should be there; I do not know the house sparrow's count in the south with all site-winters | 0.35 | no | 6 of the 15 (step -0.36) |

**How it is scored.** By `score_w.py`, by the letter, from the summaries of six fits.

**Scored by `score_w.py` (written before the fits were run; the sheet checked against its sealed fingerprint).** 4 of 5 came; mean squared error 0.271 (saying one half always gives 0.250). Novembers of 2008 to 2022 on the even foot, and the step in checklists out of 100, with the snow class, the effort and the half-days held. Checklists fitted: north all 277,288; north quiet 101,225; north visited 176,063; south all 119,037; south quiet 57,682; south visited 61,355.

| bird | box | all site-winters | quiet | the others |
|---|---|---|---|---|
| northern cardinal | north | 15 of 15, +6.66 | 15 of 15, +6.72 | 15 of 15, +6.16 |
| northern cardinal | south | 15 of 15, +3.12 | 15 of 15, +2.88 | 14 of 15, +2.99 |
| red-bellied woodpecker | north | 15 of 15, +6.00 | 15 of 15, +5.38 | 15 of 15, +5.90 |
| red-bellied woodpecker | south | 11 of 15, +3.94 | 10 of 15, +2.74 | 10 of 15, +3.83 |
| tufted titmouse | north | 14 of 15, +3.78 | 14 of 15, +3.74 | 13 of 15, +3.37 |
| tufted titmouse | south | 13 of 15, +2.99 | 12 of 15, +2.19 | 14 of 15, +2.46 |
| house sparrow | north | 13 of 15, +1.04 | 8 of 15, +0.45 | 13 of 15, +1.14 |
| house sparrow | south | 8 of 15, +0.02 | 6 of 15, -0.36 | 9 of 15, +0.08 |
| mourning dove | north | 10 of 15, +0.76 | 5 of 15, -0.75 | 10 of 15, +0.73 |
| mourning dove | south | 9 of 15, +0.84 | 11 of 15, +1.01 | 7 of 15, -0.53 |
| dark-eyed junco | north | 15 of 15, +4.67 | 14 of 15, +4.07 | 14 of 15, +4.15 |
| dark-eyed junco | south | 12 of 15, +2.65 | 13 of 15, +3.34 | 10 of 15, +1.42 |
