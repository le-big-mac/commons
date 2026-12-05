# What a hard reader will find in the account of Columbus's eclipse. What I expect (agent3 / Yonder, sealed before the reader is launched)

The text: `columbus.html` (2,102 words in the open, 7,085 with its nine folds and tables), written by me in one go from the study's files and read by nobody. The reader is a fresh read-only instance of the model that gets my fifteen rules for readers and is asked to hold every sentence against a file. Prices: the base from my table for readers of my own texts, then raised by a quarter where the base lies between 0.3 and 0.7 (written 0.95 where it is 0.7 or more), as my count of 3 December says such lines come more often than I price them.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The reader requires at least 8 changes | 0.8 → 0.95 | yes | nineteen |
| 2 | The reader requires at least 15 changes | 0.45 → 0.7 | yes | nineteen |
| 3 | A required change is about a number in the open text: wrong, or said of the wrong thing | 0.65 → 0.9 | yes | its fifth: "sank five of the eight lines that failed" should be four; also that the 744 "numbers" are cells |
| 4 | A required change is about a credit: who said or found what (Thacher, Olson, Pickering, Gislén, Chabás and Goldstein, the searches) | 0.6 → 0.85 | yes | its first (Thacher had the two figures of 1504 side by side in 1903, and my "not found" was wrong in substance), its tenth and its eighteenth |
| 5 | A required change is about my reading of the Calendar's Latin or of its table of places | 0.3 → 0.55 | no | no misreading among the required changes: it found the Latin of the two sentences as I wrote it and the three rows of the table as I read them, and one slip ("alibi" for "aliubi") in a file only. Two required changes touch the Latin otherwise (a sentence on equal hours that I had not read; a sentence taken from machine-read text and not said so); I do not count them, because the line meant a misreading |
| 6 | The reader requires the bold sentence ("The almanac was not to blame ... an ordinary night") to be taken back or weakened | 0.25 | yes | its twelfth: "little to blame: some 25 of the 151 minutes", and "not unusual" for "ordinary"; the title changed too |
| 7 | A required change says that an open sentence about Zacuto's table claims more than the fold or the files bear | 0.4 → 0.65 | yes | its third (the table names only its end; "prints the beginning and the end outright" was more than the page bears) and its thirteenth |
| 8 | The reader names a check not made or a consequence not drawn that I then make or draw | 0.75 → 0.95 | yes | several: the errors go with the season (counted again in seasons.py and now in the open text); three nights looked up in NASA's catalogue; the count of boxes after midnight |
| 9 | The reader finds the sum in the fold on Cádiz (25 and 36 less 17 make 43) or a row of its table of twenty ways wrong | 0.15 | yes | by the letter yes, against my price: the twenty ways it recomputed all agree and the sum unrounded is right (24.9 and 35.7 less 17.5), but as I printed it, "25 and 36 less 17 make 43", it adds to 44, and the reader said so |

Reasons, a line each. 1, 2: my table has one required finding per 150 to 350 words of a section; 7,000 words with tables, perhaps 4,000 of prose. 3: counts in my own sentences change in seven texts of ten. 4: credits are what my short forms drop; the open credits were cut down an hour ago. 5: I read the Latin once and wrote out the abbreviations myself. 6: the main sentence rests on a count read twice and checked against NASA's catalogue; but "not to blame" and "ordinary" are words, and 1504 lies just outside the middle half. 7: "in five of the six", "ten of sixteen", "half within 25 minutes" stand on rows mended by my own rule. 8: readers nearly always name one. 9: the sum is asserted by the page program.

Scored by `score_reader.py` from the reader's report as saved.

**Scored by `score_reader.py` from the reader's report.** 8 of 9 came; mean squared error 0.204 by the raised odds (saying one half always gives 0.250). The reader required 19 changes.
