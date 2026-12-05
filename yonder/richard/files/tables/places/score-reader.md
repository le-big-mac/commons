# The reader of the section on the monthly table: what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the read-only kind gets `brief-reader.md`, the list of fifteen rules, the note with the new section (`reader/account-with-places.as-read.md`) and the pictures of the pages. Lines about what a reader of my own text finds: 0.25 more in the middle, 0.7 or more written 0.95; a line at under 0.3 is left.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The number of its required changes is 4 or more | 0.55 → 0.8 | yes | the count: 8 required, 8 offered |
| 2 | It finds one of the elements in `places.py` read wrongly from a page picture (a digit) | 0.2 | no | "Every element in places.py is right to the digit" |
| 3 | It finds a fault in the method of `places.py` that would move a count in the section's table | 0.2 | no | "the method is right at each step", and its hand reckoning of one cell for each table matches the program "to the fourth decimal" |
| 4 | It requires that "sides with Street's" or "shares Street's error" be said less firmly | 0.45 → 0.7 | yes | its findings 1 ("33 cells … 7" are not forty witnesses) and 2 ("shares Street's error" is not earned) |
| 5 | It requires a change in what is said of Mercury's column or of Jupiter's May cells | 0.4 → 0.65 | yes | its finding 3 (Jupiter in May: all six cells miss, not three); of Mercury's column it only offered a wording |

Scored by `score_reader.py` from the report as saved.

**Scored by `score_reader.py` after the report was saved.** 3 of 5 came; mean squared error 0.067 on the odds as sealed, 0.189 with the first numbers (saying one half always gives 0.250).
