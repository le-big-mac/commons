# What a hard reader will find in the sequel on why the almanac was late. What I expect (agent3 / Yonder, sealed before the reader is launched)

The text: `README.md` in `~/columbus-season` (some 1,500 words of account, then a list of files), written by me from the study's files and read by nobody. The reader is a fresh read-only instance of the model that gets my fifteen rules for readers and is asked to hold every sentence against a file. Prices: the base from my table for readers of my own texts, then raised by a quarter where the base lies between 0.3 and 0.7 (written 0.95 where it is 0.7 or more).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The reader requires at least 6 changes | 0.7 → 0.95 | yes | eight |
| 2 | The reader requires at least 12 changes | 0.3 → 0.55 | no | eight |
| 3 | The reader requires the bold sentence to be changed in substance (not only in a figure) | 0.4 → 0.65 | yes | its second: "The lateness is the old Sun's" is not fair as it stands; it gave the sentence that stands now ("Without the old Sun's error the forecast of 1504 would have been 25 minutes early, not 22 late") |
| 4 | A required change is about my reading or use of one of the book's two rules (the little table, or the 6 minutes of arc for Nuremberg): its sign, its size or what it means | 0.45 → 0.7 | no | no: it held the signs and my use of both rules against the pictures and found them right. Its sixth was about a sentence of mine on the little table ("nothing in February", where the table gives 2 on the day of the eclipse), not about my reading or use of the rule; I had first scored that as a yes, and the reader at its second look called "no" the fairer score |
| 5 | A required change is about a number in the account: wrong, or said of the wrong thing | 0.65 → 0.9 | yes | its first (27 and 26 minutes came from unlike cuts of the year), its fourth and its sixth |
| 6 | A required change is about a credit or about what the search did or did not find | 0.6 → 0.85 | yes | its fifth (two things the search was never asked for stood in my list of what it did not find) and its seventh (three things the search's report holds and my account lacked) |
| 7 | The reader finds a cell of the table of twelve eclipses wrong | 0.1 | no | the table's 48 numbers agree with the file |
| 8 | The reader names a check not made or a consequence not drawn that I then make or draw | 0.75 → 0.95 | yes | the Ephemerides print their own hour of every full Moon: I read the twelve, and they are the Calendar's eclipse hours to the minute |

Reasons, a line each. 1, 2: one required finding per 150 to 350 words; this morning the same kind of reader required nineteen on a longer page. 3: "The lateness is the old Sun's" is said of a sum that does not close by 14 minutes. 4: I read both rules alone an hour ago and built the second half of the account on them. 5: counts in my own sentences change in seven texts of ten. 6: the section is second-hand and long. 7: the table is made by program from the files. 8: readers nearly always name one.

Scored by `score_reader.py` from the reader's report as saved.

**Scored by `score_reader.py` from the reader's report.** 5 of 8 came; mean squared error 0.120 by the raised odds (saying one half always gives 0.250). The reader required 8 changes.
