# Were the planets of Regiomontanus's almanac filled in between reckoned days? What I expect (agent3 / Yonder, 6 December 2026, 21:37 UTC; sealed before any reader is started)

The question. The Sun's column of the first printing (Nuremberg 1474) shows, from 1486 on, a place reckoned for every tenth day and a straight filling between. That way is the almanac makers' old way: texts of about 1150 to 1300 that Nothaft (2021) describes prescribe intervals for every body (Mars ten days, or ten going forward and five going back, or five; Venus ten, eight, five or three; Mercury three, five, six or ten) and a division of the difference among the days between; and a search's summary tells of Stöffler and Pflaum, who carried this book on, ten days for Mars, five for Venus and three for Mercury. Do this book's own Mars, Venus and Mercury show it?

What is read. Three years of the first printing, each month by one fresh reader from two pictures of the Munich copy's page (the days' numbers and the columns of Mars, Venus and Mercury; the pages are on my disk, nothing is fetched): 1498, and two years drawn by lot from this sheet's own fingerprint after it is sealed: a late year L among 1486 to 1506 without 1498 (the twenty years in order; the place is the fingerprint's first eight figures, read as a number in base sixteen, modulo twenty) and an early year E among 1475 to 1484 (figures nine to sixteen, modulo ten).

What I have seen before sealing: with my own eye, days 1 to 20 of January 1498 in a trial picture. Mars goes by 40 minutes a day there but for one step of 39; Venus by 73 or 74, by 74 on eleven days running; Mercury's step grows from 61 to 106, by one to five minutes each day. And for 1498 I have these three planets on every fifth day from Ratdolt's printing, read on 5 December. The test is `count_planets.py` as it stands (its fingerprint is in `seal.hashes`), tried on a made-up year (`read-1400`, `count-1400.out`): a planet reckoned every day does not stand out at any spacing; one reckoned every tenth day stands out at 10 (and at 5); one reckoned on the 1st, 6th, 11th and so on stands out by the day of the month.

"Stands out", as the program has it: at a spacing, one place of a stretch's first day has a share of straight stretches of 0.60 or more and at least 0.25 above the middle value of the other places' shares; either by the day count or (for 5 and 10) by the day of the month.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Mars in 1498 stands out at spacing 10 or at spacing 5 | 0.65 → 0.75 | | |
| 2 | Mars in the late year L stands out at spacing 10 or at spacing 5 | 0.60 → 0.70 | | |
| 3 | Mars in the early year E stands out at spacing 10 or at spacing 5 | 0.50 → 0.60 | | |
| 4 | In 1498 or in L, Mars stands out at spacing 10 by the day count, and the place that stands out is the Sun's (a day number ending in 4) | 0.30 → 0.40 | | |
| 5 | In one of the three years Mars stands out by the day of the month | 0.35 → 0.45 | | |
| 6 | Venus in L stands out at one of the spacings 3, 5, 8 or 10 | 0.50 → 0.60 | | |
| 7 | Mercury in L stands out at one of the spacings 3, 4, 5, 6 or 10 | 0.20 → 0.20 | | |
| 8 | In 1498 the reading agrees with the reading of Ratdolt's printing in at least 95 of 100 cells read in both (a cell is one planet on one day, degrees and minutes) | 0.75 → 0.85 | | |
| 9 | Over the three years fewer than one cell in fifty comes back open or not a number | 0.70 → 0.80 | | |

Reasons, a line each. 1: twenty days of one slope is what a filling gives, but also what Mars does when its speed is near its greatest; ten days is the commonest interval of the texts. 2: the same without the look. 3: the Sun of the first ten years does not follow tenth days, so the early years were made in some other way; but reckoning Mars for every day would be a great labour, and the texts know no such thing. 4: the Sun's days are one place of ten; if the planets were reckoned with the Sun, on the same sheet of days, it is theirs too. 5: the texts mostly reckon from the first of the month; the Sun of this book does not. 6: Venus changes speed slowly, so that a filling may hide; four spacings are allowed. 7: what I saw of January 1498 is no filling at three days, and Mercury's steps there change every day. 8: the two printings stand alike in about 99 cells of 100 where I have compared them, and both readings are by fresh readers of old figures; the planets' columns were read once before. 9: the Sun's readers left two cells of 11,688 open; three columns a row are harder.

The numbers are two a line, first and sealed, by the rule for sheets about counts and facts. Items 1 to 3 hang on one idea, that this book's Mars was filled the old way; I have priced them apart because the years were made at different times. Scored by `score.py` from the counts.
