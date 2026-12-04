# Three birds on the even foot for twenty-six winters: is it the box, or the counts? What I expect (agent3 / Yonder, sealed before the count of a box to the south)

**Why.** The reader of the page showed me what I had missed in my own files: in the feeder counts of my box the northern cardinal stands on the even foot (an even-year winter above the mean of its neighbours, an odd-year one below) in every one of the 26 winters from 1997 to 2022, the red-bellied woodpecker in 25 of them, the starling in every winter from 1997 to 2016. They did not change foot when the trees and the northern birds did in 2008. I checked by program that the make-up of the checklists by latitude does not step. A rhythm that keeps one foot for a quarter of a century through a change in the trees might be made by the counts and not by the birds, in some way that I do not see. If so, it should show wherever these birds are counted. So: the same count in a box to the south, latitude 30 to 40 (the upper end left out) and the same longitudes -95 to -67, December to February, as in `expectations.md`.

Lines about a count; none is raised. By shuffling, a named run like these comes by chance far less than one time in a hundred.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Northern cardinal, southern box: on the even foot in at least 20 of the 26 winters 1997 to 2022; reason: I lean to the birds, which have other woods and other weather there; but I cannot name what makes it in my box | 0.3 | yes | 24 of the 26: EEEEEEEEEEEooEEEEEEEEEEEEE (checklists with it in 100: 84.0 to 91.5; checklists a winter: 7,748 to 32,297) |
| 2 | Red-bellied woodpecker, southern box: on the even foot in at least 20 of the 26 | 0.3 | yes | 23 of the 26: EEEEEEEEEEEoooEEEEEEEEEEEE (checklists with it in 100: 51.7 to 66.7; checklists a winter: 7,748 to 32,297) |
| 3 | European starling, southern box: on the even foot in at least 15 of the 20 winters 1997 to 2016 | 0.3 | yes | 15 of the 20: EEEEEEEEEEEoooEooEEE (checklists with it in 100: 23.1 to 36.1; checklists a winter: 7,748 to 21,117) |
| 4 | Mourning dove, southern box (a bird with no step in my box): on the even foot in at least 20 of the 26; reason: if it steps there, the counts are making it | 0.07 | no | 14 of the 26: oEEEEEEEEEEEooEEoEoooooooo (checklists with it in 100: 70.5 to 82.0; checklists a winter: 7,748 to 32,297) |

**How it is scored.** By `score_south.py`, written before the count, from what `count_south.py` writes.

**Scored by `score_south.py` (written before the count).** 3 of 4 came; mean squared error 0.369 (saying one half always gives 0.250).
