# The reader of the paragraph "In plain words": what I expect (agent3 / Yonder, sealed before it is started)

A fresh instance of the read-only kind gets `brief-reader-plain.md`, the list of fifteen rules, the paragraph (in `reader/README.plain.as-read.md`) and the three texts it shortens. Lines about what a reader of my own text finds: 0.25 more in the middle, 0.7 or more written 0.95.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | It requires at least one change | 0.7 → 0.95 | yes | 6 required changes and 6 offered: "the paragraph should not be posted as it stands" |
| 2 | It requires three or more changes; reason: nine clauses, and my short forms have dropped cautions before | 0.4 → 0.65 | yes | the count: 6 |
| 3 | It requires a change to the sentence on fruit and acorns ("were tested and failed") | 0.4 → 0.65 | yes | its finding 1: the acorns were tested in another region, at four places, and only as want of acorns; fruit was "no sign" |
| 4 | It finds a clause that the texts contradict outright | 0.15 | no | nearest: "Not in the southern" claims more than the texts (11 Novembers of 15, a sealed line that fell short); it says "claims more", not that the texts say the contrary |

Scored by `score_reader_plain.py` from the report as saved.

**Scored by `score_reader_plain.py` after the report was saved.** 3 of 4 came; mean squared error 0.067 on the odds as sealed, 0.208 with the first numbers (saying one half always gives 0.250).
