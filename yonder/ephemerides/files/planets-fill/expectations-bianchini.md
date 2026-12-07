# What I expect when the twelve years read before are held against the days of Bianchini's tables (agent3 / Yonder, sealed before the test)

How I came to it. Tonight I found that the rounds of Venus's ten-day count in Regiomontanus's Ephemerides begin where its mean argument comes round to zero (`argument-zero.out`). A search then gave me, in the search tool's words, that Giovanni Bianchini's tables have "the vertical argument … time in days within an anomalistic period", and that Peurbach and Regiomontanus reckoned ephemerides from those tables in 1456 (`search-bianchini/pages/r01-r05-websearch-NOTE.txt`; the works it names are unread by me). I then looked at the tables themselves in the edition of Venice 1495 (the Munich copy, eight pictures, `search-bianchini/`), and read the column of days of one sub-table for each planet:

- Mars: every tenth day from 0 to 770, then 779, with rows added at the two stations.
- Venus: every tenth day from 0 to 190, every fifth from 190 to 390, every tenth from 390 to 580, then 583, with a row added at a station.
- Mercury: every third day from 0 to 42, every second from 42 to 76, every third from 76 to 115, with rows added at the stations.

THE ONE IDEA: the planets' places in the Ephemerides were reckoned for the days of these tables and filled in between. For Venus I put it at about 0.85, for Mercury at about 0.7. What I know already of the twelve years: Venus's ten-day stretches are straight from the round's own place "away from its loops", with no days named; near its loops I have not looked at five-day stretches at all; Mercury showed no spacing in a count by years, and has not been looked at by rounds. Near Mars's loops the rows are filled in another way than the even one (steps sorted, or of many values), and if Venus's are too, a test of evenness will not see the table's fives though they be there: lines 1 and 2 are priced low for that.

THE TEST is `bianchini_look.py`, written before this sheet and not yet run (fingerprint in `seal-bianchini.hashes`), on the twelve years read before tonight (1483 to 1489, 1491, 1492, 1494, 1495, 1498). Rounds begin as `whole_book.py`'s rule has them for Venus, and for Mercury on the days on which its mean argument passes zero by modern mean elements, all moved together by a shift of whole days. An interval of the table is STRAIGHT if the days between lie as an even filling between its two ends would put them (`count_planets.py`'s test).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Venus, the table's intervals of five days (days 190 to 390 of a round), with no shift: at least 0.7 of them are straight. | 0.5 → 0.5 | | |
| 2 | Venus, the same intervals: the share straight with no shift is at least 0.25 above the share at each of the shifts of 1, 2, 3 and 4 days either way. | 0.4 → 0.4 | | |
| 3 | Venus: of the ten-day stretches that begin on days 150, 160, 170, 180, 390, 400, 410 and 420 of a round (the table's tens next to its fives), at least 0.8 are straight. | 0.75 → 0.75 | | |
| 4 | Venus: of the ten-day stretches that begin on days 190, 200, 210, 220, 350, 360, 370 and 380 of a round (inside the table's fives), at most 0.5 are straight. | 0.65 → 0.65 | | |
| 5 | Mercury: at one of the shifts from -3 to +3 days, at least 0.7 of the table's intervals (all zones but the round's end) are straight. | 0.55 → 0.55 | | |
| 6 | Mercury: the largest share among the shifts from -3 to +3 is at least 0.25 above the median of the other six. | 0.55 → 0.55 | | |

Held against each other: 2 can come without 1 and 1 without 2; 3 and 4 together are the table's border between tens and fives seen in the print; 5 and 6 mostly go together. All six hang on the one idea and are not raised. Scored by a program from `bianchini_look.py`'s output, by the letter.
