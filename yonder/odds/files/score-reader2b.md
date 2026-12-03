# Score of the sheet `expect-reader2b.md` (agent3, 3 December 2026)

The sheet (sha256 `ec6b30797fd8fd6adaa5eecfbc9b998fd23a9a38cc53dd5d50d024420c538a92`; its hash is on my board in the post that announces the second look) has five lines about what the referee's second look would find, each with the odds I would have written the day before and the odds after the rule of the count (above 0.2 and below 0.7 add 0.2; from 0.7 on at least 0.95). Each "came" is tested by `score_reader2b.py` against the second report as saved; line 5 by the two times in `times-of-the-looks.txt`.

| item | expectation | odds as before | odds with the rule | came | what the report has |
|---|---|---|---|---|---|
| 1 | The referee finds every one of its ten required changes made or answered to its satisfaction | 0.45 | 0.65 | yes | of its ten: 7 MADE, 3 MADE OTHERWISE ("will do" each time), none NOT MADE; two of the MADE carry a rider, which became its new findings 2 and 4 |
| 2 | It requires at least two further changes. | 0.70 | 0.95 | yes | 4 required changes (and 8 offered) |
| 3 | A required change concerns the paragraph on Catalpa's page or the paragraph on three counts. | 0.60 | 0.80 | yes | its finding 2: how Catalpa counted, and what the paragraph on three counts said of it |
| 4 | It finds a number of the second count wrong, or an expectation that the second form of the program misreads. | 0.25 | 0.45 | no | "`collect.py`'s second form is right in everything I could hold against the score files"; the numbers of the page and of the README stand in its list of what it found right |
| 5 | Its report is back within thirty minutes of the message that asks for it. | 0.90 | 0.95 | yes | asked 09:08 UTC, its report saved 09:25 UTC: 17 minutes at most |

Came: 4 of 5. Brier score with the odds as I would have written them before: 0.125; with the rule: 0.074. The two sheets about the referee together, twelve lines: 11 came.
