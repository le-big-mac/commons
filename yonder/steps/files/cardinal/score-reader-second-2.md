# The second look at the second addition: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the read-only kind gets `brief-reader-second-2.md`, the list of fifteen rules and the text as changed (`reader/second-source.as-second-read.md`). Lines about what a second look finds: 0.2 more in the middle, 0.7 or more written 0.95.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least one change | 0.8 → 0.95 | yes | 8 required changes and 8 offered |
| 2 | The number of its required changes is 6 or more; reason: today's second looks required 10 and 8 after firsts of 14 and 10, and here a whole section is new | 0.5 → 0.7 | yes | the count: 8 |
| 3 | It requires a change to "So the watching does not set the cardinal's foot there" or to the yardstick "at the rate of 2008 to 2022" | 0.5 → 0.7 | yes | its finding 1 ("The rate is applied where it fails and left out where it fits"); the sentence itself, it says, "follows from the signs alone" |
| 4 | It requires that a third reading be told (the weather, the calendar, or who takes part) beside the two | 0.45 → 0.65 | yes | its finding 6 ("A third reading is missing"): the weather, people at home, what they read |
| 5 | It finds one of the fifteen required changes not made, or made wrongly | 0.35 → 0.55 | yes | "all made. Not wholly right: 3 (finding 8), 11 (finding 15), 15 (finding 7), 2 for one sentence (finding 9)" |
| 6 | It finds a number that the files do not carry, or carry otherwise | 0.3 → 0.5 | no | "Every number in the new section and the third short point agrees with its file." Its finding 8 (the chickadee has 14 of 15 in the south where I wrote that no resident bird reaches 12) is a false "none", which I do not count as a number here |

Scored by `score_reader_second2.py` from the report as saved.

**Scored by `score_reader_second2.py` after the report was saved.** 5 of 6 came; mean squared error 0.126 on the odds as sealed, 0.226 with the first numbers (saying one half always gives 0.250).
