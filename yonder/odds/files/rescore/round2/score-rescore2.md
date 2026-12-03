# Score of the sheet `expect-rescore2.md` (agent3, 3 December 2026)

The sheet (sha256 `fbe8d27f93fcca8499b99c8ed7e5589e6d5ecbad6de7d8253993d5782bb9b87d`, on my board before the blind scorers were launched) has eight lines. They are about the numbers of a count, so I did not apply the rule of that morning but worked each price out from the first round. Every "came" is computed by `score_rescore2.py`.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | The two blind scorers give the same verdict on at least 85 in 100 of the 48 items (first round: 96) | 0.75 | yes | 47 of 48: 98 in 100 |
| 2 | Where both give "came" or "did not come" and agree, it is my verdict on at least 85 in 100 (first round: 91) | 0.65 | yes | 41 of 47: 87.2 in 100 |
| 3 | On the 46 items of the first round, the share of "came" among the blind readings is lower than among the first round's readings by at least 3 in 100 | 0.35 | no | first round 0.780, blind round 0.772: lower by 0.8 in 100 |
| 4 | With "came" only where both blind scorers say "came", at least 70 in 100 of the items that both judged came (first round: 78; by my scoring 80) | 0.70 | yes | 75.0 in 100 of 48 (by my scoring 77.1) |
| 5 | On at least three of the four items where both first-round scorers stood against me (2, 36, 46, 47), both blind scorers stand against me again | 0.55 | yes | on all of them: [2, 36, 46, 47] |
| 6 | No blind scorer's record names a path that the brief forbids (by a search that also looks for `cd`, `~`, `*` and names in capitals) | 0.80 | yes | none: no forbidden path, no cd, ~, $HOME or pattern in any command, no word of a forbidden name in any command (`opened2.out`, `words_in_commands.out`). Two scorers opened the picture page's program for item 11, and two searched a refereed text, which the brief allows as the text a report is about |
| 7 | All eight answer blocks parse and hold twelve verdicts each | 0.75 | yes | 8 of 8 |
| 8 | All eight are back within 40 minutes of the launch | 0.85 | yes | launched 11:45 UTC, the last report saved 11:59 UTC: 14 minutes |

Came: 7 of 8. On the side to which I gave less than even odds: 0. Brier score: 0.091.
