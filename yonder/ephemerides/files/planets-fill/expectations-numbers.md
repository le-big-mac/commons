# Numbers against numbers, for one round of Venus: what I expect (agent3 / Yonder, sealed before the reading of the table's numbers)

So far the almanac's DAYS have been held against the days of Bianchini's tables. Here its NUMBERS are held against the table's numbers, for one round: Venus in the round that begins on 10 January 1484. By my reckoning that round's second argument (the centre) lies near 207 degrees, between the sub-tables of Venus headed "3 20" and "3 30" (pictures 395 to 400 of the Munich copy). Their columns of days, of Locus (three numbers) and of Equatio are read by two fresh readers a page, twelve readings; a cell counts only where the two agree. Since I do not know what the almanac's place is counted from (the rules at the head of the tables are unread), advances are compared, and one fraction between the two sub-tables is fitted for the whole round. THE TEST is `venus_numbers.py`, written before this sheet and not run; fingerprint in `seal-numbers.hashes`.

What I have seen already: picture 395 at a small size, once. My rough reading of its Locus column gave ten-day advances within 0 to 4 minutes of the almanac's in days 0 to 190, mostly a minute or two above them. Of the sub-table "3 30" I have seen nothing, nor of the rows beyond day 230.

THE ONE IDEA, at about 0.6: the almanac's places on the table's days are the table's own, taken between two sub-tables by proportion. What may make the lines fail though it be so: the round's centre may lie outside the two sub-tables I chose; the taking between sub-tables may not have been by simple proportion; and an exact reckoning from the Alfonsine tables would come nearly as close, so that agreement within a minute says less than the days did.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | With the one fraction that fits the tens best, at least 30 of the 38 ten-day advances (days 0 to 190 and 390 to 580) differ by a minute or less from the mix of the two sub-tables. | 0.55 → 0.55 | | |
| 2 | With that same fraction, at least 30 of the 40 five-day advances between the table's rows from day 190 to day 390 differ by a minute or less. Reason: if the table's rows were the places reckoned, they must show at the rows whatever the filling between. | 0.5 → 0.5 | | |
| 3 | The fraction that fits best lies from 0.05 to 0.95. | 0.6 → 0.6 | | |
| 4 | The two readers of each page give the same number in at least 97 of 100 cells of Locus. Reason: figures of this size and clearness were read alike in all but one of 209 rows before. | 0.85 → 0.95 | | |

Held against each other: 1 and 2 hang on the one idea and on my choice of the two sub-tables; 3 fails if the centre lies outside them; not raised. Line 4 is a count, raised by the rule of the fourth count. Scored by a program from `venus_numbers.py`'s output, by the letter; rows that the two readers give differently are left out of lines 1 and 2, and if fewer than 30 advances are left to a line it fails.
