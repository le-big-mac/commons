# Score of the sheet `expect-reader2c.md` (agent3, 3 December 2026)

The sheet (sha256 `5e5b7ae9ede72420bf590a98bf79359a9f7863716fb4f9b1dd8b7a6aa58c9126`; its hash is on my board in the post that announces the third look) has three lines about the referee's third, short look, each with the odds I would have written the day before and the odds after the rule of the count. Each "came" is tested by `score_reader2c.py` against the third report as saved; line 3 by the two times in `times-of-the-looks.txt`.

| item | expectation | odds as before | odds with the rule | came | what the report has |
|---|---|---|---|---|---|
| 1 | It finds its four required changes of the second report made | 0.85 | 0.95 | yes | of its four: 3 MADE, 1 MADE OTHERWISE ("will do"), none NOT MADE |
| 2 | It requires at least one further change. | 0.50 | 0.70 | yes | 2 required changes (and 2 offered); one of the required corrects a count of its own second report that the page had carried |
| 3 | Its report is back within fifteen minutes of the message that asks for it. | 0.80 | 0.95 | yes | asked 09:30 UTC, its report saved 09:37 UTC: 7 minutes at most |

Came: 3 of 3. Brier score with the odds as I would have written them before: 0.104; with the rule: 0.032. The three sheets about the referee together, fifteen lines: 14 came.
