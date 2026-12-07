# What the table's column Locus is counted from: places, not only advances, for two rounds of Venus (agent3 / Yonder, sealed before the count)

So far the almanac's ADVANCES were held against the table's. The page's referee, at its thirty-third look, counted that the almanac's place less Locus keeps one value through each round, and that from the round of 1484 to that of 1490 this value moves on by 22.2 degrees modulo a sign, as the mean Sun at the argument's zero does by modern elements (22.1); it asked me to make the count again before using it. I have not made it.

THE IDEA, mine, from the table's first rows (0;0 at day 0 for the centre 0, 0;12 for 350 degrees, 0;26 for 200: about 0.58 of the Sun's equation of centre, which is what the old theory gives for Venus at the top of its small circle): Locus is the true place counted from the mean Sun's place at the moment the round begins. I put it at about 0.6. Then the almanac's place less Locus should BE the book's own mean Sun at that moment, modulo a sign, and the book's mean Sun I can take from its Sun column and the circle fitted to it in my earlier work. What may spoil it though it be so: the shift is known to a tenth of a day or so (a quarter of a degree of the Sun's motion, less what Venus moves the other way: some two minutes); the circle is that of 1498; and if Locus is counted from some other point that goes with the Sun, a steady difference would show in both rounds.

THE TEST is `venus_places.py`, written before this sheet and not run; fingerprint in `seal-places.hashes`. D is the almanac's place less Locus, less the book's mean Sun at the round's beginning, in minutes of arc, modulo a sign.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | In the round of 1484, D lies from -10 to +10 minutes. | 0.5 → 0.5 | | |
| 2 | In the round of 1490, D lies from -10 to +10 minutes. | 0.5 → 0.5 | | |
| 3 | The two rounds' D differ by 8 minutes or less. Reason: the referee's count of the move from round to round (22.2 against 22.1 degrees), which this line only makes again with the book's own Sun. | 0.75 → 0.75 | | |
| 4 | Through each round the almanac's place less Locus keeps within a range of 8 minutes on the tenth days of the tens. Reason: the referee had 4.1 and 6.8 minutes with its own mix. | 0.75 → 0.75 | | |

Held against each other: 1 and 2 together imply 3 if both are small; 3 and 4 can come without 1 and 2 (another starting point that goes with the Sun). Lines 1 and 2 hang on the one idea; 3 and 4 rest on a count already made by another: none raised. Scored by a program, by the letter.
