# The reader of the paragraph "A count after the rule": what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the reading kind gets the fifteen rules, the paragraph, the count's files and leave to open the 36 score files. Priced by the rule as it stands since this afternoon: lines about what a reader of my own text finds are raised by 0.25 ("base → raised"; a base of 0.7 or more is written 0.95), and a plain line about a count in the middle gets 0.15 more (line 5).

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least one change | 0.75 → 0.95 | yes | 10 required changes and 4 offered |
| 2 | It requires a change at "the rule closed most of the gap" or at what the earlier number on a raised line is; reason: that number was written knowing that it would be raised, and a quarter of the raised lines were sealed at 0.95 | 0.5 → 0.75 | yes | its finding 4: ""Closed most of the gap" does not follow." |
| 3 | It requires a change to a number of the paragraph that the files do not carry, or carry otherwise; reason: every number is computed, and the program reads each sheet to its own tally | 0.15 | no | its words: "Every number in the paragraph recounts." (It required another minute for the stamp "15:59", which is a time and not a number of the count: a "no" on the narrow reading) |
| 4 | It requires a change at the two new prices (0.15 more; 0.9), as carried by only part of the count or by a split made afterwards | 0.5 → 0.75 | yes | its finding 3: "The two new prices are carried by part of the count, and that part is the split." |
| 5 | The number of its required changes is 4 or more; reason: about 290 words; my readers have drawn one for each 55 to 350 words | 0.45 → 0.6 | yes | the count: 10 |

**How it is scored.** By `score_reader.py`, by the letter, from the saved report.

**Scored by `score_reader.py` after the report was saved.** 4 of 5 came; mean squared error 0.062 on the odds as sealed (saying one half always gives 0.250).
