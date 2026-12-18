# The journal's own results beside Auwers's "observed" column: reading

Written 04:05 UTC, 17 December 2026. A look after the page was staged; my checker has not read it. Sheet `sheet.md` (fingerprinted 2026-12-17T04:00:18Z,
before the list was made); outputs `out/own.out` (the list, from the machine text) and `out/own2.out` (what hangs on three rows).

## In short
I had seen, on one page of the journal, results for 14 and 18 April 1726 that looked interchanged in Auwers's table, and thought I
had found a slip of his. I had not. His column is his own reduction of the screw readings. It agrees with the result the journal
itself states to within 0.15 second in 56 of the 67 nights of gamma Draconis for which the machine-read text gives one; where it
parts from it by more, he has reckoned afresh from the readings, and on the two April nights the journal's own arithmetic goes
against its own readings. One thing did come of it: for 7 September 1726 the journal's result is his observed figure, so the slip
in that row of his table is in the difference, which went into his equation and his sums. My page and my reading had it the other
way round, following my checker.

## The lines
| line | chance | asked | got | |
|---|---|---|---|---|
| O1 | 0.50 | at most two nights besides 14 and 18 April differ by more than 0.15 (scan-cleared slips of the machine text not counted) | four, read on the scan: 5 February, 9 June, 23 and 27 September 1727; a fifth by the machine text only (2 July 1726, 0.16) | FAILED |
| O2 | 0.60 | for 7 September 1726 the journal has 16.7 or 16.6 north | "Hence star 16",8 north" (scan, Rigaud p. 178) | FAILED |
| O3 | 0.55 | with the journal's two April results, his correction rises by 0.010 to 0.030 | +0.0214 | held |
| O4 | 0.50 | and today's constant, the screw by Hipparcos, is 20.40 to 20.42 | 20.409 | held; one forecast with O3 |
The thing I priced at 0.25 as able to sink it (that he reduced from the readings, not from the stated results) is what happened,
in part: it is why O1 failed.

## What the list shows (`out/own.out`; the machine text, with the rows that differ read on the scan)
- 92 nights of gamma Draconis; a stated result found for 67 (the patterns I searched for: "Hence the star ... south/north", "by
  which this star is now south of the mark", "then the star was ..."); none found for 25.
- 56 of the 67 agree with his figure within 0.15 (the journal's less his: middle value -0.02; from -0.13 to +0.11). His second
  decimal is his own: the journal gives tenths.
- Eleven differ by more. Three are my parser's doing or the machine's: 6 April 1726 (the result is "19",1", garbled in the machine
  text), 3 July 1726 (a "south" for a north, in an entry of Bradley's with a "suppose": not read on the scan), 26 December 1726
  (the result found is 35 Camelopardi's). One is the machine's misreading: 28 September 1726 is "Hence star 16",3 north" on the
  scan (p. 180), which is his -16.24. One is small and unread: 2 July 1726, 8.8 north for his -8.64 (a night he left out).
- Six are real, read on the scan:
  - **14 April 1726** (p. 156-157): the plumb line's index 1,4 before and 0,9 after ("1,1 Medium of both"); "it passed well
    bisected, and then I found I had turned the graduated screw near one whole revolution, and the index stood at 0,7"; and then
    "0,4 which added to 17,0 / 17,4 by which this star appears now south of the mark". A turn of "near one whole revolution" that
    ends at 0,7 from 1,1 is 0,4 SHORT of a revolution: 16,6. Auwers has 16.54. The journal's "added" looks like a slip of its
    arithmetic.
  - **18 April 1726** (p. 157): "index stood at 1,0"; the plumb line afterwards "at 0,5 deducted from 1,0 leaves 0,5 which deducted
    from 17,0 leaves 16,5". By the two indexes the star was a revolution and 0,5 from the mark (17,5), unless less than a whole turn
    had been made, which the entry does not say. Auwers has 17.47, gives the night a quarter weight and marks it "hasty" (the
    journal: "I made the following observation hastily and in a hurry"). The journal's own 16,5 would leave +0.4 against his
    reckoning, like its neighbours, where his 17.47 leaves +1.37. Which is right the print cannot tell.
  - **5 February 1727** (p. 185): "Suppose the mean 13",8, then the star was 17",4 south. But this is a doubtful observation, I guess
    the 17",4 should be more." Auwers has 18.73, "only estimated", a quarter weight.
  - **9 June 1727** (p. 189): "mean 12",8 ... bisected at cross, 14",4. Hence star 1",6 south." Auwers has 2.06.
  - **23 September 1727** (p. 192): index 6,9 at the cross; the plumb line 7,8 to 6,8 before and 6,5, 6,6 after; "Suppose 7",0 index
    at transit, then the star is 17",1 north." Auwers has -16.78 (the mean of the readings just before and after gives that).
  - **27 September 1727** (p. 192): "mean 5",5 ... at cross doubtfully it was 6",2. Hence the star is 16",3 north. A doubtful
    observation in all respects". Auwers has -16.06, a quarter weight.
- So in 1726 his column is the journal's results but for the two April nights; in 1727, where the observers "suppose" a mean, he
  takes his own.

## What hangs on it (`out/own2.out`)
- If the journal's stated results for 14 and 18 April stood in place of his: his own correction would be +0.0214 greater and
  today's constant 20.409 for 20.388. But for the 14th, which carries nearly all of that (it has full weight), the journal's own
  words are with him. I change nothing.
- **7 September 1726.** His table has observed -16.77, reckoned -17.73, and for the difference 1.06, which is 0.96. The journal
  (p. 178): "Med. 5",8 ... index 6",0. Hence star 16",8 north", which at his value of the screw is 16.77. So the observed figure is
  right; the reckoned column runs smoothly through -17.73 (the checker's check, report 121); the slip is the difference. His
  equation has 1.05 (the difference less a hundredth for the star's own motion), and his sums used it: with 0.95 his correction
  would be +0.0025 greater (-0.0137 for -0.0161) and his final figure 20.388 for 20.385. Today's reckoning does not use the
  difference. **My reading and the draft page said the observed figure was the odd one (-16.67 wanted), following the checker's
  report 121 (finding 10); that was wrong, and my "0.0025 less in today's constant" with it.** The size is the same by chance of
  the arithmetic; the sign and the place are not.

## What it does not show
- The 25 nights with no stated result found, and the 56 that agree, are from the machine text only.
- Whether Rigaud's print follows the manuscript in these figures.
- The other stars.
