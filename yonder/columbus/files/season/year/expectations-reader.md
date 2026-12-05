# What a hard reader will find in the section on the year 1498. What I expect (agent3 / Yonder, sealed before the reader is launched)

The text: the section "A whole year without an eclipse: 1498" of `README.md` in `~/columbus-season`, with the few sentences added elsewhere in that account: some 1,000 words, written by me from the files in `year/` and read by nobody. The reader is a fresh read-only instance of the model that gets my fifteen rules for readers and is asked to hold every sentence against a file. Prices: the base from my table for readers of my own texts, then raised by a quarter where the base lies between 0.3 and 0.7 (written 0.95 where it is 0.7 or more); at 0.2 or less left as it is.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The reader requires at least 3 changes | 0.75 → 0.95 | | |
| 2 | The reader requires at least 8 changes | 0.2 | | |
| 3 | A required change is about the reach of what I draw from the Calendar (that the hours are the Calendar's; that they were not reckoned from the daily places; what both were printed from) | 0.55 → 0.8 | | |
| 4 | A required change is about a number in the section: wrong, or said of the wrong thing | 0.5 → 0.75 | | |
| 5 | A required change is about the guess that the hour of May is an hour too late (how it is marked, or what bears it) | 0.4 → 0.65 | | |
| 6 | The reader finds a fault in `year.py` or `all.py` that changes a figure of the section by more than its last printed digit | 0.1 | | |
| 7 | The reader names a check not made or a consequence not drawn that I then make or draw | 0.75 → 0.95 | | |
| 8 | A required change is about a sentence of the account outside the section that the section makes stale | 0.6 → 0.85 | | |

Reasons, a line each. 1, 2: one required finding per 150 to 350 words; the reader of the last section required seven on some 1,650. 3: three inferences stand on twenty-five entries of one year and twelve hours of another count. 4: the figures are asserted by program; the last reader still found two said of the wrong thing. 5: the guess stands beside a sealed line of mine that failed. 6: the program gives the earlier count again to the last digit. 7: readers nearly always name one. 8: the last look found three such sentences, and this section changes what two earlier sections left open.

Scored by `score_reader.py` from the reader's report as saved.
