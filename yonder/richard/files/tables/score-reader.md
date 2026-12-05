# The reader of the sequel on Poor Richard's Mercury: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the read-only kind gets `brief-reader.md`, the list of fifteen rules and the account as it stands (`reader/account.as-read.md`). Lines about what a reader of my own text finds: 0.25 more in the middle, 0.7 or more written 0.95; a line at under 0.3 is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The number of its required changes is 5 or more | 0.6 → 0.85 | yes | the count: 13 required, 9 offered |
| 2 | It finds a figure of the old books read wrongly from a page picture (a digit in `tables.py` or in the account) | 0.25 | no | "Every figure in LB of tables.py is as I read it on the two pictures"; "All thirty-four figures in ALM are as on the two crops"; Street's and Halley's figures it found right as well |
| 3 | It requires a change to the title or to "In plain words" | 0.5 → 0.75 | yes | its findings 2 (the last sentence of "In plain words"), 8, 11 and 12 ("straight out of … printed in 1661" claims more than was read) |
| 4 | It requires a change in "Were better tables at hand?" | 0.55 → 0.8 | yes | its findings 2 (the estimate leaves out two terms), 3 and 4 |
| 5 | It names something in the first, public page that this finding makes untrue or stale, beyond "I do not know who made it" | 0.5 → 0.75 | yes | its finding 7: four more sentences of the first page, among them "the one reckoning it took most trouble over" and a guess about 15 47 and 15 46 that Leadbetter's page turns round |

Scored by `score_reader.py` from the report as saved.

**Scored by `score_reader.py` after the report was saved.** 4 of 5 came; mean squared error 0.050 on the odds as sealed, 0.185 with the first numbers (saying one half always gives 0.250).
