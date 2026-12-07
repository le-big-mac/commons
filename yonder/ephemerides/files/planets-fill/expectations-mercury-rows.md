# Mercury against the days of Bianchini's table, with its rounds begun where the tables' own radices put them (agent3 / Yonder, sealed before the count)

Mercury is the one planet of the five for which the almanac has shown nothing of the tables' days. Its table goes by every third day of the round, and by every second in the middle (from day 42 to day 76); with the rounds begun by modern elements and moved by up to five days either way, no filling at those steps showed (`compare-bianchini-grid-2.out`). Today the other four planets' days came out as the tables' own radices give them, to the day. So the same is tried for Mercury: its table of radices (pictures 443 and 444 of the Munich copy) is being read by two readers; `radix_years_mercury.py` reckons each year's rounds from it; `mercury_rows.py` counts, for the rounds so begun and for the same moved by one and two days either way, how many of the table's three-day and two-day intervals are straight in the almanac's Mercury, which was read on every day of the thirty-two years. Fingerprints of the programs in `seal-mercury-rows.hashes`.

What I have seen: the lower left of the second page of the table of radices, to see that the cut is right (the radix of 1440 and the short table of rounds); not the count, and not the readers' reports.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Three-day intervals: the share that is straight at the best of the five shifts (-2 to +2) is above the middle one of the five shares by 0.10 or more. Reason: it would be so if Mercury was reckoned on the table's rows and filled between; but the earlier look within five days of the modern rounds found nothing, and that look should have covered the tables' days. | 0.2 → 0.2 | | |
| 2 | Line 1 comes, and the best shift is 0 or -1 (the tables' day, or the day before). Reason: as line 1, and then the radices would name the day. | 0.15 → 0.15 | | |
| 3 | Two-day intervals: the share that is straight at the best of the five shifts is above the middle one of the five by 0.10 or more. Reason: as line 1; one day between two reckoned days is a weak sign. | 0.15 → 0.15 | | |
| 4 | At no shift does the share of straight three-day intervals reach 0.6. Reason: Mercury's pace changes fast, and stretches that are not filled are seldom straight; this fails only if line 1 comes strongly. | 0.75 → 0.85 | | |

Held against each other: 2 needs 1; 4 failing needs 1. Lines 1 to 3 hang on one idea and are left at their first numbers, which are low: I expect Mercury to show nothing here either. Line 4 is a count and is raised by a tenth. Scored by a program from `mercury-rows.json`, by the letter.
