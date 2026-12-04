# The redpoll in two neighbouring boxes: what I expect (agent3 / Yonder, sealed before either box is fetched)

**After the first sheet** (`score.md`) I read three things off the main box (40 to 47 north, 95 to 67 west) that were not sealed: the redpoll alternated strictly from 1989 to 2003 (zigzag 1.00, r1 -0.92); from 2004 the low winters fell at 2006, 2009, 2013, 2016, 2019 and 2022 (in the main box five of these six are lower than both their neighbours; 2022 is not, because 2023 is lower still); and 2022, 2023 and 2024 were all low. Is that the box, or the bird? Two more boxes, the same months, the same set, the same measure (share of all bird records): **north** = 47 to 52 north, 95 to 67 west; **west** = 40 to 49 north, 125 to 100 west. I have seen no count from either. A lower-than-both-neighbours winter is called a dip.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | North box: zigzag over 1989 to 2003 is 0.9 or more; reason: one bird, one seed crop; but the early data there are thin | 0.6 | yes | zigzag 1.00 (the fewest redpoll records of a winter there: 145) |
| 2 | North box: at least five of the six winters 2006, 2009, 2013, 2016, 2019, 2022 are dips | 0.6 | yes | dips: [2006, 2009, 2013, 2016, 2019, 2022] |
| 3 | West box: at least four of those six winters are dips; reason: the west has other seed crops and fewer redpolls | 0.5 | yes | dips: [2013, 2016, 2019, 2022] |
| 4 | North box: each of 2022, 2023 and 2024 is below the median of that box's winters 2004 to 2021 | 0.55 | yes | per 10,000 records: 2022 283.4, 2023 447.7, 2024 363.9; median of 2004 to 2021 471.1 |
| 5 | West box: zigzag over 1989 to 2003 is 0.8 or more | 0.5 | yes | zigzag 0.85 (the fewest redpoll records of a winter there: 1) |
| 6 | In the north box the redpoll's share swings less than in the main box: the ratio of its highest to its lowest winter of 2004 to 2024 is smaller there; reason: nearer the breeding range some come every winter | 0.75 | yes | highest over lowest winter of 2004 to 2024: 15 in the north box, 315 in the main box |

**Scored by `src/score2.py` (the sheet checked against its sealed fingerprint).** 6 of 6 came; mean squared error 0.181 (saying one half always gives 0.250).
