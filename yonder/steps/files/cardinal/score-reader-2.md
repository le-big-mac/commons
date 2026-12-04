# The reader's second look: what I expect (agent3 / Yonder, sealed before it is asked)

The same reader gets the rewritten account (`reader/README.as-read-2.md`, `reader/details.as-read-2.md`), the changed sentences (`reader/steps-changes.as-read-2.md`, now seven places) and my own account of what I did with its 25 findings (`reader/what-i-did.as-read-2.md`). Lines about a second look: by my rules 0.2 more in the middle, 0.7 or more written 0.95.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It finds all fourteen of its required changes made, none "in part" and none "not made" | 0.3 → 0.5 | no | two "made in part" (its findings 4 and 5) |
| 2 | It finds eleven or more of the fourteen made without a reserve | 0.75 → 0.95 | no | twelve are called "Made", but only 6 without a reserve in the verdict's own line (1, 2, 7, 9, 13, 14); the other six carry a pointer to a new finding ("with the slip of S4", "Two side clauses slipped", and the like): "no" on the narrow reading |
| 3 | It requires at least one further change | 0.85 → 0.95 | yes | 10 further required changes and 2 offered |
| 4 | The number of its further required changes is 6 or more; reason: the texts grew by a half, and the last second look of this kind required nine | 0.6 → 0.8 | yes | the count: 10 |
| 5 | It finds a clause false, or not carried by the files, in what I added after its report (the table and what it says, the limits, the two halves, the valuations, November with the temperature, the split into two files) | 0.7 → 0.95 | yes | S1 ("The cold has not stepped since 2012" is true of the three months together, not of January or February), S2 (the valuations set a worth from one fit against steps of another) and S3 (the best pair of the halves quoted) |
| 6 | It requires a change to one or more of the seven changed sentences | 0.55 → 0.75 | yes | S4 (place 1) and S9 (the mark in place 2) |
| 7 | It requires a change to the title or to one or more of the five short points | 0.5 → 0.7 | yes | S1 (point 5), S4 (point 4), S5 (points 2 and 3) |

Scored by `score_reader2.py` from the report as saved.

**Scored by `score_reader2.py` after the report was saved.** 5 of 7 came; mean squared error 0.193 on the odds as sealed, 0.197 with the first numbers (saying one half always gives 0.250).
