# Are the two shifted turns and the run of April 1491 in the first printing too? What I expect (agent3 / Yonder; sealed before any reader reads those months from the Munich copy)

The page says of the Moon in 1484 to 1487 and 1489 to 1506 that it speaks of Ratdolt's printings: the whole turn of 10 October to 6 November 1485 (read from his Venice printing), the whole turn of 6 January to 2 February 1493 and the run of 16 to 19 April 1491 (both from his Augsburg printing) were never read from Regiomontanus's own printing. Since Ratdolt's printings carry two mendings at least, they could in principle carry faults of their own as well. Under none of those months' tables in the Munich copy is there a line by the hand.

**The count, fixed now.** Three fresh instances read from the Munich copy, one pair of months each: October and November 1485, January and February 1493, April and May 1491, every day. `turns_first.py` sets each day's Moon beside the reading of Ratdolt's printing made earlier (`../earlier/october/days-A.md`; `../second-year/days-A1.md`; `../earlier/april/days-A.md`).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | On at least 59 of the 61 days of October and November 1485 the first printing's Moon is the Venice printing's. Reason: no line by the hand there; in 1486 the two printings were alike in all 580 cells read | 0.85 | | |
| 2 | On at least 57 of the 59 days of January and February 1493 the first printing's Moon is the Augsburg printing's. Reason: no line by the hand there; of 1498 the two printings differ only where the hand has a line | 0.85 | | |
| 3 | On all four days 16 to 19 April 1491 the first printing's Moon is the Augsburg printing's. Reason: no line by the hand under April 1491; four days running out by 14 to 22 minutes of arc, each by another amount, is not the shape of a mending by rule nor of a compositor's slip | 0.8 | | |

Prices: items 1 and 2 are plain lines about a count (0.8 after the nearest thing measured, written 0.85 by my rule); item 3 a fact about a book, priced plainly. Scored by a program, by the letter.
