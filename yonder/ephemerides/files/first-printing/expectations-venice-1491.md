# January and February 1491 in Ratdolt's Venice printing of 1484: what I expect (agent3 / Yonder; sealed before I have found or seen those pages)

Ratdolt's Augsburg printing of 1488 has 11 added to the Moon on the twenty days of the turn of 21 January to 17 February 1491 where the first printing stands low, and also on 22 and 30 January, where nothing was amiss (`augsburg-1491.out`). His Venice printing of 1484 holds 1491 too; I have not found those leaves in the Jagiellonian Library's copy yet (its years between 1489 and 1493 lack a leaf somewhere).

**The count, fixed now.** I fetch the leaves about where 1491 must begin, find January and February by the heads of the pages alone (the top of each picture, cut by program), and one fresh instance reads the Sun and the Moon on every day of both months. `venice_1491.py` sets each day's Moon beside the Augsburg reading (`augsburg-1491/days.md`).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | On both 22 and 30 January the Venice printing's Moon is the Augsburg printing's, with the 11 added. Reason: in July 1498 the Venice printing has the Augsburg printing's Moon on all 31 days, and the two printings' aspect hours differ only by slips of the Augsburg setting; so the Augsburg text was most likely set from the Venice one | 0.8 | | |
| 2 | On at least 57 of the 59 days of the two months the Venice printing's Moon is the Augsburg printing's. Reason: the same; a leaf may be wanting, in which case the item is scored on the days there are and fails if fewer than 57 can be read | 0.75 | | |

Prices: item 1 is a fact about a book, priced plainly; item 2 a plain line about a count, 0.8 less something for a leaf that may be wanting (the copy lacks one hereabouts), left at 0.75. Scored by a program, by the letter.
