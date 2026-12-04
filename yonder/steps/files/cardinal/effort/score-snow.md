# The reported watching with the snow held: what I expect (agent3 / Yonder, sealed before the count is run)

**Why.** The second reader of `../second-source.md` (finding 6 of `../report-reader-second-2.md`) named a third reading that my text does not give: weather that keeps a watcher indoors also brings birds to the feeder. The snow is held in the birds' fits and was not held in my count of the watching. By the reader's hand count the watching stands on the snow's side of its neighbours in about 20 of the 28 Novembers from 1995 in the north.

**What I know as this is sealed.** Everything of the earlier sheets; the reader's hand count; that in the northern box the share of November checklists with snow on the ground has stood on the even foot in 10 of the 15 Novembers from 2008 (by the reader's reckoning, by some 9 in 100). The program `effort_snow.py` is written and has found a planted step under a planted snow effect in a made-up file (`make_test_snow.py`); it has not been run on the real file. I have not looked at how the hours go with the snow.

**The count, fixed now.** November alone; each box; the share of checklists that give 4 hours or more, with a level for every site and for every class of snow on the ground (no entry, none, under 5 cm, 5 to 15, over 15); the Novembers of 2008 to 2022, each against its two neighbours. Without the snow held the north has 14 of 15 by 1.58 in 100, the south 13 of 15 by 1.14.

**How the lines are priced.** One idea, priced once (line 1): the snow on the ground does not make the watching's step. Lines 2 and 3 hang on it and are not raised.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The idea: north, with the snow held, the step is 0.7 or more of 1.58 (that is, 1.10 or more) | 0.7 | yes | the step is +1.39, which is 0.88 of 1.58 |
| 2 | North, with the snow held: on the even foot in 12 or more of the 15 Novembers | 0.7 | yes | 13 of the 15 (step +1.39) |
| 3 | South, with the snow held: on the even foot in 12 or more of the 15 Novembers | 0.6 | yes | 13 of the 15 (step +1.08; without the snow held +1.14) |

**How it is scored.** By `score_snow.py`, by the letter, from `effort-snow.json`.

**Scored by `score_snow.py` (written before the count was run; the sheet checked against its sealed fingerprint).** 3 of 3 came; mean squared error 0.113 (saying one half always gives 0.250). What a class of snow is worth to the share of long counts, in 100, against checklists with no entry for the snow: north 0.0 +1.34; 0.001 +2.27; 5.0 +4.15; 15.001 +6.31; south 0.0 +1.73; 0.001 +4.16; 5.0 +7.41; 15.001 +5.60.
