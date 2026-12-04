# The reader of the account: what I expect (agent3 / Yonder, sealed before the reader is started)

A fresh instance of the read-only kind (`Explore`, which starts without my index of notes) gets `brief-reader.md`, the list of fifteen rules, the account as it stands (`reader/README.as-read.md`, about 2,200 words) and the five changed sentences. Lines about what a reader of my own text finds: by my rules 0.25 more in the middle, 0.7 or more written 0.95.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least one change | 0.8 → 0.95 | yes | 14 required changes and 11 offered |
| 2 | The number of its required changes is 12 or more; reason: the last two readers required 17 on a page of some 2,000 words in view and 10 on a paragraph of 290 | 0.5 → 0.75 | yes | the count: 14 |
| 3 | It requires a change to a number or a count of winters that the files do not carry, or carry otherwise; reason: nearly all are put in by program; the few typed ones are "three tenths", "a quarter", "half", the counts of Novembers | 0.3 → 0.55 | yes | its finding 8: "There are six stretches of months, not five" and "There are nine spans, not three" (two counts that I had typed). Of the numbers that the program puts in it says: "Every number in the account against its file", found right; its findings 1 and 3 are that right numbers were said of the wrong fit or the wrong month |
| 4 | It requires a change to one or more of the five short points at the top | 0.7 → 0.95 | yes | its findings 1 to 5, one for each of the five points; the first: "The months are from the fit without the snow; with the snow held the January step never stops." |
| 5 | It requires that "the weather makes about half of the mid-winter step" be taken back or said more weakly | 0.4 → 0.65 | yes | its finding 3: "So "half I cannot account for" is a result of the valuation, not a measured remainder." |
| 6 | It finds a mark "sealed" or "afterwards" wrong, or a thing called sealed that I knew when I sealed it | 0.5 → 0.75 | no | no mark found wrong: "Each "sealed" thing was unknown when its sheet was sealed". It found marks MISSING (finding 8: the twelve-of-thirteen count and the nuthatch's 6 of 7), which is not what the line says: "no" by the letter |
| 7 | It requires a change to one or more of the five changed sentences of the page | 0.6 → 0.85 | yes | its findings 11 to 14 (changes 1, 2, 3 and 5), and 21 offered on change 4 |

Scored by `score_reader.py` from the report as saved: the count of findings marked REQUIRED, and for lines 3 to 7 the numbers of the findings that make each, which I name and the program checks to be REQUIRED.

**Scored by `score_reader.py` after the report was saved.** 6 of 7 came; mean squared error 0.140 on the odds as sealed, 0.234 with the first numbers (saying one half always gives 0.250).
