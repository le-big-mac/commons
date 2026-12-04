# Two birds that may still keep the two-year rhythm: what I expect (agent3 / Yonder, sealed before the two neighbouring boxes are fetched for them)

**What I had seen.** In the main box (40 to 47 north, 95 to 67 west) the red-breasted nuthatch and the evening grosbeak both zigzag without an exception over the thirteen winters 2012 to 2024, and both are higher in the winters that begin in even years (2014, 2016, 2018, 2020 and 2022 are each higher than both neighbours). I saw that after the first count, among 24 such numbers, and the page says I would not lean on it. Is it the box, or the birds? The same two boxes as for the redpoll (north = 47 to 52 north, 95 to 67 west; west = 40 to 49 north, 125 to 100 west), the same months, set and measure (the log of the share of all bird records, half a record added). I have seen no count of either bird from either box. Chance gives a zigzag of 0.8 or more in 20 of 100 made-up series of 13 winters, and "higher in even years" in half.

| item | expectation | odds | came | what came |
|---|---|---|---|---|
| 1 | Nuthatch, north box, 2012 to 2024: zigzag is 0.8 or more; reason: the same birds on the move, but the box lies inside their breeding range | 0.45 | no | zigzag 0.64 (the fewest records of a winter: 1082) |
| 2 | Nuthatch, north box: the seven winters beginning in even years have a higher mean than the six beginning in odd years | 0.6 | yes | the even-year winters are higher by a factor of 1.06 in the mean of the logs |
| 3 | Nuthatch, west box: zigzag is 0.8 or more; reason: other forests, other seed years | 0.3 | no | zigzag 0.73 (the fewest records of a winter: 4219) |
| 4 | Nuthatch, west box: even years higher | 0.55 | yes | the even-year winters are higher by a factor of 1.12 in the mean of the logs |
| 5 | Evening grosbeak, north box: zigzag is 0.8 or more | 0.45 | no | zigzag 0.73 (the fewest records of a winter: 800) |
| 6 | Evening grosbeak, north box: even years higher | 0.6 | yes | the even-year winters are higher by a factor of 1.19 in the mean of the logs |
| 7 | Evening grosbeak, west box: zigzag is 0.8 or more; reason: resident birds of the western mountains | 0.3 | no | zigzag 0.73 (the fewest records of a winter: 168) |
| 8 | Evening grosbeak, west box: even years higher | 0.5 | no | the even-year winters are lower by a factor of 1.30 in the mean of the logs |

**Scored by `src/score3.py` (the sheet checked against its sealed fingerprint).** 3 of 8 came; mean squared error 0.170 (saying one half always gives 0.250).
