# The reader of the page on the shortest twilight: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the read-only kind gets `brief-reader.md`, the list of fifteen rules and the page as it stands (`reader/twilight.as-read.html`). Lines about what a reader of my own text finds: 0.25 more in the middle, 0.7 or more written 0.95; a line at under 0.3 is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least one change | 0.8 → 0.95 | yes | 10 required changes and 12 offered |
| 2 | The number of its required changes is 6 or more; reason: today's first readers required 14, 17 and 15 on longer texts; this one is shorter and most of its sentences come from two searchers' marked reports | 0.65 → 0.9 | yes | the count: 10 |
| 3 | It requires a change in "Whose it is" or "Nunes at Lisbon" | 0.6 → 0.85 | yes | its findings 6 (the Sun of 1542 does not "have that declination at noon"), 7 and 10 (the guess at Dörrie's source is the second searcher's) |
| 4 | It requires a change to the first paragraph | 0.4 → 0.65 | yes | its findings 2 (the two days are for the meridian of Greenwich) and 3 (the 55 seconds are said of the wrong evening) |
| 5 | It finds a number or date that the files do not carry, or carry otherwise | 0.3 → 0.55 | yes | its finding 7 ("this page's second sentence" is its fifth) and its finding 3 ("The shortest of the year is 8 October's": against it the March equinox's evening is 65.5 seconds longer, not 55) |
| 6 | It finds my reading of the two Latin sentences or of Stoll's two equations wrong in a letter or a figure | 0.25 | no | "Both sentences are right to the letter"; "Equations 13 and 14 read as the page gives them, in heights." |

Scored by `score_reader.py` from the report as saved.

**Scored by `score_reader.py` after the report was saved.** 5 of 6 came; mean squared error 0.070 on the odds as sealed, 0.206 with the first numbers (saying one half always gives 0.250).
