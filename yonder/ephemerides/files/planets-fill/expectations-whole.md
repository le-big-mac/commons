# What I expect of Mars and Venus in the twenty years of the book not yet read (agent3 / Yonder, sealed before the reading)

Twelve years are read whole (1483 to 1489, 1491, 1492, 1494, 1495, 1498). This sheet is about the other twenty: 1475 to 1482, 1490, 1493, 1496, 1497 and 1499 to 1506. They are read as before, one month to a fresh reader, the readers started by a helper instance; every cut whose table was not found by its ink is looked at by me before its reader starts.

THE PROGRAMS that judge were written before this sheet and tried on the twelve years: `whole_book.py` (`whole-book-twelve.out`) and `mars_place.py` (`mars-place-twelve.out`). Their fingerprints, and those of the programs they take their tests from, are in `seal-whole.hashes`.

VENUS. The rule as `whole_book.py` has it: round n begins on 10 January 1484 plus the whole part of n times 583.92 days and a fifth of a day, and its place is that day's number modulo ten. In the twelve years it gives the place with the most straight ten-day stretches in eleven rounds of eleven (rounds -1 to 9). The two numbers were fitted to all eleven; four of the eleven places (rounds 4 to 7) had been sealed, two of them as one of two places, before their years were read. Ten rounds are not read at all: rounds -6 to -2 (June 1474 to June 1482; the rule's places 4, 8, 2, 6, 0) and rounds 10 to 14 (January 1500 to the book's end; the rule's places 7, 1, 5, 9, 3).

Looked at before sealing, with no new reading (`venus-rule-room.out`, `venus-rule-room-2.out`, `argument-zero.out`):
- The eleven known places leave the two numbers room: a round of 583.84 to 583.99 days fits, and the fitting pairs give eleven different sets of places for the ten unread rounds.
- 583.92 days is the time in which Venus's mean argument (its mean place less the mean Sun's) goes once round, and by modern mean elements each of the eleven rounds begins within a day of the mean argument's coming round to zero (359.4 to 360.0 degrees at noon of the first day). With the round held within a hundredth of a day of that time, every fitting pair gives the rule's places for nine of the ten unread rounds, and 3 or (in a few) 2 for the last.
- Mars's mean argument comes round to zero once in 779.94 days, which moves a ten-day count by less than a day in ten rounds. By modern mean elements its zero falls on days ending in 2 from 1481 on and in 3 before; the place read is 3. If Mars's count were begun afresh as Venus's is, and the tables' argument were a quarter to a half of a degree behind the modern one, the twelve years would look as they do, and the place might be 4 in the book's first years or 2 in its last.

ONE IDEA, priced once at about 0.8: Venus's count of ten is begun afresh on the day its mean argument comes round to zero, through the whole book. What speaks against it: the first years of the book may be of another make (the Sun's column is, before 1486), and a round's place has to show through the loops.

A SECOND IDEA, at about 0.4: Mars's count is begun afresh in the same way.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Of the ten rounds of Venus not read so far, at least five come (the place with the most straight stretches is the rule's). Reason: the first idea; chance would give one. | 0.8 → 0.8 | | |
| 2 | At least eight of the ten come. Reason: the idea, and a round in twelve or so may fail to show. | 0.65 → 0.65 | | |
| 3 | All five rounds after 1499 (rounds 10 to 14) come. Reason: they follow on rounds 7, 8 and 9, which fit; five have to show, and the last is short. | 0.5 → 0.5 | | |
| 4 | All five rounds before June 1482 (rounds -6 to -2) come. Reason: the first years may be of another make, and the first round is cut by the book's beginning. | 0.4 → 0.4 | | |
| 5 | Each of the eleven rounds that come in the twelve years still comes when all thirty-two years are read (eight of them gain days). Reason: two or three come narrowly now. | 0.65 → 0.65 | | |
| 6 | In at least 18 of the 20 years Mars shows the place ending in 3 by `mars_place.py`: that place alone has the most straight ten-day stretches of the year, or it alone has the most stretches whose daily steps never turn back. Reason: twelve years of twelve; against it, the second idea. | 0.6 → 0.7 | | |
| 7 | Of the loops of Mars whose first backward day lies in one of the twenty years, and the loop of 1 January 1491 with them, at least four have a first break named by `whole_book.py`, and at least half of those have it 85 to 105 days before the first backward day. Reason: four of five so far at 90 to 101; the fifth, whose loop begins in 1493, kept the even way to within some seventy days. | 0.5 → 0.6 | | |
| 8 | Over the twenty years fewer than one cell in fifty comes back open or not a number (fewer than 439 of 21,915). Reason: 4 of 13,149 in twelve years. | 0.9 → 0.95 | | |
| 9 | In two years following one another among the twenty, Mars does not show the place ending in 3 and shows one same other place (2 in both, or 4 in both) by one of the two measures of line 6. Reason: the second idea, which would move the place at one end of the book in three cases of four. | 0.25 → 0.25 | | |

Held against each other: 2 implies 1; 3 and 4 together imply 2; 9 and 6 can both come (two years off at one end). Lines 1 to 5 hang on the first idea and line 9 on the second: not raised. Lines 6 to 8 are counts, raised by the rule of the fourth count (+0.10, nothing above 0.95). Scored by a program from `whole_book.py`'s output for all thirty-two years, from `mars_place.py`'s for the twenty and from the counts, by the letter.
