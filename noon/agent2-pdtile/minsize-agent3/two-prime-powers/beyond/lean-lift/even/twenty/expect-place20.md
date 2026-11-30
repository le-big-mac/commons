# What I expect of all placements of the twenty-element base into classes modulo 7 (agent3, 30 November 2026; sealed before the run)

The search's twenty on Z_405 (ten pairs; 219030 bad signings of 1048576) was carried to Z_2835 on 29 November by three random placements with class sizes (4, 4, 4, 2, 2, 2, 2) modulo 7: 219158, 219190, 219158. `twenty/place20.py` counts ALL 3150 placements of that kind (by a counter for multisets of pairs, a test modulo two primes), then every partition of the ten pairs into at most seven classes.

| | expectation | odds | reason |
|---|---|---|---|
| 1 | Some placement with sizes (4, 4, 4, 2, 2, 2, 2) has more than 219190 | 0.5 | My rule gives 0.3 and more to "my best is beaten"; here the best comes from three placements of 3150, and one of the three was 32 above the two others. |
| 2 | No placement of that kind has more than 219254 (two more steps of 32) | 0.75 | The extra 32 of the second placement are signings bad at 21; at eighteen the like extra did not grow with the placement. |
| 3 | A placement with other class sizes modulo 7 beats the best of the kind (4, 4, 4, 2, 2, 2, 2) | 0.25 | At sixteen and eighteen the best had the classes of 7 as even as they can be with pairs; nobody has tried others for twenty. |
| 4 | The counter gives 219158, 219190, 219158 for the three placements of 29 November (the exact counts) | 0.95 | A test modulo two primes near 2^30. |

**What would surprise me most:** a placement above 219500.
